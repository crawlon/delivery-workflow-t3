# Owner Coordination

Owner-specific use of the shared [session mechanics](../../implementation-orchestrator/references/sessions.md).

## Launch only the authorized cohort

Launch an orchestrator session only when its assignment is READY, the human's
authority covers that launch, and capacity allows (default at most two active
plans). Use [launch a role session](../../implementation-orchestrator/references/sessions.md#launch-a-role-session)
with the orchestrator startup prompt (the planner's
[child startup prompt](../../roadmap-planner/references/workflow-startup.md#child-startup-prompt),
filled from the assignment, with `coordination: owner-managed`). Parallel plans
get separate worktrees (`use_worktree: true` with a `branch_name`) and disjoint
owned paths. Record `LAUNCH_PENDING` in the role directory, observe startup, and
record the acknowledgement before dependent dispatch. Reuse a suitable existing
session instead of launching another.

## Readiness and parallel work

Reserve implementation and review capacity for active plans before preparing the
next one. Independent plans run in parallel; dependent plans wait for the
producer's verified delivery (WAITING_DEPENDENCY with the exact revision or
commit needed). Check for reciprocal waits before letting two plans pause on each
other; route a cycle to a decision once.

## Events

Your orchestrators' turn-end notes continue you automatically. On each note:
read its first line; if it is routine (`PHASE n GREEN`), update the plan row only
if the index needs it and end your turn quietly. Act on `ACK`, `DECISION NEEDED`,
`WAITING_OWNER`, `WAITING_DEPENDENCY`, `BLOCKED`, `HANDOFF_DUE`, `CONFORMANCE DUE` and completion. For
anything you need from a session you did not launch (the planner), use
`SendMessage`. Never poll.

When the planner is bound, relay to it only direction-relevant events: a reached
planner review checkpoint, drift triggers, a due conformance check, a completed
milestone, or a planning conflict. While the planner that launched you is the current planner, your turn-end notes
reach it, so keep their first line meaningful for it too. If your brief records a
different current planner (the planner was replaced), send every planner-bound
event — including `HANDOFF_DUE` — to it by `SendMessage`, because your notes still
go to the retired session.

## Integration and completion

Integration is an assignment to one designated integration orchestrator with
explicit merge and commit authority over the target. The integration
orchestrator does not merge a milestone until the chunk review (the
conformance check) covers its HEAD with no open blocker. Accept a milestone
only after integration verifies the combined result at the recorded target and
that chunk review is clear, then
report `INTEGRATED` and ask the human for acceptance where required. Report
remaining unperformed push, deploy or release actions; never perform them without
their own authority.

## Handoff and owner failure

Owner handoff: settle your own jobs, write the packet and record your
relinquishment ([context rollover](../../implementation-orchestrator/references/context-rollover.md#who-launches-the-successor),
steps 1–4). With a planner, signal `HANDOFF_DUE` to the current planner — in your
turn-end note if it is your launcher, otherwise by `SendMessage` — so it launches
your successor. With no planner (the human started you), launch your
successor yourself. Your orchestrators keep running. The successor claims the
next generation and rebinds each active orchestrator: it sends its name and id,
and the orchestrator acknowledges in its brief. Until each orchestrator hands
off, its actionable events arrive as messages, because its notes still reach the
retired session. Record the binding change in the role directory.

Orchestrator handoff: when an orchestrator signals `HANDOFF_DUE` (note or
message), you, as its current overseer, launch its successor from its packet —
automatically only if the brief records `handoffs: automatic` and the human
started you or typed the standing line in this session; otherwise offer the card
(automatic; for a lane in another folder ask for a typed `Launch <name>`) or ask the human (manual) ([automatic handoffs](../../implementation-orchestrator/references/sessions.md#automatic-handoffs)).
That makes you the successor's launcher, so its notes reach you — even if the
retiring orchestrator was launched by a previous owner.

If the owner session is unavailable, orchestrators continue unaffected authorized
work, and the human or planner may recover coordination by launching a successor
from the last snapshot.
