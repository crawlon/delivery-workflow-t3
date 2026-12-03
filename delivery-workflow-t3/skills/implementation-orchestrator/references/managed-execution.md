# Managed Phase Execution

Applies only to `coordination: owner-managed`. An assignment never weakens the
verification or safety requirements of the shared protocol.

## Reference boundaries

At startup read the [workflow agreement](../../roadmap-planner/references/retained-planning.md),
this file, and these owner contract sections:
[assignment](../../delivery-owner/references/contracts.md#assignment),
[checkpoint](../../delivery-owner/references/contracts.md#checkpoint),
[decision classification](../../delivery-owner/references/contracts.md#classify-before-escalating)
and [pauses](../../delivery-owner/references/contracts.md#pauses-and-continuation).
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

The owner launched you; it is your coordinator and receives your completion
notices.
Before acknowledging, verify repository instructions, the exact assigned
worktree (not the project's default checkout), branch/HEAD, dirty-path
ownership, original human authority, provider consent, dependencies, profile,
required tools and access to the plan and your state file. Claim your generation
([exclusive claims](sessions.md#exclusive-claims)) with the thread id
`orchestrator_capabilities` reports as `parentThreadId`, and check your model
with `t3_thread_configure` (read, that id).

Acknowledge by writing your current brief and ending the turn with a first line
like `ACK Orchestrator-<key>-g<N>: rev <r>, <worktree>@<HEAD>, gated, Opus 5.5/high,
next: P1 <result>` — or the exact pending gate. Then wait for the owner's
`CONTINUE` message before implementation (or the human's answer to the gate). Reuse the assigned capability
assessment if valid; resolve incompatible restrictions or model choices with the
owner before implementation. Do not downgrade risky phases to save cost.

Scope tracker reconciliation to the assigned plan's phases and real
dependencies; roadmap siblings do not expand the assignment. Missing tracker,
messaging or integration authority is asked of the human directly in this
thread, unless a verified approval already covers it
([human approvals across threads](execution-modes.md#human-approvals-across-threads)).

## Phase loop

Apply the assignment's [review policy](../../delivery-owner/references/review-policy.md):
design review before affected implementation, named early integration checks
before dependent expansion, and agreed owner outcome checkpoints before the
dependent starts they name.

1. Reconcile the latest acknowledged assignment, pending decisions, dependencies
   and evidence conditions. Write the phase brief file (see write once, point by
   path in `agent-prompts.md`) with capability delivered,
   criterion served, chosen route and stop conditions.
2. Classify changes with the contract's
   [decision classification](../../delivery-owner/references/contracts.md#classify-before-escalating):
   local technical choices stay here; changed outcomes, invariants, boundaries or
   dependencies go to the owner with evidence and a recommendation, pausing only
   affected work.
3. Delegate implementation with the shared minimal-diff prompt, assignment
   boundaries and exact workspace; supervise the same handle to completion.
4. Inspect status/diff and ownership; run required checks; complete the UI/UX
   gate (directly or by [assisted collection](#assisted-ui-evidence-collection))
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

**What reaches the owner.** While the current owner is your launcher, every turn
end wakes it with a completion notice, so make the first line actionable. If
your brief records a different current owner (the owner was replaced), send each
actionable event to it with `t3_thread_send` as well
([rebinding](context-rollover.md#who-launches-the-successor)).
Keep routine progress out of both: a GREEN phase is a
one-line status, not a request. Send a message (or end the turn with a
`DECISION NEEDED` / `BLOCKED` / `WAITING_DEPENDENCY` first line) only for an
agreed outcome checkpoint, an owner decision, a dependency delivery that unblocks
others, a stop, a material human intervention, a handoff or completion. Keep
detailed evidence in your state so compact notes stay auditable.

## Assisted UI evidence collection

Before a UI gate, check that the selected UI reviewer can reach the running app
from its own thread (the `preview_*` tools and the target URL). When it cannot,
and another authorized thread can (often this one), split the gate in two roles
instead of skipping or duplicating it:

- **Judge:** the independent UI reviewer. It did not implement the phase. It
  names the interactions, states, viewports and evidence it needs, judges the
  raw captures, and may ask for missing coverage. It returns the verdict.
- **Collector:** one authorized thread with preview access (not the
  implementer). It follows [UI/UX review](ui-ux-review.md) sections 1–2 on the
  actual target: proves the app serves the current worktree and candidate, runs
  the real sequence, and saves raw snapshots, screenshots and console output
  with stable paths, its identity and its limits. It gives no verdict, and its
  summary never replaces the raw captures.

Agree the split once, before bulk capture: record the collector, the judge, the
coverage list and the evidence folder in the phase brief, and in the UI prompt
replace the "open the app yourself" step with that assignment. The verdict
records that collection was assisted and what it could not show. Missing
required coverage still blocks GREEN unless the human waives that scope.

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
(steps 1–4, including your relinquishment) and signal `HANDOFF_DUE` to the
current owner; it starts the successor, so the successor's notes reach it.
