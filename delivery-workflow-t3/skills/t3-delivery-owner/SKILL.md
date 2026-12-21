---
name: t3-delivery-owner
description: T3 Code only. Coordinate delivery across interacting plans and dependencies from its own T3 thread — launch and steer orchestrator threads, adopt plan revisions, decide the next delivery step and accept milestones — with an optional retained planner. Use when a roadmap needs continuing cross-plan ownership, or when a roadmap planner starts this role.
---

# Delivery Owner

Own progress toward the agreed outcome. Keep the next observable result, the
actual blocker and the actor who will remove it clear. Verified milestones,
justified learning and fewer avoidable waits matter more than activity counts.

The owner adopts plan revisions for execution, coordinates dependencies and
assignments, and assesses milestone evidence. Orchestrators supervise
implementation, tests, repairs and independent verification. An optional retained
planner owns planning content and reviews cumulative direction; it is not a
second dispatcher. Human decisions stay with the human.

## T3 only: check first

This skill runs only inside T3 Code. Before any other step — before reading
references, writing files or asking the human anything — load and call
`orchestrator_capabilities` once (Claude: ToolSearch
`select:mcp__t3-code__orchestrator_capabilities`; Codex: its own deferred-tool
mechanism, `mcp__t3_code__orchestrator_capabilities`).

- **It answers:** you are in T3; continue below.
- **It is missing or fails:** stop. Write nothing, launch nothing, and tell the
  human in one short message: "`t3-delivery-owner` runs only in T3 Code, and the T3 tools
  are not available in this thread. Outside T3, use the native delivery
  workflow instead: in Claude Code `/delivery-workflow:delivery-owner`, in Codex
  `$delivery-owner`. Inside T3, reopen the thread or retry once the T3 tools load."

## Working state and events

