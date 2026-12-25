# Delegated jobs and verification

Authoritative lifecycle, supervision, and verifier contract for both modes.

## Terminal lifecycle

Treat every delegated call as:

```text
launched -> in flight -> terminal success | terminal failure
```

- **Native subagent:** in flight until its completion arrives (Claude: in your
  thread; Codex: `spawn_agent` with `fork_turns: "none"`, waited for in the same
  turn with Codex's own wait tool, since it sends no T3 notice). That
  completion is the only terminal evidence; never write, predict, or summarize
  a result yourself.
- **Delegated child** (`delegate_task`): in flight until T3's completion notice
  wakes you. Then read the result once with `task_status` (its `summary`; a
  `workState` other than `result_available` means the child still has live
  work) or `t3_thread_read` on the child thread. Reading marks it delivered,
  so write the verdict or report to the evidence folder at once. A child that
  ends its turn on a question to the human is not terminal: the human answers
  it in the child's thread ([events](sessions.md#events-instead-of-polling)).
  A failed run sends no notice: check for it before ending a turn that waits
  on a child ([a failed child](sessions.md#a-failed-child)).

While a job is in flight, do not start the dependent role, report an empty
result, ask for approval, commit, advance, duplicate it, or abandon it. If the
user asks meanwhile, say it is still running. Ending your turn to wait for the
completion of a `delegate_task` child is correct: supervision continues, and
T3 wakes you when the job ends. Never poll: no `sleep` loops, no `task_status` on a running task, no
`t3_thread_wait` loops, no "are you done?" messages.

Stop a runaway job only with `task_cancel` (a delegated child; give a
`reason`) or the native tool's own stop, then inspect the workspace. A
cancelled job is terminal failure.

**Report.** Every implementer returns its report in its final message, on
every provider and route. The orchestrator saves it at once to the brief's
evidence folder (outside the repository, often outside the worker's writable
roots); the job record keeps that path. When the completion and the saved
report disagree, or the completion text is lost from your context after a
compaction, the saved report and the workspace are the evidence: read the
report once, then inspect the workspace.
Record role, route, provider, model, handle (`taskId`, child thread id, or
agent id) and expected artifact when the job starts.

## Supervision budget

Supervise at checkpoints: implementation returned, diff inspected, tests
finished, verifier returned, phase gate reached. Do not narrate or relay routine
agent activity. A high-effort review can take several minutes; keep user
updates short and about phase state. A wait is not a timeout or permission to
abandon a job.

After an ambiguous implementation failure, **inspect the workspace before retry or
fallback** — files may already have changed.

**Repairs** first follow [tier reassessment](phase-capability.md#choose-plan-detail-or-implementer-strength). Reuse the same implementer only when still qualified and its context helps: send the repair
brief to its thread with `t3_thread_send` (`mode: "auto"`), or to the same
native subagent through its own continuation tool. The send resumes it with its
context and may return a new `taskId`; the thread id stays the identity. Start
a fresh implementer when independence or a different tier matters.

## Verifier contract

**Evidence the reviewer can see.** Before the first review, check that the
reviewer can read everything each material question needs. A child in your
checkout can read paths. A reviewer without repository access gets the smallest
approved excerpts instead: the exact changed lines, the contract or caller they
must satisfy, and the decisive test output with its limits. Paths alone are not
evidence for such a reviewer. If evidence is missing, get it within current
authority or name the gap in the prompt before dispatch. Keep every excerpt
within the provider consent.

**Packet size.** Keep the review packet to the decision: acceptance criteria,
the exact changed scope, the diff and its direct dependencies, check summaries,
and evidence paths. Do not paste whole files, histories or logs that the
reviewer can read itself, and do not hash unrelated trees. A re-check sends the
repair delta, the coverage it invalidates and the still-valid earlier evidence,
not the whole packet again. Never cut a mandated check or the context a real
review needs to fit a size.

Every gating verifier prompt requests this terminal response, no prose before it:

```text
VERDICT: PASS | BLOCKED | INCONCLUSIVE
FINDINGS:
- none, or concrete issues with evidence; each blocker ends with Reach:
EVIDENCE:
- tests, diff paths, or inspection basis
```

Classify terminal results by job first. A
[second opinion](agent-prompts.md#second-opinion) (DESIGN.md H18, a title
ending `-second`) is not a gating review: read its `SECOND OPINION` block as
that section says; never make it a verdict or count it under H13. The rules
below are for gating reviews:

- Matching contract: structured and usable.
- Non-empty review without the contract: unstructured evidence, not route
  failure. Extract findings and make a disclosed orchestrator verdict at reduced
  formatting confidence.
- An error, a cancellation, or an empty or whitespace-only result: record
  provider, model, `taskId` or agent id, child thread id, the error text or
  cancellation reason and the result's byte count, then classify its cause
  under [refusals and failures](execution-modes.md#refusals-and-failures)
  before any fallback: a denial or a human cancellation stops.
- `INCONCLUSIVE`: usable but cannot green the phase. Classify its stated cause
  the same way: close an evidence gap and re-run; only an availability or
  execution limit continues down the chain.
- `BLOCKED`: acceptance, correctness, or safety remains blocked. Repair under
  Finding And Repair Scope below, then re-check over the affected boundary on
  the **same** approved route and strength: the repair diff, what it touches
  and the blockers it fixes (the re-review line in the
  [verification prompt](agent-prompts.md#verification)). A repaired candidate
  is a changed candidate, so the re-check is always a fresh `delegate_task`
  child on that route (never a native subagent), given the prior findings and
  the repair delta. Only clarification of an unchanged candidate goes to the
  existing reviewer, over its own transport: a T3 reviewer thread with
  `t3_thread_send`; a native Codex reviewer with `followup_task`, then Codex's
  own wait tool in the same turn; a native Claude reviewer with its
  continuation tool. A planner ruling may narrow the
  re-check to named items, never change its strength (the chain's fallback on a
  transport failure is not a strength change). One exception, set only by the
  human: a Standing delivery practice line `Confirms: sol (human, <date>)` lets a
  re-check that only confirms named fixes use the approved confirmation route (Claude-written work: Sol `confirm`; Codex-written work: Opus, never Sol)
  instead of the high-impact one, when the repair changes no approach or
  contract. It never alone clears a high-impact phase: its `BLOCKED` is counted
  like any red under the root-cause consult below, which decides whether a
  consult or the human comes first; the blocker is then repaired and
  re-checked at high-impact strength, an approach-changing
  repair stays there, and the phase's clearing verdict comes from the
  high-impact reviewer. Never shop for another verifier to overrule a BLOCKED.
  The only exception is the clarification and bounded adjudication in
  `shared-protocol.md` → Choosing a reviewer or consultant, which ends with the
  reviewer that raised the finding or the human.

## Finding and repair scope

Classify each finding by its consequence, with evidence:

- **Blocker:** an unmet acceptance criterion or correctness/security defect
  with a stated reach (below). Delegate repair, run affected checks and UI
  review where applicable, then repeat affected independent verification at
  the same strength (unless `Confirms: sol` applies, above).
- **Nonblocking improvement:** acceptance and safety remain satisfied. Schedule
  the follow-up without making it a new prerequisite or narrowing the full goal.
- **Factual/wording correction:** factual status, receipt-link, commit-id, or
  handoff transcription only. The orchestrator may correct and inspect it
  without another implementation or independent-review cycle.

**Repository principles.** A finding that cites a repository rule (AGENTS.md,
CLAUDE.md, an accepted ADR, a documented contract, an architecture invariant)
names which kind the rule is: a **requirement** in force, an **approved
exception**, a **preference**, or a **future target**. Only a breached
requirement, or an exception used beyond its approved scope, can block. A
preference or future target is a nonblocking improvement.

**Simplicity findings** (DESIGN.md H17). The verifier reports over-engineering
as nonblocking findings starting `simplicity:`. Nonblocking findings never make
a round red by themselves: a review with only nonblocking findings and enough
evidence is a `PASS`, starts no repair round and does not count for the
root-cause consult. Keep the verdict the reviewer returned: an `INCONCLUSIVE`
for missing evidence stays one and counts under H13. Record each `simplicity:`
finding in the brief's architecture line (phase, commit, file:line, the cut); whoever
commissions the next conformance check collects it from there. Don't fold a cut into the phase after its `PASS`; a cut you
make before then is part of the diff and gets the normal review. A
`simplicity:` finding that names the criterion, ruling, invariant or
requirement it breaks is an ordinary blocker; a live caller alone shows the
code is used, not that a rule is broken.

**Reach.** Each blocker states how it is reached (`Reach:` in the finding): the
live caller, entry point or real input that triggers it, or the acceptance
criterion, ruling, invariant, contract or saved-byte guarantee it breaks. A
broken contract or saved-byte guarantee blocks even with no current caller. A
defect reachable only through inputs no caller produces, or only by tampering
with a fixture or harness, is a nonblocking improvement marked `unreachable`.
Before ordering a repair, open the cited caller or contract. When a blocker
lacks `Reach:` but you find a live caller or broken contract yourself, record
it and repair: confirming a blocker is not overruling it. A blocker raised for
over-engineering (H17) also needs the criterion, ruling, invariant or
requirement it breaks; finding its caller does not supply that, so without one
use the clarification below. When you find no
reach, or the code contradicts the cited one, record the evidence and use the
clarification and bounded adjudication; do not reclassify it yourself, and do not spend a repair round on it
before the ruling.

**Root-cause consult** (DESIGN.md H13). Keep a count of the phase's red
reviews in a row. A red is a settled review round that ends `BLOCKED` or
`INCONCLUSIVE` on substance: a full review, a repair re-check (`Confirms: sol`
included) or a design review of the phase. A round counts once, however many
retries or fallback reviewers it took. A failed, cancelled or refused job, or
an `INCONCLUSIVE` caused by an availability or execution limit, is not a
review result and leaves the count as it was. Only a `PASS` that clears the
phase resets it; a re-check that passes some named fixes while a blocker stays
open does not. After each review, write `Reds in a row: <n>` with the verdict
path in the phase brief. At the second red link both settled verdicts
to the phase and their respective candidate revisions. A severity dispute,
scope ruling or proposed fix cannot remove a red. Ask the reviewer for
clarification first. Keep the stop during the dispute. If the reviewer
explicitly withdraws a finding, retain the original and the corrected
disposition together. Recompute that round once from the corrected
verdict. Any remaining substantive blocker still counts. Only a phase-clearing
pass resets the streak. Follow the existing adjudication process if unresolved.

At the second red in a row, stop: no repair, revision or dependent work on the
phase until the consult's answer is recorded. Commission one read-only deep
consult (`consultants.deep` on a `pl-planner` route: Codex Astra 6.3 / xhigh when
the planner and owner run on Claude, Sol if Astra is unavailable; Claude
Fable 5.2 / high when they run on Codex, Opus if Fable is unavailable;
DESIGN.md H11). Give it the candidate, both reviews' findings and what each
repair changed. Ask for the likely cause, whether the design or approach is
wrong, the smallest change that converges and the evidence that would show it.
With `consultants.second` in the profile, send the same consult to it in
parallel ([second consultant](agent-prompts.md#consultation)); the consult is
answered under that rule.
Record `Root-cause consult: due; reds <n>: <verdict paths>` in the phase brief,
then the answer with its route, model and effort. Before dispatching any
repair on a stopped phase, verify the recorded answer against both verdicts.
A request or a later successful review cannot substitute for that receipt.
Continue independent authorized work while the affected phase is stopped. A route within the
assignment or approved plan is the orchestrator's to adopt. A change to the
plan, scope or approach goes with the consult's answer to the planner (through
the owner, as `WAITING_OWNER`, when managed) or to the human. One consult per
phase: after it, two more reds in a row send the question to the human with
the consult's answer and the review evidence. The consult is advice: it resets
no repair limit or gate, and the phase still needs its required verification.

Permissions, acceptance, dependencies, evidence meaning, product behavior, and
operational instructions are substantive even in Markdown. Missing assurance
needed for acceptance is not a wording issue. Do not dismiss a substantive
`BLOCKED` finding or upgrade an evidence claim through reclassification. Pure
factual corrections alone do not require `BLOCKED`; if wording was the only
reported obstacle, record its classification, correction, and inspection basis.
An existing substantive-phase verifier result remains required and is reusable
only while its recorded scope and conditions remain valid.

Follow Delivery And Evidence Discipline in `shared-protocol.md` to select
affected verification. Do not repeat whole audits for unrelated documentation
changes or handoffs. Repairs inside an approved envelope proceed within its
bounds; new authority, material risk/scope changes, or unexpected partial writes
require preservation and the appropriate stop/decision.

## Verification chain

Before landing a follow-up, including a timeout-only change, link the
independent passing review covering the actual diff or the source and scope
of a standing exception that covers it. An earlier pass cannot cover later
edits by itself. If coverage is missing, hold that landing and obtain a
narrow independent recheck of the delta and its effects. Planner inspection
alone creates no exception.

One candidate has one gating reviewer at a time; there is no dual review. Separate
candidates (different phases or lanes, each with its own diff) may be reviewed
in parallel. With `verifier.second` in the profile, a
[second opinion](agent-prompts.md#second-opinion) on simplicity and drift
runs beside each review round (DESIGN.md H18; a round may skip it under H25); it clears and holds nothing, and
a breach only it reports acts once the gating reviewer confirms it. A round
the gating reviewer passes and that confirmation turns `BLOCKED` is one red.

1. **Record the material author** of the candidate in the phase brief: the
   provider that wrote the code — `anthropic`, `openai`, `other`, `human`,
   `mixed`, or `unconfirmed` when you cannot tell (for example, a worker's
   provider was not recorded, or a human edited the diff and did not say how
   much). The author is the provider of the **model that actually ran** (T3's
   `executedModel`), not the T3 provider instance: Cursor serving
   `claude-opus-5-6` is an Anthropic author. When a fallback worker takes over,
   every provider whose edits remain in the candidate stays an author.
2. **Pick the first reviewer** from a provider other than the material
   author, at the phase's strength. High-impact strength covers high-impact work (the
   list below), every repair of it, and consequential design reviews:

   | Author | Ordinary phase | High-impact phase, its repairs, design reviews |
   | --- | --- | --- |
   | Anthropic (Claude) | Codex `gpt-6.3-astra` / high | Codex `gpt-6.3-astra` / xhigh |
   | OpenAI (Codex) | Claude Opus 5.6 / high | Claude Fable 5.2 / high |
   | Other or human | Codex `gpt-6.3-astra` / high | Codex `gpt-6.3-astra` / xhigh |
   | Mixed | the row of the author with the larger share (below); `cross-provider` | same |
   | Unconfirmed | confirm the author; otherwise the `other` row, labelled `degraded-independent-verification` | same; a degraded PASS never clears high-impact work |

   The profile rows are `verifier.by_author.<author>.ordinary` and
   `.high_impact` (`other` covers human authors). **Mixed** authorship (edits
   from two or more providers remain) has no row of its own: use the
   `verifier.by_author.<a>` row of the author with the larger share of the
   changed lines (from the job records; on a tie, `anthropic`), so the other
   provider reviews. Two providers then built and reviewed the work, which is
   `cross-provider` ([DESIGN.md H6](../../../../DESIGN.md)); no third provider
   is needed. **Unconfirmed** authorship: confirm `executedModel` first; if it
   stays unknown, use the `other` row and label the result
   `degraded-independent-verification`. A missing required route (for example
   no `high_impact` row for the author) is a stop, never a silent fallback to
   the ordinary reviewer. Provider-domain work gets that provider's
   strongest reviewer as a first review (see `shared-protocol.md` → Choosing a
   reviewer or consultant). The profile's `verifier` keys may change these rows
   only with the human's approval.
3. **Run it** on its route (`backends.md`), read-only. A cross-provider
   reviewer is always a delegated child when the role thread runs on the
   author's provider.
4. **Fallback** only after the failure's cause is classified under
   [refusals and failures](execution-modes.md#refusals-and-failures) as an
   availability or execution failure; a denial or a human cancellation stops
   that action. The fallback is the next reviewer on the same provider at the
   same strength. For ordinary Codex review the approved 1.19 profiles
   offer Sol 6.2 High Standard when Astra 6.3 High fails, reversed in
   cost-tiered. Require that fallback in the approved ordinary row.
   Sol never substitutes for XHigh. For OpenAI-authored work use Fable
   for Opus where approved. For mixed work, a reviewer from
   either author's provider stays `cross-provider`. When no reviewer on
   another provider remains for single-author work, a fresh reviewer from the
   author's provider (a model and context that did not write the candidate)
   may still review; its result is labelled
   `degraded-independent-verification`.

A disputed finding goes first to the same verifier for clarification, then to
one bounded adjudication (also for high-impact work and for Fable-raised
findings), then to the human; see `shared-protocol.md` → Choosing a reviewer
or consultant.

At startup, confirm with `orchestrator_capabilities` that each reviewer the
plan will need is listed; if one is missing, say so in the startup gate rather
than discovering it mid-phase. When the chain is exhausted, stop — do not
substitute another model or verifier silently.

For substantive work, orchestrator self-review may add evidence but is never
independent and cannot by itself satisfy the GREEN verifier gate. If no fresh
independent verifier route remains, stop or obtain an explicit verification
waiver under the active mode. Factual bookkeeping alone follows Finding And
Repair Scope rather than launching this chain.

**Independence rule:** the verifier must be a different agent and context from
the implementer and never the orchestrator — a fresh subagent or delegated
child, never a fork. Record the review's label in the phase report:
`cross-provider` (reviewer on a provider other than the author, or `mixed`
work, where two providers took part: DESIGN.md H6),
`degraded-independent-verification` (one provider both wrote and reviewed
the work, or the author is unconfirmed).

A `degraded-independent-verification` `PASS` may green ordinary work when the
report says so. It cannot by itself green auth/security, credentials,
destructive operations, live migrations, irreversible or production-data
changes, or similarly high-impact work. This is the one list of high-impact
classes; the high-impact rows above and in `shared-protocol.md` use it. If only
a degraded reviewer can provide a `PASS` for such work, stop for operator
guidance; do not bypass the critical-work gate or run another verifier merely
to overrule a finding.
