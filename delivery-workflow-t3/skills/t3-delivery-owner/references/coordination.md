# Owner Coordination

Owner-specific use of the shared [thread mechanics](../../t3-implementation-orchestrator/references/sessions.md).

## Launch only the authorized cohort

Launch an orchestrator thread only when its assignment is READY, the human's
authority covers that launch, and capacity allows (default at most two active
plans). Use [launch a role session](../../t3-implementation-orchestrator/references/sessions.md#launch-a-role-session)
with the orchestrator startup prompt (the planner's
[child startup prompt](../../t3-roadmap-planner/references/workflow-startup.md#child-startup-prompt),
filled from the assignment, with `coordination: owner-managed`, your own
release pin, the same role-profile snapshot path and H5 receipt as your own
`Role profile:` line, and the receipts of the grants the orchestrator relies on):
`delegate_task` with `mode: "async"`, the canonical name as
`title`, a stable `clientRequestId`, the assignment's `target.projectId`,
`interactionMode: "default"` and the approved provider, model and options. Parallel plans get
`isolation: "worktree"` and disjoint owned paths; the child's checkout starts
from your current commit, so commit what it must see first, and record the
worktree path and branch it reports. Record `LAUNCH_PENDING` in the role
directory and [observe startup](../../t3-implementation-orchestrator/references/sessions.md#observe-startup): the acknowledgement names its brief
path; check the brief and its model, then send `CONTINUE` exactly once for that
verified ready acknowledgement (withheld while it names a pending human gate,
never in reply to a routine status or `NO ACTION` turn), and record the
acknowledgement before dependent dispatch. Reuse a suitable existing thread instead of launching another; after
an unknown launch outcome, check `t3_thread_list` and retry only with the same
`clientRequestId`.

## Readiness and parallel work

Reserve implementation and review capacity for active plans before preparing the
next one. Apply the [approved mode](../../t3-implementation-orchestrator/references/parallelism.md) to independent plans (preserve existing scheduling while pending); dependent plans wait for the
producer's verified delivery (WAITING_DEPENDENCY with the exact revision or
commit needed). Check for reciprocal waits before letting two plans pause on each
other; route a cycle to a decision once.

## Events

Match [event keys](../../t3-implementation-orchestrator/references/working-brief.md#addresses-and-events)
before forwarding. A repeat with no new action ends in one NO ACTION line.

Your orchestrators' completion notices and messages continue you (an
orchestrator also sends each line you act on, because notices do not chain:
[events](../../t3-implementation-orchestrator/references/sessions.md#events-instead-of-polling)).
A notice and a message with the same line are one event. On each: read its
first line (after any `HUMAN NEEDED` lines); on a routine `PHASE n GREEN` that changes no capacity or dependencies,
update the plan row only if the index needs it and end your turn quietly.
A run started by a `NO ACTION:` notice ends with one line, its only tool call
the failed-child check below when you wait on another orchestrator
([events](../../t3-implementation-orchestrator/references/sessions.md#events-instead-of-polling)). Act on
`ACK`, `HUMAN NEEDED`, `DECISION NEEDED`, `WAITING_OWNER`, `WAITING_DEPENDENCY`, `BLOCKED`,
`HANDOFF_DUE`, `CONFORMANCE DUE`, `FAILED CHILD` and completion. Send an
orchestrator no acknowledgement, thanks or FYI, and put every decision for a
lane in one message per turn ([messages](../../t3-implementation-orchestrator/references/sessions.md#messages), DESIGN.md H20). Pass up
only `HUMAN NEEDED` lines and the planner-bound events listed below; the rest
stays in your index, which the planner reads at its review checkpoint. Start
a final message with nothing for the planner with `NO ACTION:`. Pass them up as
[events](../../t3-implementation-orchestrator/references/sessions.md#events-instead-of-polling) says: with `t3_thread_send` when an
orchestrator's notice started your turn or the planner was replaced,
otherwise by your turn's own notice. A repeat is `NO ACTION`. Never poll. Before
ending a turn in which you wait on an orchestrator, check for a failed child
([a failed child](../../t3-implementation-orchestrator/references/sessions.md#a-failed-child)).

When a notice reports an orchestrator blocked on a question to the human, the
question is the human's: read it if you need to know what is pending, record
the lane as WAITING_HUMAN, and never answer it, or any other thread's pending
question, with `t3_pending_request` or a message (DESIGN.md H21). Pass its `HUMAN NEEDED` line up once, never asking it again in your own
words (H22): at the top of your turn when the planner launched you, and also
by `t3_thread_send` when an orchestrator's notice started your turn or your
brief records a different current planner; at the top of your reply when the
human started you
([human questions out of view](../../t3-implementation-orchestrator/references/sessions.md#human-questions-out-of-view)).
An approval you see there counts for your own actions only after you
verify it at its source
([approvals](../../t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads)).

**Planner-bound events** (the one list, DESIGN.md H20). When the planner is
bound, relay to it only: a reached planner review checkpoint, drift
triggers, a due conformance check (`CONFORMANCE DUE`), a milestone ready for
acceptance or completed, `HANDOFF_DUE`, a planning conflict or plan revision
request, a direction-review result, completion, and a failed child you
cannot recover. Pass each to the current planner in your brief by the same
rule: send it with `t3_thread_send` after a notice-started turn or once the
planner was replaced, because your notice does not reach it then (it goes
to the retired thread).

## Integration and completion

Integration is an assignment to one designated integration orchestrator with
explicit merge and commit authority over the target. The integration
orchestrator does not merge a milestone until the [milestone gate](../../t3-roadmap-planner/references/retained-planning.md#records-and-the-milestone-gate) holds. Accept a milestone
only after integration verifies the combined result at the recorded target and
that chunk review is clear (open simplicity items never hold it; they are
disposed of at the milestone under
[architecture reference and conformance](../../t3-roadmap-planner/references/retained-planning.md#architecture-reference-and-conformance)), then
report `INTEGRATED` and ask the human for acceptance where required. Only
you open a pull request, on a typed go-ahead verified at its source or a
recorded standing exception (DESIGN.md H26). Whoever
accepts sends the commissioner of the conformance checks the
`milestone-accepted:` line `pl-conformance gate` printed. Report
remaining unperformed push, deploy or release actions; never perform them without
their own authority.

## Handoff and owner failure

Owner handoff: settle your own jobs, write the packet and record your
relinquishment ([context rollover](../../t3-implementation-orchestrator/references/context-rollover.md#who-launches-the-successor),
steps 1–4). With a planner, signal `HANDOFF_DUE` to the current planner — in your
turn's final message if it is your launcher, otherwise with `t3_thread_send` —
so it launches your successor. With no planner (the human started you), launch
your successor yourself. Your orchestrators keep running. The successor reads
the owner's SKILL.md (its launcher confirms that in the acknowledgement),
claims the next generation and rebinds each active orchestrator: it sends its
name and thread id with `t3_thread_send`, and the orchestrator acknowledges in
its brief. Until each orchestrator hands off, its actionable events arrive as
messages, because its completion notices still reach the retired thread.
Record the binding change in the role directory.

Orchestrator handoff: when an orchestrator signals `HANDOFF_DUE` (notice or
message), you, as its current overseer, launch its successor from its packet —
without asking if the brief records `handoffs: automatic`, otherwise after the
human's yes in your thread (`manual`)
([automatic handoffs](../../t3-implementation-orchestrator/references/sessions.md#automatic-handoffs)).
That makes you the successor's launcher, so its notices reach you — even if
the retiring orchestrator was launched by a previous owner. For a worktree
lane, you still launch the successor yourself, never through a human-opened
thread: `delegate_task` with `isolation: "shared"` and the continuation prompt
naming the lane's exact absolute worktree path from the role directory, where
the successor runs every command and works only. The successor acknowledges
with its brief path and waits. Confirm in its acknowledgement and brief that it
read the orchestrator's SKILL.md at the recorded release pin and works in the
recorded workspace, then send `CONTINUE` once
([observe startup](../../t3-implementation-orchestrator/references/sessions.md#observe-startup)).

If the owner thread is unavailable, orchestrators continue unaffected authorized
work, and the human or planner may recover coordination by launching a successor
from the last snapshot.
