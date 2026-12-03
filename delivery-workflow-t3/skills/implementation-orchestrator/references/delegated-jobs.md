# Delegated jobs and verification

Authoritative lifecycle, supervision, and verifier contract for both modes.

## Terminal lifecycle

Treat every delegated call as:

```text
launched -> in flight -> terminal success | terminal failure
```

- **claude-subagent:** an Agent call runs in the background and is in flight
  until its task notification arrives. The notification is the only terminal
  evidence, except an implementer's report file under the compaction exception
  below; never write, predict, or summarize a result yourself. While it is in
  flight, do not start the dependent role, report an empty result, ask for
  approval, commit, or advance. If the user asks meanwhile, say it is still
  running. Stop a runaway agent only with `TaskStop`, then inspect the workspace.
- **external wrappers:** launch with Bash `run_in_background: true`; the job is in
  flight until the harness reports the process exit. Only that exit settles it.
  `PL_EVENT ... state=succeeded|failed|timed_out|stalled` on stderr is explicit
  terminal evidence; `started` and `heartbeat` are not. `pl-codex` exits `124`
  at its deadline and `125` when the stall watchdog stops a silent run; both are
  terminal transport failures. For `pl-codex`, arm the `pl-status --watch`
  Monitor and use one-shot `pl-status` checks as described in `backends.md`; a
  `health=dead` report is also terminal.

