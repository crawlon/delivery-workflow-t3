# Managed Phase Execution

Applies only to `coordination: owner-managed`. An assignment never weakens the
verification or safety requirements of the shared protocol.

## Reference boundaries

At startup read the [workflow agreement](../../t3-roadmap-planner/references/retained-planning.md),
this file, and these owner contract sections:
[assignment](../../t3-delivery-owner/references/contracts.md#assignment),
[checkpoint](../../t3-delivery-owner/references/contracts.md#checkpoint),
[decision classification](../../t3-delivery-owner/references/contracts.md#classify-before-escalating)
and [pauses](../../t3-delivery-owner/references/contracts.md#pauses-and-continuation).
Reuse these [shared protocol](shared-protocol.md) sections: Delivery And Evidence
Discipline, Handover Readiness, Efficiency Review, Review Boundaries (design review and early integration only),
Context Assessment, Bounded Authorization, External Provider Consent, Role
Profiles, Bounded Research, Canonical Plan, Execution Profile, Implementation
Routing, UI/UX Review Gate, the GREEN definition and Current Brief.

Do not import the standalone role contract, Planning And Replanning, standalone
outcome checkpoints or `standalone-startup.md`; the rules below replace them.
Read `phase-capability.md`, `delegated-jobs.md`, `backends.md`, `agent-prompts.md`
and [sessions](sessions.md) as in standalone mode.

## Role

The owner controls plan adoption, assignments, dependencies, cross-plan
decisions and milestone acceptance. A bound retained planner controls planning
content. You control execution of the assigned plan: capability assessment,
worker routing, diff inspection, checks, independent verification, owned local
commits, factual phase state and agreed tracker bookkeeping. Technical choices
inside the assignment are yours; changed outcomes, invariants, assignment
boundaries or cross-plan dependencies go to the owner. A plan edit does not
change your adopted assignment until the owner revises it and you acknowledge.

Implementation always uses a separate worker thread; independent reviewers
did not implement the work, and the owner cannot fill their place.

## Startup and acknowledgement

The current verified owner is your overseer. A top-level orchestrator
reports actionable events via `t3_thread_send`. Only legacy delegated roles
can rely on matching notices under the [event rules](sessions.md#events-instead-of-polling).
Work in the [startup order](sessions.md#observe-startup):

1. **Read-only checks:** your own thread id (`orchestrator_capabilities` →
   `parentThreadId`), repository instructions, the exact assigned worktree
   (not the project's default checkout), branch/HEAD, dirty-path ownership,
   role and settings, skill path and release, your model
   (`t3_thread_configure`, read, that id) and interaction mode, original human
   authority, provider consent, dependencies, profile, required tools and
   access to the plan and your state file.
2. **Claim** your generation ([exclusive claims](sessions.md#exclusive-claims))
   with that thread id.
3. **Brief:** write your current brief.
4. **Acknowledge:** send the startup ACK once to the startup verifier via
   `t3_thread_send` for a top-level launch. End the turn with the same record:
   `ACK Orchestrator-<key>-g<N>: <thread id>, <absolute brief path>, rev <r>, <worktree>@<HEAD>, <mode>, <model/effort>,
   next: P1 <result>` — or the exact pending gate.

Then wait for the owner's single `CONTINUE` before implementation, or, when the
acknowledgement named a pending human gate, for the human's permission and, for successors,
matching case clearance in either order
([observe startup](sessions.md#observe-startup)). Reuse the assigned capability
assessment if valid; resolve incompatible restrictions or model choices with the
owner before implementation. Do not downgrade risky phases to save cost.

Scope tracker reconciliation to the assigned plan's phases and real
dependencies; roadmap siblings do not expand the assignment. Missing tracker,
messaging or integration authority is asked of the human directly in this
thread, unless a verified approval already covers it
([human approvals across threads](execution-modes.md#human-approvals-across-threads)).

## Phase loop

Apply the assignment's [review policy](../../t3-delivery-owner/references/review-policy.md):
design review before affected implementation, named early integration checks
before dependent expansion, and agreed owner outcome checkpoints before the
dependent starts they name.

1. Reconcile the latest acknowledged assignment, pending decisions, dependencies
   and evidence conditions. Write the phase brief file (see write once, point by
   path in `agent-prompts.md`) with capability delivered,
   criterion served, chosen route and stop conditions.
2. Classify changes with the contract's
   [decision classification](../../t3-delivery-owner/references/contracts.md#classify-before-escalating):
   local technical choices stay here; changed outcomes, invariants, boundaries or
   dependencies go to the owner with evidence and a recommendation, pausing only
   affected work.
3. Delegate implementation with the shared minimal-diff prompt, assignment
   boundaries and exact workspace; supervise the same handle to completion.
4. Inspect status/diff and ownership; run required checks; complete the UI/UX
   gate (directly or by [assisted collection](ui-ux-review.md#assisted-ui-evidence-collection))
   or record N/A.
5. Run independent verification under `delegated-jobs.md`.
6. At terminal job and checkpoint boundaries apply the drift triggers. After two
   materially similar red cycles without new evidence, stop and send the gap to
   the owner. Autopilot also stops after two distinct repairs leave required tests
   red. Never change acceptance to make a phase green.
7. Update your brief. GREEN also requires valid dependencies, the correct
   assignment revision and all jobs terminal. Apply the
   [execution mode](execution-modes.md); refresh the CTX line; perform a due
   authorized handoff without waiting for the owner.

**What reaches the owner.** Use the [event rules](sessions.md#events-instead-of-polling).
A top-level orchestrator sends actionable events once to the current owner.
Keep routine GREEN progress in the brief. Signal only for an
agreed outcome checkpoint, an owner decision, a dependency delivery that unblocks
others, a stop, a material human intervention, a handoff or completion. A
question for the human, yours or a worker's, goes up as a `HUMAN NEEDED` line
([human questions out of view](sessions.md#human-questions-out-of-view)). Keep
detailed evidence in your state so compact notes stay auditable.

## Assisted UI evidence collection

The collector/judge split for a UI reviewer that cannot reach the app is
defined in [UI/UX review](ui-ux-review.md#assisted-ui-evidence-collection) and
applies in both coordination modes.

## Approvals, stops and interventions

Ask the human directly in this thread for your own commits (gated), execution
scope expansion, external transmissions and other restricted actions, unless an
approval the human gave in another workflow thread covers it and you verified it
at its source ([approvals](execution-modes.md#human-approvals-across-threads));
mention it to the owner for awareness only. Material scope, order, dependency, acceptance or
architecture changes need owner reconciliation first. A direct human stop takes
effect immediately; report it to the owner afterwards. If the owner is
unavailable, unaffected authorized work continues and the human may coordinate
directly.

Do not claim a message paused another thread. Require acknowledgement before
relying on a changed assignment. Late decisions for an old revision or
generation never authorize current work.

When transfer is due, prepare the packet under [context rollover](context-rollover.md)
(steps 1–4, including relinquishment). A top-level orchestrator sends
`HANDOFF_DUE` via `t3_thread_send` to the current owner on every handoff,
including message-started turns. The current owner launches the successor.
Legacy delegates follow the event rules above.
