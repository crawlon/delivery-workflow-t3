# Phase Capability Assessment

Run this assessment for every phase before approving the execution profile; reuse
it while the relevant scope, plan detail, and risk remain unchanged. It matches
phase difficulty and plan detail to the least expensive implementer that can
execute reliably without narrowing the goal or acceptance criteria.

Capability tiers describe phase requirements, not fixed model rankings. Use the
active profile's implementer routes when they meet those requirements. The
assessment does not automatically select the largest model or maximum reasoning;
preserve the user's compatible implementation profile. Judge from facts already
gathered — do not call a model to score.

## Shape phase boundaries

At startup, assess whether phase boundaries make verification useful: group
related mechanical edits into coherent, reviewable behavior, and split before a
consequential unchecked decision creates substantial dependent work. Do not split
by file or task count, or keep an oversized phase merely because a strong
implementer is available. Material revisions to an approved plan still need the
active mode's authority and plan/tracker reconciliation; do not regroup phases
mid-run to avoid required reviews. Record applicable design reviews, early
integration checks and outcome milestones in the plan.

## Classify the phase

Use one complexity class:

- **TINY:** a bounded change in one familiar area, an established pattern, one
  clear acceptance check, and no material architecture, data, auth, concurrency,
  migration, public-contract, or cross-package decision.
- **ROUTINE:** several coordinated edits or normal repository exploration, but
  the behavior is understood, local patterns exist, and risks are conventional.
- **COMPLEX:** ambiguous root cause or design, cross-package behavior, novel
  architecture, migration/schema/public contract, concurrency, auth/security,
  production/shared-data risk, or likely multi-iteration exploration.

Classify the plan separately:

- **THIN:** implementer-critical behavior, scope, acceptance checks,
  dependencies, constraints, risks, verification, or stop conditions are
  missing or materially ambiguous.
- **ADEQUATE:** a routine or strong implementer can act without guessing product
  intent; objective, boundaries, checkable acceptance criteria, dependencies,
  important invariants, verification, and open decisions are explicit. Some
  bounded repository exploration may remain.
- **DETAILED:** the plan also identifies relevant seams or likely files,
  behavior and error states, sequencing, compatibility/data implications,
  concrete checks, and stop conditions closely enough that a basic implementer
  can follow it with little interpretation.

Do not reward verbosity. Detail counts only when it removes a real implementation
decision or makes verification more deterministic. New prerequisites must pass
the delivery test in `shared-protocol.md`; the drift checkpoint is a short
orchestrator reassessment, not a new planning or documentation phase.

## Choose plan detail or implementer strength

Use this matrix as the default recommendation:

| Phase | Plan | Recommendation |
| --- | --- | --- |
| TINY | THIN | Fill the missing details to ADEQUATE, then use the simplest capable implementer. |
| TINY | ADEQUATE or DETAILED | Recommend the simplest capable implementer. |
| ROUTINE | THIN | Fill blocking gaps to ADEQUATE before starting. |
| ROUTINE | ADEQUATE or DETAILED | Use a routine implementer for well-specified features, ordinary logic, integrations, tests and refactors. Reserve basic for mechanical changes, fixtures, docs and narrow edits with no unresolved decisions. |
| COMPLEX | THIN | Stop. Either raise the plan to DETAILED and reassess, or fill blocking gaps to ADEQUATE and route to a strong implementer. Never silently run a basic implementer. |
| COMPLEX | ADEQUATE | Use a strong implementer. |
| COMPLEX | DETAILED | Use a strong implementer when complexity comes from inherent risk or novel reasoning. A cheaper route is allowed only when complexity came solely from breadth/repetition, all decisions are resolved, and the user explicitly approves it. |

Auth/security, concurrency, migration/schema, public-contract, destructive,
production, or shared-data risk always requires a strong implementer regardless
of plan detail. A detailed plan reduces uncertainty; it does not erase risk.

If the user requests a basic or low-cost implementer profile (for example a
Haiku implementer), show every incompatible phase and the two available remedies:
add enough plan detail, or upgrade that phase's implementer. Do not silently
upgrade the model, silently downgrade the goal, or begin an incompatible phase.
Conversely, recommend a simpler implementer for a TINY phase with an ADEQUATE or
DETAILED plan.

**Reassess before repair.** Keep the original capability floor. A failed
review alone does not force escalation. If the repair reveals greater
complexity, record the new risk and move to the required higher tier
before another attempt (H9, H38). Use a fresh authorized worker after
settling the previous writer. Carry the diff, evidence, holds, acceptance
criteria and review counts forward. If no approved capable route exists,
stop for a decision. A tier change grants no extra attempts or permissions.

**Implementers on any provider.** A tier names a capability, not a vendor. The
profile maps each tier to a route on any provider `orchestrator_capabilities`
lists. Workers follow the orchestrator's provider (DESIGN.md H10): `default`
uses Codex `gpt-6.3-astra` / high for strong work, `gpt-6.2-sol` / high for
routine and `gpt-6-luna` / max for basic work under its Codex orchestrator, `claude-led` uses Claude Opus 5.6 High / Sonnet 5.6 High / Haiku 5.5. Another
provider (Cursor, OpenCode, a different vendor from the orchestrator's) is
used only when the human named it. Judge every route by the same tier
requirements. Record the phase's material author: the
provider of the model that actually ran (T3's `executedModel`), not the T3
provider instance. Cursor serving `claude-opus-5-6` is an `anthropic` author; when the executed model cannot be
confirmed, the author is `unconfirmed`. The author decides the verifier
([verifier selection](shared-protocol.md#choosing-a-reviewer-or-consultant)).

**A fallback states its reason.** First classify why the selected implementer
route did not run, was cancelled or failed, under
[refusals and failures](execution-modes.md#refusals-and-failures): a denial or
a human cancellation stops that action. Only an availability or execution
failure (for example a route `orchestrator_capabilities` does not list) may use
a fallback the profile permits. The 1.19 default moves unavailable routine Sol
to its strong Astra High row and unavailable Luna to Sol. Never downgrade
strong work. The phase
brief's capability record and the job record then add `Fallback: <used route>
for <selected route>: <reason>` with the evidence (the error text, the missing
catalog entry). A fallback must still meet the phase's tier; a weaker one needs
the remedies above (more plan detail or the human's choice). A fallback that
takes over a partly edited candidate adds its provider to the material
authors; every provider whose edits remain stays an author (two providers make
the author `mixed`). Re-select the verifier for the resulting authors. With no
permitted fallback, stop: there is no separate implementer.

## Startup output

Present one compact row per phase:

```text
| Phase | Complexity | Plan detail | Evidence | Recommended implementer | Required action |
```

Evidence names the decisive facts, not a generic score. Required action is one
of: `ready`, `add plan detail`, `use stronger implementer`, or an explicit choice
between the latter two. Record the approved result in durable state and use it
in the implementation prompt.

When adding detail, clarify the existing goal; do not invent unresolved product
decisions or reduce scope. Substantive detail expansion goes to the planner under
Planning And Replanning in `shared-protocol.md`. If the refinement changes or adds
objectives, acceptance criteria, dependencies, blockers, or deferrals, reconcile
the canonical plan and tracker again under `shared-protocol.md` before
implementation.

Reassess when scope, risk, acceptance criteria, or newly discovered repository
facts materially change. If an implementer repeatedly asks questions already
implicit in the plan, guesses between plausible behaviors, or returns a second
substantively similar repair, treat that as possible plan-detail or capability
mismatch. Update the assessment before another implementation attempt instead
of continuing an open-ended retry loop.
