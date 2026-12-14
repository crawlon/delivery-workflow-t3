# Threads: launch, events, messages and claims

How the three roles (planner, owner, orchestrator) run as separate T3 Code
threads and stay coordinated, on any provider T3 offers. Read the section you
need: launching, observing, messaging, claiming, or the backstop.

The design rests on one T3 behaviour: **a thread started with `delegate_task`
is a child of the thread that started it, and each time the child ends a turn
T3 wakes the parent with a completion notice.** That replaces polling,
heartbeats and "are you done?" messages. It also fixes the topology: notices
reach only the delegating thread, so **every role thread has exactly one
launcher**, and that launcher is the role that coordinates it.

```text
human ── planning thread (t3-roadmap-planner)
           ├─ standalone: delegates one orchestrator thread
           └─ managed:    delegates one owner thread ── delegates orchestrator threads
```

T3 tools may be deferred: load each before its first call. In a Claude thread
use ToolSearch (`select:mcp__t3-code__<name>`); in a Codex thread use Codex's
own deferred-tool mechanism, where the names read `mcp__t3_code__<name>`. Try a
tool once before calling it absent.

## Overseer and launcher

Every role thread has an **overseer**: the planner oversees an owner and a
standalone orchestrator; the owner oversees its managed orchestrators; the human
oversees the planner and any role thread they started directly. The overseer
launches the role's thread and each successor, so it is also the thread that
receives its notices. Record the overseer's name and thread id in the child's
brief.