While the original job is active, do not duplicate it, begin the dependent
role, report it finished, or abandon it. Ending your turn to wait for its
completion notification is correct: supervision continues, and the harness
resumes you when the job ends. Never poll yourself (`sleep` loops, `ScheduleWakeup`, repeated output reads). The one
sanctioned watcher is the `pl-status --watch` Monitor, which speaks only when a
`pl-codex` run's health changes. One exception: a completion notice can be lost
across a compaction. Each implementer prompt names a report file outside the
repository (the brief's evidence folder or the OS temporary directory), which
the implementer writes last; the job record keeps its path. After a compaction
with a subagent job still in flight:
- An implementer: check the report file once. If it is there, treat the job as
  returned and inspect the workspace. If not, arm one Bash `run_in_background`
  loop that ends when the file appears or after two hours
  (`n=0; until test -s <report> || [ $n -ge 240 ]; do sleep 30; n=$((n+1)); done`).
- A read-only subagent (verifier, planner) writes no file: arm one background
  `sleep 2700` instead.
- When the notice arrives first, stop the loop (`TaskStop`). When the loop ends
  for a job already handled, end the turn with one `NO ACTION:` line. When it
  ends with the file present, continue as if notified. When it ends with no
  file and no notice, write one `BLOCKED: <job> silent since compaction` line
  for the human; do not relaunch the job yourself. Record role, backend/model, handle, and expected artifact
when durable recovery may be needed.

## Supervision budget

Supervise at checkpoints: implementation returned, diff inspected, tests
finished, verifier returned, phase gate reached. Do not narrate or relay routine
agent activity. Codex verification at high effort can take several minutes; keep user updates short and about phase state. A wait window is not a
timeout or permission to abandon a job.

After an ambiguous implementation failure, **inspect the workspace before retry or
fallback** — files may already have changed.

## Verifier contract

Every verifier prompt requests this terminal response, no prose before it:

```text
VERDICT: PASS | BLOCKED | INCONCLUSIVE
FINDINGS:
- none, or concrete issues with evidence; each blocker ends with Reach:
EVIDENCE:
- tests, diff paths, or inspection basis
```

Classify terminal results:

- Matching contract: structured and usable.
- Non-empty review without the contract: unstructured evidence, not backend
  failure. Extract findings and make a disclosed orchestrator verdict at reduced
  formatting confidence.
- Non-zero exit or whitespace-only output: transport/provider failure. Before
  fallback, record backend/model, wrapper, exit code, stdout byte count, and
  concise stderr.
- `INCONCLUSIVE`: usable but cannot green the phase. Resolve the stated gap or
  continue down the chain.
- `BLOCKED`: acceptance, correctness, or safety remains blocked. Repair under
  Finding And Repair Scope below, then re-run the **same** verifier tier over the
  affected boundary: the repair diff, what it touches and the blockers it fixes
  (the re-review line in the [verification prompt](agent-prompts.md#verification)).
  A planner ruling may narrow the re-check to named items, never change its
  tier (the chain's fallback on a transport failure is not a tier change). One
  exception, set only by the human: a Standing delivery practice line
  `Confirms: sol (human, <date>)` moves a re-check that only confirms named
  fixes from an Astra round to Sol, when the repair changes no approach or
  contract. A new blocker Sol raises there is repaired and re-checked on Astra, and an
  approach-changing repair stays on Astra. Never shop for another verifier to overrule a BLOCKED. The
  only exception to that is the bounded adjudication in `shared-protocol.md` → Choosing
  a reviewer or consultant, which ends in the tier that raised the finding or the human.

## Finding and repair scope

Classify each finding by its consequence, with evidence:

- **Blocker:** an unmet acceptance criterion or correctness/security defect
  with a stated reach (below). Delegate repair, run affected checks and UI
  review where applicable, then repeat affected independent verification with
  the same tier (unless `Confirms: sol` applies, above).
- **Nonblocking improvement:** acceptance and safety remain satisfied. Schedule
  the follow-up without making it a new prerequisite or narrowing the full goal.
- **Factual/wording correction:** factual status, receipt-link, commit-id, or
  handoff transcription only. The orchestrator may correct and inspect it
  without another implementation or independent-review cycle.

**Reach.** Each blocker states how it is reached (`Reach:` in the finding): the
live caller, entry point or real input that triggers it, or the acceptance
criterion, ruling, invariant, contract or saved-byte guarantee it breaks. A
broken contract or saved-byte guarantee blocks even with no current caller. A
defect reachable only through inputs no caller produces, or only by tampering
with a fixture or harness, is a nonblocking improvement marked `unreachable`.
Before ordering a repair, open the cited caller or contract. When a blocker
lacks `Reach:` but you find a live caller or broken contract yourself, record
it and repair: confirming a blocker is not overruling it. When you find no
reach, or the code contradicts the cited one, record the evidence and use the
bounded adjudication (or the human where adjudication is skipped); do not
reclassify it yourself, and do not spend a repair round on it before the
ruling.

**Root-cause consult.** A full review is the first review of a phase or of a
revision (a new phase-brief revision, `agent-prompts.md`), not a re-check
narrowed to a repair diff. When a phase's second or
later full review in a row is `BLOCKED` and its blockers include a kind no
earlier full review raised (a new class of defect, not an earlier blocker left
unfixed or re-raised elsewhere), stop repairing. Count only blockers that
passed the reach check (confirmed, or upheld on adjudication). A new blocker
from a `Confirms: sol` re-check first gets its Astra re-check, as above.
Before the next repair or revision, the orchestrator commissions one read-only
Fable consult (`pl-planner` on `fable`/high, `consultants.deep`; Opus if the
Agent tool refuses `fable`). It asks why each review finds new kinds of
defect, whether the design or approach is wrong, and the smallest route that
converges. Record `Root-cause consult: due; kinds r<n>=…, r<n+1>=…` in the
phase brief, then the answer with its route, model and effort. The review
tally's `new=` neither triggers nor excludes it. A route within the
assignment or approved plan is the orchestrator's to adopt. A change to the plan, scope or
approach goes with the consult's answer to the planner (through the owner,
as `WAITING_OWNER`, when managed) or to the human. One consult per phase: if
the next full review after the adopted route is again `BLOCKED` with new kinds,
the question goes to the human with the consult's answer and the review
evidence. Design reviews keep their own rule
(`shared-protocol.md` → Consequential design review).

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

Use one verifier per phase; there is no dual review. Each tier comes from the
profile's `verifier.chain`; `verifier.high_impact` replaces its first tier for
high-impact work (the list below), every repair of it, and consequential design
reviews. Default chain (Claude-domain work starts with Fable instead; see
`shared-protocol.md` → Choosing a reviewer or consultant):

1. **Codex `gpt-6.2-sol` at `high`** (`gpt-6.2-astra` at `high` for high-impact work) —
   `pl-codex ask --model gpt-6.2-sol --effort high --run-dir <dir> --cd <worktree> --prompt-file <brief>`,
   run in the background and watched with `pl-status` (see `backends.md`). A
   `timed_out`, `stalled`, `failed`, or `dead` result is terminal unavailability
   for this tier: record the run directory and `rc`, then fall back. It is cross-provider relative to the Claude orchestrator
   and Claude implementers.
2. **Fresh Claude subagent** — Agent `subagent_type:
   "delivery-workflow:pl-verifier"`, `effort: "high"`, with `model: "fable"` for
   strong-tier or high-impact phases and `model: "opus"` otherwise — only when
   tier 1 is terminally unavailable or `INCONCLUSIVE`. Its result is
   `same-provider-verification`.

A disputed tier-1 finding goes to the adjudicator (Astra for a Sol finding,
Fable for an Astra or Opus finding), not a rerun; a finding on high-impact
work, or one Fable raised, goes to the human instead; see
`shared-protocol.md` → Choosing a reviewer or consultant.

An explicitly approved profile may select a different order or starting tier.
Check that `codex` is on PATH (`bin/pl-doctor`) at startup; if it is missing,
say so in the startup gate rather than discovering it mid-phase. When the chain
is exhausted, stop — do not substitute another model or verifier silently.

Use a fallback only after documented terminal failure, unavailability, or
`INCONCLUSIVE`. For substantive work, orchestrator self-review may add evidence
but is never independent and cannot by itself satisfy the GREEN verifier gate.
If no fresh independent verifier route remains, stop or obtain an explicit
verification waiver under the active mode. Factual bookkeeping alone follows
Finding And Repair Scope rather than launching this chain.

**Independence rule:** the verifier must be a different agent and context from
the implementer and never the orchestrator — a fresh Agent call (never a fork)
or an external backend. Prefer a different provider from the implementer: if a
phase was implemented by Codex (custom profile), verify it with the Opus tier
first.

A `same-provider-verification` `PASS` (a Claude verifier for Claude-implemented
work) may green ordinary work when the report says so. It cannot by itself green
auth/security, credentials, destructive operations, live migrations,
irreversible or production-data changes, or similarly high-impact work. This is
the one list of high-impact classes; the `high_impact` route and the Fable fallback in
`shared-protocol.md` use it. If only a
same-provider verifier can provide a `PASS` for such work, stop for operator
guidance; do not bypass the critical-work gate or run another verifier merely to
overrule a finding.
