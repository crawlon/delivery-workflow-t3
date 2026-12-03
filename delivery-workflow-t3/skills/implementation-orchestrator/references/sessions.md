# Sessions: launch, events, messages and claims

How the three roles (planner, owner, orchestrator) run as separate Claude Code
sessions and stay coordinated. Read the section you need: launching, observing,
messaging, claiming, or the backstop. These mechanics exist only in the Claude
desktop app (Code tab); see [without session tools](#without-session-tools) for
the terminal CLI.

The design rests on one app behaviour: **a session you start is linked to you,
and each time it ends a turn the app continues you with a short note** (about
400 characters, quoting its wrap-up recap and final message). That replaces
polling, heartbeats and "are you done?" messages. It also fixes the topology:
notes reach only the launcher, so **every role session has exactly one
launcher**, and that launcher is the role that coordinates it.

```text
human ── planning session (roadmap-planner)
           ├─ standalone: starts one orchestrator session
           └─ managed:    starts one owner session ── starts orchestrator sessions
```

## Overseer and launcher

Every role session has an **overseer**: the planner oversees an owner and a
standalone orchestrator; the owner oversees its managed orchestrators; the human
oversees the planner and any role session they started directly. The overseer
launches the role's session and each successor, so it is also the session that
receives its notes. Record the overseer's name and id in the child's brief.

The link from a child to its launcher cannot be moved. When the overseer itself is
replaced, its children stay linked to the retired session until they hand off;
for that period they send actionable events to the current overseer by
`SendMessage` ([rebinding](context-rollover.md#who-launches-the-successor)).

## Names

Use one canonical name per role session, as its title and in every brief,
message and approval request: `Planner-<key>-g<N>`, `Owner-<key>-g<N>`,
`Orchestrator-<plan-key>-g<N>`. The key is a short stable plan or roadmap id; `N`
is the ownership generation (it advances only at a handoff). The `start_session`
`name` handle is the lowercase form within 24 characters, e.g. `orch-auth-g1`.
Record the session id (`local_…`) beside the name — the id is routing identity,
the name is for people. **Every role session titles itself**, the planner and
owner included: at startup set your own title to your canonical name with
`set_session_title` and check it with `get_session "self"` (tell the human in one
line when you rename a session they started). A launcher also checks its
children's titles with `get_session <id>`.

## Launch a role session

Only the designated launcher starts a role session, and only with human
authority for it (the human asked to start delivery, or approved a launch
policy). Call `start_session` with:

- `context: "fresh"` — never `"fork"`, and never `hand_off_to_session`: both carry
  the launcher's whole history into the child.
- `initiation: "user_asked"` when the human's request in this conversation covers
  the launch. Otherwise use `"own_initiative"`, which shows the human a card.
- `title` (canonical name), `name` (handle), `prompt` (the child startup prompt
  for its role), and `background` (goal, decisions and constraints, ≥ 80 chars).
- The workspace: `cwd` set to the exact folder when it differs from yours.
  `use_worktree: false` makes the child work in that folder as it is; use
  `use_worktree: true` with a `branch_name` only for a parallel plan that needs
  its own worktree and has an exclusive resource assignment.
- `model` and `effort` from the approved role profile. The app accepts only your
  own model or a cheaper one, and effort at or below yours. Check your own pair
  with `get_session "self"` **before** the bounded agreement: if a child's
  approved pair is above yours, ask the human there to raise this session
  (`set_session_effort` / `set_session_model`) or to accept a named fallback —
  never discover it at launch.
- `permission_mode`: the same as yours for every session in the cohort, so
  cross-session messages are not held for approval (see [messages](#messages)).

Before relying on the child, record `LAUNCH_PENDING <name> <id>` in your own
brief. If the call's outcome is unknown, check `list_sessions {"linked": true}`
before any retry — never start a second copy. A refused start (for example on a
turn that an automated event began) is not a failure to retry: offer the same
brief as an `own_initiative` card or ask the human, and record the pending launch.
A card cannot name a folder (`cwd` is accepted only for a start the human asked
for): it opens in your own folder or a new worktree. When the child's workspace
is another folder, such as a lane worktree, offer no card; ask the human for a
one-line typed go-ahead (`Launch <name>`) and start the child on that turn.

### Automatic handoffs

The human chooses at startup between `handoffs: automatic` (the default, the
profile's `"rollover": "automatic"`) and `manual`. Record the choice in the brief
as a standing item. An assignment adopted without the line uses its profile's
`rollover` value. With `manual`, ask the human before each launch. The planner's
own handoff always waits for the human's yes.

**What the app allows.** A session may start another as `user_asked` only when
the human asked for it in words in that session. The start must also happen on
a turn the human began, or on a chain of child-note turns that follows the
human's last message there:

| The overseer's turn began with | Start |
| --- | --- |
| the human's message | allowed |
| a child's turn-end note, with only child notes since the human's last message here | allowed |
| a child's note, with any other kind of turn since the human's last message (a message, a scheduled task, a finished job or subagent) | refused |
| a `SendMessage` from another session, including a rebound child's `HANDOFF_DUE` | refused |
| a scheduled task, or a background job finishing | refused |

**With `automatic`:**
- **Overseers where the human chose it in words** launch the successor at once,
  with `initiation: "user_asked"` and without asking, when the `HANDOFF_DUE`
  turn is allowed. These are the planner that ran the bounded agreement, an
  owner or orchestrator the human started directly, and any overseer where the
  human typed the standing line below.
- **Other overseers, notably an owner the planner launched or a successor
  planner or owner,** have no such
  words, so they offer a card. To make an owner's launches automatic too, the
  planner gives the human this line to type once in the owner's session: `Start
  successors for your orchestrators automatically when they report HANDOFF_DUE.`
- **When the start is refused, or the overseer lacks the human's words,** offer
  the same brief as an `own_initiative` card and record
  `LAUNCH_PENDING <name> (card)`; when the child's folder differs from yours,
  ask the human for a typed `Launch <name>` instead (a card cannot name a
  folder), record `LAUNCH_PENDING <name> (typed)` and begin the turn's first
  line with `HANDOFF_CARD <name>: type Launch <name>`. Begin the turn's first line with
  `HANDOFF_CARD <name>: start it from the card`. The human starts it with one
  click. Never retry the refused call.

Cards are the normal outcome after a backstop message, for a rebound child,
and for a human-started orchestrator handing off on a job-finished turn.

**Retired overseers.** A retired or relinquished overseer never launches; it
points the human to the current overseer.

**Held notes.** After many automatic turns in a row with no human message, the
app holds notes until the human next writes in the overseer's session. No card
appears, and the source has already relinquished, so that stream stalls until
then. Other assignments keep running. The recorded recovery route covers it: the
backstop when one is scheduled, otherwise the human checking the sidebar. The
[send limit](#messages) is a different hold, on the sender's side.

## Observe startup

The child's first turn-end note arrives as a `<side-sessions-event>` that
continues you. Treat it as a claim, not proof: confirm in the child's current
brief (a file you can read) that it recorded its role, settings, workspace,
skill path, next result or exact pending gate, and check its model and effort
with `get_session <id>`. Only then record the launch as running. Creation success
alone is not running execution.

The child ends its first turn with its acknowledgement and then waits — the
acknowledgement wakes you, not the child. After verifying it, send the child one
`SendMessage` whose first line is `CONTINUE <name>: startup verified, proceed with
<next action>`. That message resumes it. If the acknowledgement named a pending
human gate, send no continuation: the human answers in the child's session.

## Events instead of polling

- **Your own children:** their turn-end notes reach you automatically. Write the
  first line of each turn's final message (and the wrap-up recap) as the
  actionable summary — `DECISION NEEDED: …`, `BLOCKED: …`, `PHASE 3 GREEN, P4
  running`, `HANDOFF_DUE`, `HANDOFF_CARD`, `CONFORMANCE DUE` — so a
  400-character note carries what the launcher needs. When several apply,
  `HANDOFF_DUE` leads and the others follow on the same line. Details live in
  the brief file; the note points to it. A turn that
  changes nothing for the launcher (for example a job still running) ends with
  one line starting `NO ACTION:`; the launcher skips it without reading further.
- **A non-child peer** (for example planner ↔ an owner's orchestrator): use
  `SendMessage` for a concrete event, or `SendMessage` with `notify_when_idle:
  true` for a one-shot notice when that session next goes idle.
- Never poll with `sleep`, repeated `list_sessions`, or "are you done?" messages.
  Read a session's state from its brief file when you need it.

## Messages

`SendMessage` delivers to another local session by its name or handle (from
`list_sessions` / `ListAgents`). Rules:

- Message only for a recommendation, a decision request, a changed assignment or
  dependency, a stop, a handoff or completion — never routine progress.
- Keep a message to about 15 lines: the decision or result, what the recipient
  must do, and the path to a file with the details (a ruling's reasoning, a
  report, a design, evidence). Keep that file in your own durable state, readable
  by the recipient, never in a temporary folder. Required lines stay in the
  message itself: the decision ID, the assignment revision and, for a planner
  ruling, its `Architecture:` line. Every line a message carries stays in the
  recipient's context until its next handoff. The recipient opens the file only
  when it acts on the details.
- Make the first line a self-contained sentence; the recipient's human sees only
  that line until they expand it. Bind it to the assignment revision and, for a
  decision, a decision ID.
- Messages arrive wrapped as `<cross-session-message from="…">`; reply to the
  `from` value. A delivered message is not proof the recipient acted, and silence
  is not agreement.
- A session in a different permission mode holds your messages for its human's
  approval (and may let them expire). Keep the cohort in one permission mode; if a
  delivery notice says a message was held or refused, record it and use the
  recovery route instead of resending.
- **Send limit.** After about 20 cross-session messages since the human last
  typed in your session, the app refuses the next ones ("Not delivered … Paused")
  until the human writes there. A backstop cannot lift it, and every session
  waiting on you stalls. So send at most one message per recipient per turn,
  with all its decisions together. On the first refusal, write each undelivered
  message to a held-replies file in your durable state, one section per
  recipient. End the turn with one first line:
  `BLOCKED: sends paused, type anything here to release <n> held replies (<recipients>)`.
  Send nothing until the human writes; later turns only add to the file. Then
  deliver the held replies, one message per recipient. Never retry a refused send.
- A human gate (a commit approval, a decision the child asked the human) is
  answered by the human in the session that asked it. If the human answers it
  in your session instead, do not relay it as approval: point them to the
  asking session (link it) and send that session at most an advisory note.
- Never ask another session to do something your own session was denied —
  that bypasses the human's permission decision. Route it back to the human.
- Record each message purpose the human authorized (who may message whom, about
  what) in the coordinator's brief; a new direction or purpose needs authority.

## Exclusive claims

Each role assignment has one live session at a time. Claim it at startup and at
every handoff with an atomic create-if-absent file beside the role's state:

```bash
mkdir -p <state-dir>/.claims && ( set -C; printf '%s\n' "<session-id>" > <state-dir>/.claims/<role>-<key>-g<N> )
```

Take `<session-id>` from `get_session "self"`. Keep the claims folder beside the
role's durable state, never in a temporary directory. If the file already exists
and holds your own session id, you are the claimant resuming; if it holds another
id, another session owns that generation: stop without role writes. A successor claims
`g<N+1>` only after the source recorded its relinquishment. Record the claim in
the brief.

## Backstop

Notes arrive when sessions end turns; a session that stalls silently sends none.
For active work, the planner and coordinator agree a review checkpoint and a
maximum interval (see [direction reviews](../../roadmap-planner/references/retained-planning.md#direction-reviews)).
A backstop is the exception, not the default: its message counts as a note
that is not a child's, which turns the next automatic successor launch into a
card.
Offer one only when a role will run unattended for more than a day with no
other session watching. To enforce the interval then, the human may authorize a scheduled task
(`create_scheduled_task` with `fireAt` for one check, or a cron expression)
whose self-contained prompt reads the coordinator's brief file and, if the
recorded checkpoint is overdue, or a conformance check is due (phase commits since
the last checked commit reach the recorded count), sends one `SendMessage` to the
planner or owner naming the overdue item. When nothing is due, the task ends
without a message; it never reviews direction itself. Record the task id in the brief and remove it at
completion or handoff. Without that authority, record a manual recovery route
("the human checks the sidebar after N hours") — never promise a timed wakeup
that nothing will deliver.

## Without session tools

In the terminal CLI, or when `start_session` is unavailable, roles cannot start
or watch each other. Fall back to manual handoffs: write the child startup prompt
to a file in the role's state folder, tell the human the exact folder and command
(`claude "$(cat <prompt-file>)"` run from that folder), and record the launch as
pending until the human confirms. The coordinator then learns about progress
only when the human relays it; say so in the startup agreement.