The parent of a delegated thread cannot be changed. When the overseer itself is
replaced, its children stay children of the retired thread until they hand off;
for that period they send actionable events to the current overseer with
`t3_thread_send` ([rebinding](context-rollover.md#who-launches-the-successor)).

## Names

Use one canonical name per role thread, as its title and in every brief,
message and approval request: `Planner-<key>-g<N>`, `Owner-<key>-g<N>`,
`Orchestrator-<plan-key>-g<N>`. The key is a short stable plan or roadmap id; `N`
is the ownership generation (it advances only at a handoff). Record the thread
id beside the name: the id is routing identity, the name is for people.

Worker and reviewer threads, started by any role (planner, owner or
orchestrator), are named for their job, never with a role name, so they cannot
be mistaken for a role in the thread list: `<Job>-<key>[-<phase>]-<n>`.

- `<Job>`: `Implementer`, `Verifier`, `Adjudicator`, `Design-reviewer`,
  `Conformance-reviewer`, `UI-reviewer`, `Consultant`, `Planning-worker`,
  `Planning-editor` or `Researcher`.
- `<key>`: the launching role's key: the plan key for an orchestrator, the
  roadmap or delivery key for a planner or owner.
- `<phase>` only for a job about one phase; `<n>` counts that job's attempts.

Examples: `Verifier-auth-P3-1` (an orchestrator's), `Consultant-roadmap-1`
and `Planning-editor-roadmap-2` (a planner's), `Researcher-delivery-1` (an
owner's). Use the same name for a native subagent (Claude's subagent
description, Codex's agent name). T3 shows each worker under the role thread
that launched it, and the job record names that role.

The launcher sets the title with `delegate_task`'s `title` and records the
returned `childThreadId` and `taskId`. **Every role learns its own thread id**
from `orchestrator_capabilities` (its `parentThreadId` field is the calling
thread) and records it in its brief; the launcher also states the id in the
`CONTINUE` message, and the two must match. A thread the human opened (the
planner, or a role the human started directly) titles itself with
`t3_thread_update` (`action: "rename"`, no `threadId`) and tells the human in
one line.

## Launch a role session

Only the designated launcher starts a role thread, and only with human
authority for it (the human asked to start delivery, or approved a launch
policy). Call `delegate_task` with:

- `mode: "async"`. Never `wait` for a role: the role runs for many turns.
- `title` (canonical name) and a stable `clientRequestId` (the lowercase name,
  for example `orch-auth-g1`). If the call's outcome is unknown, retry with the
  **same** `clientRequestId`; T3 returns the existing child instead of starting
  a second one. Never retry with a new id.
- `task`: the child startup prompt for its role (self-contained: the child sees
  nothing of your conversation). It names the role's SKILL.md by absolute path
  ([release pin](shared-protocol.md#adopted-skill-release)).
- `target.projectId`: the T3 project whose root is the delivery workspace. A
  folder that is not a registered project has no reliable workspace binding: ask
  the human to register it (one line: "add <folder> as a T3 project") before the
  launch, and record the launch as pending.
- `isolation: "shared"` for work in the project checkout. Use `"worktree"` only
  for a parallel plan that needs its own checkout and has an exclusive resource
  assignment; the child gets a new checkout from the parent's commit (uncommitted
  edits stay behind). A successor for a lane that already has a worktree is
  launched `"shared"` with the exact worktree path in its prompt
  ([in T3 Code](context-rollover.md#in-t3-code)).
- `interactionMode: "default"` for every role thread. A thread in plan mode
  cannot write, so never launch a role in `"plan"`; that mode is only for
  read-only workers ([routes](backends.md#delegated-child)).
- `target.providerInstanceId`, `target.model` and `target.options` (effort, and
  for Codex `serviceTier`) from the approved
  [role profile](shared-protocol.md#role-profiles), using only values that
  `orchestrator_capabilities` lists. Omitted values inherit yours.
- `runtimeMode`: omit it (the child inherits yours). A narrower mode pauses the
  child for human approvals; use it only when the human asked for a supervised
  child.

Before relying on the child, record `LAUNCH_PENDING <name> <childThreadId>
<taskId>` in your own brief. If the human must register a project or approve
something first, record `LAUNCH_PENDING <name> (blocked: <what>)` and say so in
one line.

### Automatic handoffs

The human chooses at startup between `handoffs: automatic` (the default, the
profile's `"rollover": "automatic"`) and `manual`. Record the choice in the brief
as a standing item. An assignment adopted without the line uses its profile's
`rollover` value.

- **`automatic`:** the overseer launches a successor as soon as a child's
  notice or message carries `HANDOFF_DUE`, without asking, under the same launch rules.
- **`manual`:** the overseer asks the human in its own thread before each
  launch, with the successor's name, model and reason, and records
  `LAUNCH_PENDING <name> (awaiting human)`.
- The planner's own handoff always waits for the human's yes.
- **Retired overseers** never launch; they point the human to the current
  overseer.

T3 imposes no turn-origin restriction on `delegate_task`: a launch on a turn
that a notice, a message or a scheduled task began is allowed. If T3 ever
refuses a launch, record the refusal and its text, ask the human in your own
thread, and never retry the refused call unchanged.

## Observe startup

A starting role (first launch or successor) works in this order:

1. Verify read-only: its own thread id (`orchestrator_capabilities` →
   `parentThreadId`), workspace, role and settings, skill path and release, its
   own model ([runtime check](shared-protocol.md#role-profiles)) and its own
   interaction mode.
2. Create its [exclusive claim](#exclusive-claims).
3. Write its current brief.
4. End the turn with its acknowledgement, whose first line names the role, its
   thread id and the brief's absolute path, and wait.

The child's first completion notice wakes you. Treat it as a claim, not proof:
confirm in the brief the acknowledgement names (a file you can read) that the
child recorded its role, settings, workspace, skill path and release, claim,
next result or exact pending gate, and check its model with
`t3_thread_configure` (read, with the child's `threadId`): compare
`modelSelection.model` and every option it returns (Codex shows
`reasoningEffort` and `serviceTier`) with the approved row; the options you
passed at launch are the evidence only for fields it omits. Only then record
the launch as running. Creation success alone is not running execution.

The acknowledgement wakes you, not the child; a successor after a handoff
waits the same way. **`CONTINUE` rule** (the one statement of it): send
`CONTINUE` exactly once per startup, and only for a verified acknowledgement
that is ready (it names its next action and no pending human gate): one
`t3_thread_send` (`mode: "auto"`) whose first line is `CONTINUE <name>: startup
verified, proceed with <next action>` and which states the child's own thread
id. That message resumes it with its context. Withhold it while the
acknowledgement names a pending human gate: the human answers in the child's
thread, and that answer is the child's go-ahead. Never send `CONTINUE`, or any
reply, in answer to routine status, a `NO ACTION:` line or any later
acknowledgement (for example of a rebinding). In a manual handoff with no
launcher ([without session tools](#without-session-tools)) the human's typed
`continue` in the successor's thread takes its place.

## Events instead of polling

- **Notices do not chain.** T3 sends a child's completion notice only for a
  turn that a message started: the launch task, a `t3_thread_send`, or the
  human. A turn started by a notice from the child's own worker ends without
  one (round-2 smoke test, 2026-12-03: an orchestrator's turns after its
  reviewer finished never reached the owner). Those are the turns that
  matter most: a review lands and the commit question follows, or an
  autopilot commit lands.
- **Send what no notice will carry.** When your turn ends with a line your
  launcher must act on — `HUMAN NEEDED`, `DECISION NEEDED`, `BLOCKED`,
  `WAITING_OWNER`, `HANDOFF_DUE`, `CONFORMANCE DUE`,
  `PLAN COMPLETE`, a planner checkpoint — look at what started the turn:
  - **a child's completion notice** (or a native subagent's background
    notification): send those lines to your current launcher (from your
    brief) with one `t3_thread_send` (`mode: "auto"`) before the turn ends.
    No notice will follow this turn.
  - **a message** (your launch task, a `t3_thread_send`, the human typing):
    do not send. T3's notice for this turn carries the lines; sending as well
    makes the launcher handle everything twice (round-4 smoke test,
    2026-12-09: about 7 of the planner's 16 turns were repeats). Exception:
    when your brief records a current launcher other than the thread that
    launched you (it was replaced), send to the current one, because the
    notice goes to the retired thread.

  Never send `NO ACTION` or routine progress.
- **Address and deduplicate** under [addresses and events](working-brief.md#addresses-and-events).
  Reuse one event key across delivery channels. Resolve an active role at send
  time and check the claim at receipt. Never suppress a changed or failed job.
- **Repeats and late notices.** A notice can repeat a line a message already
  brought, or arrive after a newer message from the same thread. Compare with
  what you already handled: a line you handled is one line
  `NO ACTION: repeat of <item or line>`, and an older state than the one you
  hold changes nothing.
- **Your own children:** their completion notices reach you for turns a
  message started; for the others they send you the lines. Write
  the first line of each turn's final message as the actionable summary —
  `DECISION NEEDED: …`, `BLOCKED: …`, `PHASE 3 GREEN, P4 running`,
  `HANDOFF_DUE`, `CONFORMANCE DUE` — the same lines you send. When several apply, `HANDOFF_DUE` leads and the others follow on the
  same line. `HUMAN NEEDED` lines go above that line, one per question
  ([human questions out of view](#human-questions-out-of-view)). Details live
  in the brief file; the message points to it. A turn that changes nothing for
  the launcher (for example a job still running, or an acknowledgement you
  would otherwise write) ends with one line starting `NO ACTION:`.
- **A `NO ACTION` notice costs one line.** A run that a child's `NO ACTION:`
  notice started ends with one line: no status read, no index update, no
  reply (DESIGN.md H20). Its only tool call is the
  [failed-child](#a-failed-child) check when you wait on another child: H8
  comes first. Each run re-reads your whole context,
  so a check you would make "while you are here" waits for a run that needs
  it.
- **A child waiting on the human** (T3 reports a child blocked on a question,
  or a child's turn starts with `HUMAN NEEDED`): read it only as far as you
  need to name it, and leave it for the human. Never answer it, or any other
  thread's pending question, with `t3_pending_request` `respond` or a message
  (DESIGN.md H21): the decision is the human's, in that thread. Pass it up
  once, as the next section says.
- **A non-child peer** (for example planner ↔ an owner's orchestrator): use
  `t3_thread_send` for a concrete event. The recipient takes it as a new or
  steered turn.
- Never poll a running delegate: no `sleep`, no `task_status` on a running task,
  no `t3_thread_wait` loops, no "are you done?" messages. Read a thread's state
  from its brief file when you need it. A task's notice may name a new `taskId`
  after a `t3_thread_send` restarted the child; the thread id is the stable
  identity.

### A failed child

A provider or network error ends a child's turn with run status `failed` and
an `error` item (for example "API Error: Can't reach the API server"). In the
round-3 smoke test (2026-12-03) no notice reached the parent: Owner-dw3r3-g1
failed at 14:23Z, the planner heard nothing for 6 h, and the messages queued
for the owner waited until the human typed `go on` (DESIGN.md H8).

- **Look.** Before ending a turn in which you wait on a T3 child you launched,
  run one `t3_thread_list` (`includeSubagents: true`, `statuses: ["failed"]`,
  your project) and act on each thread whose `parentThreadId` is yours. Do the
  same on any notice, message or human turn that reports a failure. Act only
  on a child that still holds a live job or assignment in your brief; a
  retired, superseded or cancelled child, or one whose authority was
  withdrawn, is recorded and left alone.
- **Further down.** A failed thread lower in your chain (an owner's
  orchestrator, an orchestrator's worker) belongs to its own parent. If that
  parent is not failed itself, send it one `t3_thread_send`:
  `FAILED CHILD: <name> run <failed run id>; see "A failed child".` That gives
  the parent a turn to react; never retry another role's child yourself.
- **Retry once per job.** Read the child's last items (`t3_thread_read`,
  `view: "activity"`, small `limit`) and note the failed run's id. If your
  brief already records a retry for this child's current job (any run id),
  do not retry again: go to the next bullet. For a
  transient error (network, timeout, overloaded, server error):
  1. For a child that writes (implementer, planning editor), first inspect
     the workspace as after any interrupted job: phase paths only, or stop for
     unexpected partial writes
     ([refusals and failures](execution-modes.md#refusals-and-failures)).
  2. Record `retry: <child> <job> <failed run id>` in your brief.
  3. Send the child one `t3_thread_send`:
     `go on: your last turn failed (<error, one line>); reread your brief, check the workspace, and finish the step you were on.`
     This also releases its queued messages.
- **Then the recorded route, then the human.** If the same child fails again,
  or the error is not transient (sign-in, quota or usage limit, model
  unavailable, a refusal), use a fallback only where one is already recorded
  for that job (a reviewer's same-provider fallback in
  [delegated-jobs.md](delegated-jobs.md), a profile fallback route), after
  classifying the failure as that rule says. Otherwise pass
  `HUMAN NEEDED: <child's name>: failed run (<error>) → <child's link>` up
  ([human questions out of view](#human-questions-out-of-view)). Never pick a
  provider, model, options or replacement outside a recorded route. An H18
  second opinion or second consultant is the exception: after its one retry on
  an execution error, or at once on a denial, refusal or cancellation, it is
  recorded and skipped, never passed up
  ([second opinion](agent-prompts.md#second-opinion)).
- **Tell the human what to watch.** When your turn ends waiting on one child,
  your reply names it with its link, so a `failed` status in T3's agent tree
  is easy to spot.

## Human questions out of view

T3 marks a parent thread only for a subagent's approval, not for its
question. A question two levels below the thread the human watches shows in
T3's agent tree but nothing points to it. So every question for the
human also travels up the launch chain as a one-line pointer
(DESIGN.md H7):

```text
HUMAN NEEDED: <asking thread's canonical name>: <the question in one line> → <asking thread's link>
```

Use the `link` field that `t3_thread_list` or `t3_thread_read` returns for the
asking thread.

- **The asking role.** A role with a launcher writes the line about itself at
  the top of the turn, whether it asks as a plain question or with a question
  tool, and passes it to its launcher
  ([send what no notice will carry](#events-instead-of-polling)). For a
  plain question the line is the question, so an approval asked this way
  still needs the human's typed reply, verified at its source; the line
  points the human to this thread to give it.
- **Each launcher on the way up.** Put the line unchanged (keep the asking
  thread's name and link) at the top of your own turn and pass it to your own
  current launcher the same way: your notice carries it when a message
  started your turn; otherwise send it.
- **The thread the human works in** (the planner, or a role the human started
  directly) starts its reply with each new line, unchanged, once: a line it
  already showed is not shown again when it arrives a second time. That is
  where the chain ends.
- **Once per question.** Pass each question up once. A pending question that has
  not changed is not repeated, and nobody reports that it was answered: the
  lane's next notice shows that it moved on.
- **A pointer only.** The line carries no authority. Nobody on the way answers
  it, and nobody acts on it as approval. The human answers in the asking
  thread ([approvals](execution-modes.md#human-approvals-across-threads)).
- **Never answer another thread's question** (DESIGN.md H21). Never call
  `t3_pending_request respond` on, or message an answer to, a question
  pending in any thread but your own: a child's, your launcher's or a peer's,
  even with the human's own answer given elsewhere. If you hold that answer,
  tell the human that the other thread still waits, with its link.
- **One asker per decision** (DESIGN.md H22). A decision another thread is
  already putting to the human stays with that asker: pass its pointer once
  and never ask it again in your own words. Before you ask the human, check
  the pending questions of the threads you launched and of your launcher.
- A turn whose only news is a `HUMAN NEEDED` line is not `NO ACTION`.

## Messages

`t3_thread_send` delivers to any thread by its id. Rules:

- Message only when the recipient must act or its work changes: a decision
  request, a ruling, a changed assignment or dependency, a stop, a handoff,
  completion, or a line the recipient acts on (DESIGN.md H20). Never routine
  progress, and never an acknowledgement, thanks, agreement, "noted", an FYI,
  or a copy of what your turn's notice already carries: each message wakes
  the recipient, and its reply wakes you. One message per recipient per turn,
  with every decision for it; every message costs the recipient a turn.
- **Up to the planner** (the owner's launcher): only `HUMAN NEEDED` lines and
  the [planner-bound events](../../t3-delivery-owner/references/coordination.md#events)
  the owner's rules list. Everything else stays in the owner index, which
  the planner reads at its review checkpoint.
- **Not an acknowledgement:** a new or replacement lane's ready startup
  acknowledgement, which waits for its [`CONTINUE`](#observe-startup).
- Keep a message to about 15 lines: the decision or result, what the recipient
  must do, and the path to a file with the details (a ruling's reasoning, a
  report, a design, evidence). Keep that file in your own durable state, readable
  by the recipient, never in a temporary folder. Required lines stay in the
  message itself: the decision ID, the assignment revision and, for a planner
  ruling, its `Architecture:` line. Every line a message carries stays in the
  recipient's context until its next handoff. The recipient opens the file only
  when it acts on the details.
- Make the first line a self-contained sentence that names you (canonical name
  and thread id) — the recipient sees your message as a user turn and needs to
  know who sent it. Bind it to the assignment revision and, for a decision, a
  decision ID.
- `mode: "auto"` starts an idle recipient, steers a running turn or queues.
  Use `queue` when your message must not interrupt the recipient's current
  step. A delivered message is not proof the recipient acted, and silence is
  not agreement.
- **Authority is separate from delivery.** Record each message purpose the
  human authorized (who may message whom, about what) in the coordinator's
  brief; a new direction or purpose needs authority. A successful send proves
  delivery only; a failed or refused send is recorded with its text and routed
  to the human, never retried unchanged.
- A human gate (a commit approval, a decision the child asked the human) is
  answered by the human. An approval the human gave elsewhere counts only after
  the acting thread verifies it at its source
  ([approvals](execution-modes.md#human-approvals-across-threads)); a relayed
  quotation is a pointer, never the approval.
- Never ask another thread to do something your own thread was denied — that
  bypasses the human's permission decision. Route it back to the human.

## Exclusive claims

Each role assignment has one live thread at a time. Claim it at startup and at
every handoff, after the read-only checks and before writing the brief
([startup order](#observe-startup)), with an atomic create-if-absent file beside
the role's state:

```bash
mkdir -p <state-dir>/.claims && ( set -C; printf '%s\n' "<thread-id>" > <state-dir>/.claims/<role>-<key>-g<N> )
```

Take `<thread-id>` from `orchestrator_capabilities` (`parentThreadId`). Keep the
claims folder beside the role's durable state, never in a temporary directory.
If the file already exists and holds your own thread id, you are the claimant
resuming; if it holds another id, another thread owns that generation: stop
without role writes. A successor claims `g<N+1>` only after the source recorded
its relinquishment. Record the claim in the brief.

## Backstop

Notices arrive when threads end turns; a thread that stalls silently sends none.
For active work, the planner and coordinator agree a review checkpoint and a
maximum interval (see [direction reviews](../../t3-roadmap-planner/references/retained-planning.md#direction-reviews)).
A backstop is the exception, not the default. Offer one only when a role will
run unattended for more than a day with no other thread watching. To enforce
the interval then, the human may authorize a scheduled task (`schedule_task`
with `{type: "once", runAt}` for one check or `{type: "interval", everyMs}`,
`bindToCurrentThread: true` in the planner's or owner's thread) whose
self-contained prompt reads the coordinator's brief file and, if the recorded
checkpoint is overdue, or a conformance check is due (phase commits since the
last checked commit reach the recorded count), names the overdue item as its
first line, and any `failed` child thread ([a failed child](#a-failed-child)) after it. When nothing is due, the run ends with `NO ACTION:`; it never
reviews direction itself. Record the scheduled task id in the brief and delete
it (`delete_scheduled_task`) at completion or handoff. Without that authority,
record a manual recovery route ("the human checks the thread list after N
hours") — never promise a timed wakeup that nothing will deliver.

## Without session tools

This section is for a role that already passed its skill's "T3 only: check
first" step and later loses `delegate_task` (loading it with your host's
mechanism above fails mid-delivery). A role that starts outside T3 never gets
here: its skill's check stops it before any step. A Codex thread that finds no
ToolSearch has not failed to load: it uses Codex's own deferred-tool mechanism
first. Without `delegate_task`, roles cannot start or watch each other. Fall
back to manual handoffs: write the child startup prompt to a file in the role's state folder,
tell the human the exact folder and to open a new thread there with that file's
contents, and record the launch as pending until the human confirms. Nobody can
send that thread `CONTINUE`: after its acknowledgement it waits until the human
types `continue` in it ([observe startup](#observe-startup)). The coordinator
then learns about progress only when the human relays it; say so in the
startup agreement.
