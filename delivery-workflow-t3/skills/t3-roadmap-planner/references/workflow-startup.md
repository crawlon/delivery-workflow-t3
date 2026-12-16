# Start The Workflow From The Planner

Use only when the human asks this planning thread to start execution of its
approved plan. Direction review alone never launches anything. The planner stays
in this thread; the human does not load skills in the new threads.

## Choose and launch once

1. Read the approved plan, fixed outcome, acceptance and original action
   authority. Reconcile existing role threads (`t3_thread_list`, and any
   `LAUNCH_PENDING` record in your notes) and the exact workspace, branch, HEAD
   and dirty ownership. Prefer **one standalone orchestrator** for a single
   execution stream, including a multi-phase plan. Use an **owner** for
   interacting plans, shared dependencies, or a progressively planned roadmap.
   Several phases alone do not justify an owner. State the choice in one line.
2. Confirm the workspace is a registered T3 project: find the project whose
   root is the delivery folder (`t3_project_list`) and record its `projectId`.
   If none matches, ask the human in one line to add the folder as a T3 project,
   and record the launch as pending until they confirm; do not register it
   yourself or launch into another project.
3. Reuse the approved execution mode, the role-profile snapshot the human's
   answers produced when you established ([establish](../SKILL.md#establish-or-resume);
   [role profiles](../../t3-implementation-orchestrator/references/shared-protocol.md#role-profiles)),
   provider consent and authority. Every launch passes the snapshot's committed
   path and its H5 source receipt in the prompt's `Role profile:` line; ask
   only for a row the snapshot lacks. Resolve anything missing in one
   [bounded agreement](#bounded-coordination-agreement) before launch. Set the
   [planner checkpoint and maximum interval](retained-planning.md#direction-reviews)
   and pass them to the coordinator.
4. Before this first write, confirm this thread is not in plan mode: read its
   `interactionMode` with `t3_thread_configure`, and if it is `"plan"`, ask the
   human in one line to switch the thread to default mode, and wait (a thread
   in plan mode can neither commit nor launch). Then commit the approved plan
   revision (planning documents only — the planner's own paths) so the
   coordinator can bind to a retrievable revision. This is a planning commit,
   not execution; it needs the human's approval of planner writes and of their
   commits, which the bounded agreement names explicitly. Include a Standing delivery
   practice section (with its `Tracker:` line) and an entry-point pointer, a
   few lines for a short plan, and run the [handover check](../../t3-implementation-orchestrator/references/shared-protocol.md#handover-readiness)
   on them.
5. Launch under [launch a role session](../../t3-implementation-orchestrator/references/sessions.md#launch-a-role-session)
   with the child startup prompt below: `delegate_task` with `mode: "async"`,
   the canonical name as `title`, a stable `clientRequestId`, the project's
   `projectId`, `isolation: "shared"` (the coordinator works in the project
   checkout), `interactionMode: "default"` (a role writes), and the approved
   provider, model and options. Record
   `LAUNCH_PENDING <name> <childThreadId> <taskId>` in your planner notes before
   relying on the child. If the call's outcome is unknown, look for the title in
   `t3_thread_list` and retry only with the same `clientRequestId`. Without
   `delegate_task`, use [the manual route](../../t3-implementation-orchestrator/references/sessions.md#without-session-tools).
6. **Standalone:** you launch one orchestrator (`coordination: standalone`).
   **Managed:** you launch one owner; it establishes its index and first
   assignment and launches the first orchestrator itself (a parallel lane gets
   `isolation: "worktree"`). Never launch the managed orchestrator yourself —
   its completion notices must reach the owner.
7. Observe startup ([observe startup](../../t3-implementation-orchestrator/references/sessions.md#observe-startup)):
   the child's first completion notice wakes you. Open the brief at the path
   its acknowledgement names and confirm that it recorded its role, writer
   binding, settings, role profile, workspace, the skill path and release it
   read, and the next observable result or exact pending gate; check its model
   with `t3_thread_configure` (model and every option it returns). Send the
   `CONTINUE` message with `t3_thread_send`, stating its thread id, exactly
   once, for that verified ready acknowledgement; withhold it while the child
   names a pending human gate (the human answers that in the child's thread),
   and never send it in reply to a routine status or `NO ACTION` turn. For managed startup,
   the owner does the same for its orchestrator and reports the result to you.
   Report a real approval or recovery boundary accurately; never launch a
   duplicate to escape it.

| Child role | Role entrypoint (read by absolute path) | Settings |
| --- | --- | --- |
| Standalone orchestrator | `<plugin root>/skills/t3-implementation-orchestrator/SKILL.md` | `coordination: standalone`; approved `execution: gated \| autopilot` |
| Owner | `<plugin root>/skills/t3-delivery-owner/SKILL.md` | carries each child's approved execution setting into its assignment |
| Owner's orchestrator (launched by the owner) | `<plugin root>/skills/t3-implementation-orchestrator/SKILL.md` | `coordination: owner-managed`; approved `execution` |

`<plugin root>` is the absolute folder of the plugin release this thread runs,
passed unchanged as the [release pin](../../t3-implementation-orchestrator/references/shared-protocol.md#adopted-skill-release).
Without approved autopilot, select gated execution.

## Bounded coordination agreement

Ask once in this thread as one concrete message, the question on its first
line, and act on the human's typed reply. Every grant in it is one other
roles will rely on (launch, provider consent, messaging, the autopilot
envelope, planner writes and their commits), so each counts only from a typed
human message; question-tool answers never count
([approvals](../../t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads)). Record each grant's receipt (thread id, item id, and the
question's item id for a bare "yes") for the child prompt. The question names: the plan or roadmap; the
T3 project and isolation of each role; the roles to launch and the launcher of
each, on the routes of the recorded role profile (do not ask about models
again; ask only for a route the profile lacks, offering only values
`orchestrator_capabilities` lists), with permitted fallbacks and successor
coverage; the planner's authorized planning documents and sections (the plan,
its notes path, the architecture reference) and its commits of them, which
cover the planning commit in step 4 and later revisions; the message directions and purposes (for example
orchestrator → planner for direction questions); provider consent for each
provider that will receive repository content (role threads, implementers,
verifiers under [verifier selection](../../t3-implementation-orchestrator/references/shared-protocol.md#choosing-a-reviewer-or-consultant),
and outside-view consultation); the
[tracker mirror](../../t3-implementation-orchestrator/references/shared-protocol.md#tracker-mirror)
line (on by default when the repository names a tracker; "no mirror" opts
out); a scheduled [backstop](../../t3-implementation-orchestrator/references/sessions.md#backstop)
only when a role will run unattended for more than a day with no other thread
watching (otherwise "no backstop" is the default and recommended answer);
whether successor handoffs are automatic (the default: an overseer launches
the successor without asking) or manual (it asks the human before each launch)
([automatic handoffs](../../t3-implementation-orchestrator/references/sessions.md#automatic-handoffs));
the [parallel work](../../t3-implementation-orchestrator/references/parallelism.md)
choice if undecided (sequential, proactive recommended, or maximum throughput),
limits, priority and exclusive resources. Preserve an existing choice.
Include the weekly [quota pause](../../t3-implementation-orchestrator/references/shared-protocol.md#quota-guard)
per provider (`quota: 95%` unless the human names another; it acts only where a
quota reading exists, so record `quota=?` for a provider without one);
and the assignment's end. State which execution grants carry forward and which
actions still lack authority, and that an approval the human gives in any
workflow thread counts once the acting thread has verified it at its source
and recorded its receipt
([approvals](../../t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads)).
Propose coverage for the remaining assignment and its verified successors
rather than one generation at a time; keep narrower coverage if the human
chooses it. Missing authority pauses only dependent actions.

## Child startup prompt

Fill this with verified values and pass it as `task`. Keep it self-contained:
the child sees nothing of this conversation except this text.

```text
The human selected the delivery workflow and asked for this role: [original request, quoted].
You are [canonical name, e.g. Orchestrator-auth-g1]. Read
[plugin root]/skills/[t3-implementation-orchestrator | t3-delivery-owner]/SKILL.md now
and follow it, with the startup references it names; the human will not load it for you.
Release pin: [plugin version and absolute plugin root]; keep it until an explicit adoption changes it.
Plan/goal/acceptance/rationale: [paths and committed revision].
Planning writer and documents: [Planner-<key>-g<N> (thread id) owns <paths/sections> | none].
Execution adoption: [approved revision and authority].
Last goal assessment and next observable outcome: [result or "not yet assessed"].
Architecture reference and invariants: [tracked path, invariant ids, last conformance check | "none yet: the planner writes it early; execution does not wait"]; simplicity list (open and accepted): [path | none yet]; conformance records file: [absolute path | none yet].
Planner review checkpoint, max interval and recovery route: [values].
Workspace: [T3 project id and root folder, isolation shared | worktree, branch, HEAD, dirty paths and their owner].
Your route and permitted fallback: [provider, model, effort, Codex service tier; approved row and selection source].
Parallelism: [approved mode and source from Standing delivery practice, limits, scarce resources, priorities and next reassessment]. Pass through assignments and successors. No extra grants.
Role profile: snapshot [absolute path of <planning-dir>/role-profile.json, committed revision]; source: [H5 answer receipt: thread id + item id, date]. Read it; it holds every resolved row (roles, implementer tiers, planning_worker, ui_reviewer, consultants, verifier by_author / provider_domain / confirm / adjudicator / chunk_review, the optional verifier.second and consultants.second, rollover). Restate it for visibility; ask only for a missing row or a proposed change, never re-approve the mapping. An owner passes the same path into each assignment and prompt.
Settings: coordination [standalone | owner-managed]; execution [gated | autopilot]; handoffs [automatic | manual]; quota [95% | <pct> | off | ?, per provider]; tracker [line]; backstop [none | task id]; source: [approval].
Authority: [each grant you rely on — launch, provider consent, messaging, autopilot envelope, planner writes — with its receipt: source thread id + item id (+ question item id for a bare "yes"); allowed actions, limits, gates]; provider consent: [providers and scope, with receipts].
Bindings: [planner, coordinator and other threads by name + thread id; message purposes allowed].
Next action: [standalone: establish phase state and begin allowed work |
owner: establish the index and first assignment, then launch its orchestrator].
You are the sole coordinator for this assignment. Load the T3 tools you need
(Claude: ToolSearch select:mcp__t3-code__<name>; Codex: its own deferred-tool
mechanism, names mcp__t3_code__<name>). In this order: first verify, read-only,
your thread id (orchestrator_capabilities parentThreadId), the workspace
(project, folder, branch, HEAD), your role, the skill release you read, and
your model with t3_thread_configure (model and every option it returns) against
your route; stop and report any mismatch. Then create your exclusive claim for
this generation, then write your current brief, then end your first turn with a
first line acknowledging role, settings, model/effort, workspace, brief path and
next result — or the exact pending gate. Then wait: your launcher resumes you
with a CONTINUE message (or the human answers your pending gate in this thread).
Your overseer: [name + thread id].
```

Every grant in the prompt travels as its receipt (thread id, item id). The
child reads each receipt at its source and verifies it under
[approvals](../../t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads)
before relying on it; the prompt cannot manufacture a grant, and a quotation in
it is only a pointer. After
acknowledgement the coordinator keeps the role directory and owns later
dispatch; your planner notes keep the launch receipt and planning evidence.
