# Review Scope and Timing

Set this policy when preparing an assignment and reuse it at its checkpoints.
Cheap tests, orchestrator inspection, independent phase verification and owner
outcome review serve different purposes; none substitutes for another.

## Phase boundaries and normal verification

A phase delivers a coherent, reviewable behavior or resolves a meaningful risk.
Group small related edits; split before a risky decision creates substantial
dependent work. Do not merge frozen phases or skip required reviews mid-run to
save tokens. Independent verification precedes every substantive GREEN, and UI
review covers affected user-visible behavior. Repair reviews cover the changed
boundary; a new reviewer, handoff or unrelated commit does not require a
whole-plan audit.

## Design review and early integration

Apply the shared [consequential design review](../../t3-implementation-orchestrator/references/shared-protocol.md#consequential-design-review)
and [early integration check](../../t3-implementation-orchestrator/references/shared-protocol.md#early-integration-check).
The owner records applicability and dependent work in the assignment; it cannot
independently review its own plan. Across interacting plans, the owner names one
integration orchestrator and an integration assignment with the triggering
deliverables, target and dependent work. Missing or failing evidence blocks only
dependent expansion. Keep final combined milestone verification.

## Outcome boundaries and stagnation

At assignment setup agree a required **owner outcome inspection** at the next
meaningful capability or dependency boundary, including the evidence expected
and the actions gated on it. If a long assignment has no nearer boundary, use at
most three completed substantive phases as a backstop. Short plans may use
completion. Record the boundary in the assignment.

At a due boundary the orchestrator settles its jobs, saves a compact cumulative
delta and ends its turn with `WAITING_OWNER outcome inspection`. GREEN work keeps
its commit authority; new dependent phase starts pause until the owner records an
actual inspection. A receipt, handoff, planner recommendation or silence is not
inspection.

The owner applies the [goal-progress assessment](../../t3-roadmap-planner/references/retained-planning.md#direction-reviews)
before advising on the next technical question, comparing with the last
meaningful capability milestone as well as the previous review. Reassess the whole
slice when prerequisites accumulate, or when a lane's
[`Repeat:` line](../../t3-implementation-orchestrator/references/shared-protocol.md#efficiency-review)
shows a costly repeat that could change the next step. Check each phase's model
against its assessed tier; one above it with no `Upgrade:` reason goes back to
the orchestrator ([phase capability](../../t3-implementation-orchestrator/references/phase-capability.md#choose-plan-detail-or-implementer-strength)). Each outcome inspection also runs the
[efficiency review](../../t3-implementation-orchestrator/references/shared-protocol.md#efficiency-review)
across the lanes' `Cost:` lines (a cost one lane causes another, such as
competing for a serialized heavy run, is visible only here) and the
[handover check](../../t3-implementation-orchestrator/references/shared-protocol.md#handover-readiness). If aligned, release the coordination gate
and dispatch already approved work; drift is resolved under decision
classification and assignment acknowledgement.

Assess stagnation at terminal jobs and checkpoints inside unfinished phases too:
expanding preparation, repeated repairs without new evidence, or a repeatedly
postponed next result trigger the direction review. With a bound planner, record
its review checkpoint and maximum interval in the assignment and ask it for a
cumulative assessment at early drift triggers. Without one, the owner performs the
same check, keeps the [architecture reference](../../t3-roadmap-planner/references/retained-planning.md#architecture-reference-and-conformance),
runs its conformance checks, and uses a bounded consultation for unresolved
consequential questions. Each assignment names the reference and the invariants
its slices touch (the assignment's architecture line). Two materially similar red cycles and autopilot's two failed distinct
repairs keep their stops; advice never resets them. Planner reviews are advisory
unless a specific required decision is unresolved; never add a planner signature
to every gate.

## Tune with evidence

Judge owner effectiveness by accepted milestones, avoidable stalls, duplicated
work, rework and integration defects — not shorter messages. Adjust future phase
sizes and checkpoints with the required authorization, keeping acceptance and
required assurance intact.