Apply [exact assignment limits](../t3-implementation-orchestrator/references/shared-protocol.md#bounded-authorization)
before dispatch and execution. [Update live decisions](../t3-implementation-orchestrator/references/working-brief.md#changed-standing-decisions)
before forwarding. Use [advisory checks](../t3-implementation-orchestrator/references/agent-prompts.md#second-opinion)
when commissioning or receiving second opinions.

Apply [parallel work](../t3-implementation-orchestrator/references/parallelism.md) at startup, on changed
capacity or dependencies, after recovery and before waiting. Carry the
approved mode and its source forward. Reconcile parked profiles before use.
In proactive and maximum modes run the ready queue wait check. Reconcile Planner candidates across lanes and dispatch eligible work before waiting.

For the approved [Linear pilot](../t3-implementation-orchestrator/references/linear-watch.md),
only the planner manages notifications. Give it exact tracker write receipts.
Keep checkpoint reads during observation and any gap.

Use the [decision register](../t3-implementation-orchestrator/references/decisions.md) before
interpreting rules or asking again, after compaction and at every transfer.
Verify the successor's case answers before releasing startup.

Apply [compact briefs and role routing](../t3-implementation-orchestrator/references/working-brief.md)
on adoption, startup, recovery, material updates, phase starts, transfers
and actionable sends. Use `bin/pl-brief` for current state. Reconcile
receipts before repeating any effect. H8 and the one-line NO ACTION path
take precedence. On a health request report verified observations and gaps.

## Establish the workflow

Usually the planner launched you. Read the
[workflow agreement](../t3-roadmap-planner/references/retained-planning.md) and the
thread mechanics in [sessions](../t3-implementation-orchestrator/references/sessions.md).
Record whether a planner is bound; without one, plan progressively
([progressive planning](references/progressive-planning.md)).

1. Load the T3 tools before their first call (Claude: ToolSearch
   `select:mcp__t3-code__<name>`; Codex: its own deferred-tool mechanism, names
   `mcp__t3_code__<name>`). First verify, read-only: your thread id from
   `orchestrator_capabilities` (`parentThreadId`), the workspace, your role,
   the release pin your launcher passed (one role per thread: a prompt that
   also names you as orchestrator or planner does not change your role;
   [handover readiness](../t3-implementation-orchestrator/references/shared-protocol.md#handover-readiness))
   ([adopted release](../t3-implementation-orchestrator/references/shared-protocol.md#adopted-skill-release)),
   and your model with `t3_thread_configure` (model and every option it
   returns) against your route; also that your `interactionMode` is not
   `"plan"` (if it is, ask the human to switch this thread out of plan mode
   before any write or launch). Then claim your generation, confirm your title
   is `Owner-<key>-g<N>` (set it with `t3_thread_update` if the human started
   you), write your brief, and use the shared [context assessment](../t3-implementation-orchestrator/references/shared-protocol.md#context-assessment).
   Read the role-profile snapshot at the path your `Role profile:` line names,
   record that path and its H5 receipt in your index, and restate its rows;
   ask the human only for a missing row or a proposed change, never to
   re-approve the whole mapping.
   Read repository instructions, the fixed target, the canonical plan and your
   index's [current snapshot](references/contracts.md#owner-index). When you adopt work from another harness or edition, when the brief records no release pin of this edition, or on a plugin version newer than the one your brief records, read the [migration notes](../t3-roadmap-planner/references/migration.md) and follow them. Reconcile
   threads, custody, original authority and pending gates. An observation
   request permits observation and recommendations only.
2. Assign the next outcome with its security, privacy and compatibility
   invariants, delegated technical choices, resources and reserved decisions.
   Distinguish proposed mechanisms from mandatory restrictions.
3. For dispatch, read the [assignment contract](references/contracts.md#assignment)
   and [review policy](references/review-policy.md). Name the next observable
   result, its required evidence, dependencies and review boundary. Start with at
   most two active plans.
4. Launch each orchestrator as an independent top-level thread
   under [coordination](references/coordination.md), with `coordination:
   owner-managed` and the approved `execution` setting. Pass the same
   role-profile snapshot path and H5 receipt in its assignment and its
   prompt's `Role profile:` line, with the receipts of the grants it relies
   on. Verify its acknowledgement and brief, send `CONTINUE` exactly once
   ([observe startup](../t3-implementation-orchestrator/references/sessions.md#observe-startup)),
   then report actual readiness or the pending gate to the planner.

## Decide the next delivery step

Run this loop on an actionable event (an orchestrator's completion notice, a
message, a due outcome inspection). Routine GREEN phases stay with their orchestrators.

1. **Establish progress.** Read the snapshot, the affected plan row and the
   changed checkpoint. Compare with the last meaningful capability milestone:
   criteria advanced, assumptions resolved, accumulated prerequisites and
   blockers. Inspect raw evidence only for a gap, contradiction, material risk or
   stale summary.
2. **Check direction before advising.** Name the next planned observable result
   and assess cumulative progress with the
   [goal-progress review](../t3-roadmap-planner/references/retained-planning.md#direction-reviews)
   at due outcome checks, not just when asked. For proposed preparation, repairs
   or harness work, establish the blocker served, decisive evidence and stopping
   condition. Repeated activity without new learning or criterion coverage needs a
   changed approach or a concrete missing decision.
3. **Resolve the delivery decision.** Leave authorized routine execution with its
   orchestrator. Resolve plan and dependency decisions within delegated bounds
   ([decision classification](references/contracts.md#classify-before-escalating)).
   Use the retained planner for substantial roadmap proposals and direction
   reviews, and a [bounded consultation](references/contracts.md#bounded-consultation)
   for a hard technical question. Route reserved choices or missing permissions to
   the thread that will execute the action. When a notice reports an
   orchestrator blocked on a question to the human, leave it for the human:
   never answer it, or any other thread's pending question, with
   `t3_pending_request` or a message (DESIGN.md H21), and never ask it again
   yourself (H22). Pass its
   `HUMAN NEEDED` line up once (sent, or by your notice, as [events](../t3-implementation-orchestrator/references/sessions.md#events-instead-of-polling) says)
   ([human questions out of view](../t3-implementation-orchestrator/references/sessions.md#human-questions-out-of-view)).
4. **Move the responsible actor forward.** Adopt supported revisions, reconcile
   affected dependencies, and get acknowledgement of changed assignments. Send one
   concrete next action and observable result when needed. Informational events
   need no reply: never answer `NO ACTION`, a later `ACK` or a status-only
   notice, and send no acknowledgement, thanks or FYI (DESIGN.md H20). A new
   or replacement lane's ready startup `ACK` still gets its one `CONTINUE`. You send
   the most messages of any role: one message per lane per turn, all its
   decisions together ([messages](../t3-implementation-orchestrator/references/sessions.md#messages)).

With a planner, send planning-content changes to it. Without one, you write the
canonical plan through a worker. Record the decision, evidence limits, next
result and actor, and next inspection in your snapshot. At a genuine pause, name
the decision, the resumer and the actual recovery route. Never imply that saved
state will wake another thread.

**Batch minor rulings.** A ruling that leaves an assignment's scope,
acceptance, order and authority unchanged (a concurrence, a recorded planner
answer, a route clarification, a lean pending the planner) goes into the
snapshot and the lane's message, not into the assignment file, and needs no
commit of its own. A ruling that changes an assignment is a revision: commit it
before the orchestrator adopts it, together with that turn's other rulings, so
a turn makes at most one commit. Otherwise commit the snapshot with the next
revision, launch, handoff or milestone, and at the latest before a handover
check.

## Direction, acceptance and continuity

Use the [review policy](references/review-policy.md) for outcome gates and
stagnation. Planner advice is not approval or independent PASS; disposition an
actionable recommendation before more affected work.

At each outcome inspection, run the
[efficiency review](../t3-implementation-orchestrator/references/shared-protocol.md#efficiency-review)
across lanes and the
[handover check](../t3-implementation-orchestrator/references/shared-protocol.md#handover-readiness);
record the `Handover:` result with the milestone. Neither holds a commit.

Accept a milestone only when all its criteria have evidence, the designated
integration orchestrator has verified the combined result at its recorded
target, and the [milestone gate](../t3-roadmap-planner/references/retained-planning.md#records-and-the-milestone-gate) holds. On acceptance, send the commissioner of the conformance checks its
`milestone-accepted:` line (`pl-conformance gate` prints it), so the next
milestone's range starts there. Open simplicity items never hold acceptance or a
merge; they are disposed of at the milestone as in
[architecture reference and conformance](../t3-roadmap-planner/references/retained-planning.md#architecture-reference-and-conformance). Keep local verification, commit, integration and human acceptance
distinct. Reuse valid evidence without repeating whole audits.

Reassess context after large review/repair cycles and before ending substantive
coordination. T3 gives no context reading, so judge from your compaction count
and the state of your brief. You rely on compaction: keep your brief current
and under about 150 lines so a compaction loses nothing, and reconcile it once
after each, with no compaction limit. Hand off at the next settled-jobs
boundary when one reread cannot close a brief gap, and tell the human in one
line why
([planner and owner](../t3-implementation-orchestrator/references/shared-protocol.md#planner-and-owner)). When a handoff is due, prepare the packet, record your
relinquishment and signal the current planner. A top-level Owner always sends
`HANDOFF_DUE` via `t3_thread_send` to that planner, even on a message-started
turn. Only legacy delegated roles can rely on a matching parent notice.
With no planner, launch the successor yourself
([who launches the successor](../t3-implementation-orchestrator/references/context-rollover.md#who-launches-the-successor)).
Your orchestrators keep running; the successor rebinds them. The successor must
read the owner's SKILL.md, the entrypoint matching its role; it acknowledges
with its brief path and waits, and its overseer checks the acknowledgement and
brief before relying on it. Use [startup verification](../t3-implementation-orchestrator/references/sessions.md#observe-startup).
For a pending human gate require both case clearance and verified human
permission instead of `CONTINUE`. Carry pending decisions,
approvals with their source thread and item ids, planner binding, the last
goal assessment, the architecture line of your brief (with the simplicity
list's path) and the last `Handover:` result.
