# Shared prompt contracts

Use these shapes with the selected backend and model. English by default;
user-facing reports may use the user's language. For a `claude-subagent`, pass the
body as the Agent `prompt`. For an external wrapper, pass it as the wrapper's
prompt argument (or `--prompt-file`).

**Write once, point by path.** Everything an orchestrator writes stays in its
context until handoff, so don't restate the same text in each prompt:
- Keep these files in a `briefs/` folder beside the role's durable state,
  outside the worktree and apart from reports, verdicts and run directories.
  Subagents and the Codex sandbox must be able to read it.
- Write each phase brief (state machine step 1) once, as a file.
  Implementation, verification, repair and design-review prompts give its path
  for the objective, criteria, scope, constraints and invariants, and add only
  what differs: diff scope, base commit, the test evidence path, findings to
  recheck. If the brief changes mid-phase (replanning, reassessment, a newly
  accepted exception), save a new revision (`P3-brief-r2.md`) and name that
  revision in later prompts.
- Write the long fixed text (review rules, classification guidance) once per
  assignment to a rules file there, and point to it. Every prompt still carries
  inline its one-line prohibition (no edit, stage, commit, push, deploy,
  secrets, live actions, for read-only roles) and its output-block header:
  external wrappers see only the prompt.
- Tell reviewers to read only the files the prompt names. At diff inspection,
  confirm the phase brief is unchanged (no implementer edits to `briefs/`).
- A field marked `[...]` below may be "see <path> §<section>".
- Bind every job and verdict to the brief revision and the candidate it used.
  The candidate is the base commit plus an id of the reviewed diff:
  `git diff <base> -- <phase paths> | git hash-object --stdin` (new files
  included, for example with `git add -N`). In the current brief and the
  evidence folder, for example:

  ```text
  Brief:   briefs/P7-brief-r2.md (implementation, review and repair cite r2)
  Job:     review P7, pl-codex gpt-6.2-sol/high, run dir <path>, 14:05Z,
           r2, candidate 3fa91c0+d41b7e2, verdict to evidence/P7-review-1.md
  Verdict: PASS for r2 at 3fa91c0+d41b7e2 (evidence/P7-review-1.md)
  ```

  A repair keeps citing r2 while its scope and criteria hold. The repair prompt
  names the finding and the candidate it repairs; re-review names the repaired
  candidate. A verdict for another revision or candidate does not count. Before
  the commit, recompute the diff id and compare it with the verdict's. Update
  these records as each job moves on; don't add new ones.

Use these delegated prompts for substantive work. Factual bookkeeping, context
monitoring/handoff preparation, and the drift checkpoint remain direct
orchestrator work under `shared-protocol.md`. For a replacement primary
orchestrator, use the continuation prompt in `context-rollover.md`.

## Planning

```text
Plan Phase [N]: [title].

Planning task: [initial plan, detail expansion, or replan]
Objective: [objective]
Capability delivered/blocker removed: [approved capability or evidenced blocker]
Criterion/invariant served: [acceptance criterion or safety invariant]
In scope: [items]
Out of scope: [items]
Repository constraints: [constraints]
Likely files/modules: [paths]

Apply ponytail-plan: lock the goal (outcome, acceptance criteria, non-negotiable
constraints), then take the first route that still meets the whole goal (no change
→ reuse → native → installed dependency → focused change); simplify the route,
never the goal. A Claude `pl-planner` subagent invokes the
`ponytail-plan:ponytail-plan` skill; an external backend follows those principles.

Return only:
- minimal implementation approach (chosen route + why each new mechanism is needed now)
- consequential design decisions needing independent review, earliest useful
  integration checks, and outcome checkpoints where applicable
- implementer-critical detail gaps and the exact clarification needed
- risks or unclear requirements
- suggested verification covering every acceptance criterion
- stop conditions
```

Tie each proposed prerequisite to the criterion or invariant it prevents meeting,
with evidence; otherwise identify it as a scheduled nonblocking follow-up.

When the capability assessment requires more plan detail, ask the planner to
raise the phase to ADEQUATE or DETAILED without changing its goal. Require
explicit behavior, boundaries, acceptance checks, dependencies, invariants,
error states where relevant, likely seams, verification, and stop conditions.
The planner must identify unresolved product decisions rather than invent them.
The planning subagent is read-only and returns advice to its commissioning role;
it must not edit the canonical plan, mutate the tracker, or make user decisions.

## Implementation

```text
Implement Phase [N]: [title] as the delegated implementation worker.

Objective: [objective]
In scope: [items]
Out of scope: [items]
Acceptance checks: [checks]
Capability delivered/blocker removed: [approved capability or evidenced blocker]
Criterion/invariant served: [acceptance criterion or safety invariant]
Repository constraints: [constraints]
Capability assessment: [TINY/ROUTINE/COMPLEX + THIN/ADEQUATE/DETAILED]
Selected model/reasoning: [selection and rationale; `Upgrade: <reason>` when above the assessed tier]

Approved action envelope: [targets, actions, incidental effects, repair bounds,
and exclusions]
Applicable design/boundary gates and dependent work: [checks, evidence, or N/A]
Design amendments to apply first: [ids + design-review verdict path, or "no design review for this phase"]
Report file (claude-subagent only): [path outside the repository]; write your final report there as your last action, then return it.

Apply ponytail (lazy senior-dev mode) as you implement. A Claude `pl-implementer`
subagent invokes the `ponytail:ponytail` skill directly; for an external backend
that cannot load the skill, follow its principles: question whether the change
needs to exist (YAGNI), prefer the standard library and native platform features
over new dependencies, and choose one line over fifty. Then follow repository
instructions and minimal-diff: smallest working change using existing patterns, no
speculative abstractions or unrelated cleanup. Preserve required auth, validation,
security, accessibility, and verification. Do not commit, push, deploy, access
secrets or credentials, or perform destructive or live actions.

Edit the workspace, then return only:
- changed files and why
- verification run
- skipped or deferred work
- risks and blockers
```

When the capability assessment chose `add plan detail` so a basic implementer can
run the phase, include the planner's DETAILED spec in "In scope": seams or exact
file paths, behavior and error states, sequencing, and concrete checks. That is
the plan-detail compensation from `phase-capability.md`. For a basic (Haiku)
implementer, state edge-case behaviour as concrete rules ("find word runs in the
original text, then lowercase each one"), never as a hint at a technique: a vague
technique hint steers a basic model into the bug it was meant to avoid.

## Verification

```text
Verify Phase [N]: [title] as a read-only verifier. You did not implement it.

Objective and acceptance criteria: [items]
Repository path and base commit: [path/base]
Actual diff scope: [paths/modules]
Dirty paths owned by other roles (ignore): [paths and owner, or none]
Tests and results: [evidence]
Whole-plan criterion served and applicable integration boundary: [scope or N/A]
Accepted evidence: [scope, target, conditions, and relevant changes, if any]
Repository constraints: [constraints]
Architecture reference and invariants this phase touches: [path + ids, or none recorded]; accepted exceptions: [ids or none]
Contracts that block without a live caller: [saved-byte or replay guarantees, rulings, criteria, or none]
Design amendments to check: [ids + design-review verdict path, or "no design review for this phase"]
Re-review (repair rounds only): [prior blocker ids; repair diff range] — check each is fixed and review the repair diff and what it touches; tag any blocker outside that `new`. [or N/A]

Check correctness, regressions, scope compliance, security/auth/data risks, and
test sufficiency. Check the diff against each listed invariant: a breach is a
blocker unless it is listed as an accepted exception. End each blocker with
`Reach:` the live caller, entry point or real input that triggers it, or
`Reach: contract <criterion, ruling, invariant or guarantee>`. A broken listed
contract blocks even with no current caller. A defect reachable only through
inputs no caller produces, or only by tampering with a fixture or harness, is
nonblocking: mark it `unreachable: <why>`. You may run in a read-only sandbox: tests that write files
can fail there. The orchestrator's full test run above is the evidence for them;
review those tests and list what you could not run instead of returning BLOCKED
or INCONCLUSIVE for that alone. Ignore dirty paths only when the brief names them as
owned by another role; report any other change outside the diff scope. Reuse valid accepted evidence; verify affected boundaries.
Classify findings as blocker, nonblocking improvement, or factual/wording
correction under `delegated-jobs.md`. Substantive Markdown changes require
affected independent verification; missing required assurance cannot be treated
as a wording issue. Do not invent prerequisites without evidence of an unmet
criterion or safety invariant. Do not edit, stage, commit, push, deploy, access secrets, or
perform destructive or live actions. Return no prose before:

VERDICT: PASS | BLOCKED | INCONCLUSIVE
FINDINGS:
- none, or concrete issues with evidence; each blocker ends with Reach:
EVIDENCE:
- tests, diff paths, or inspection basis
```

## Adjudication

For one disputed blocking finding (`shared-protocol.md` → Choosing a reviewer
or consultant). Send it to Astra with `pl-codex ask` when `chain[0]` (Sol)
raised the finding (`verifier.standard_adjudicator`), otherwise to a fresh
`pl-verifier` on `fable`; never to the model that raised it.

```text
Adjudicate finding [id] for Phase [N] as a read-only verifier. You did not
implement the phase or raise the finding.

Finding (verbatim, with its reviewer and evidence): [text]
Orchestrator's counter-evidence: [text]
Repository path, base commit and diff scope: [path/base/paths]
Acceptance criteria, invariants, and contracts that block without a live caller: [from the phase brief]

Rule on this finding only. Do not edit or run destructive actions. REJECTED
needs evidence that the finding is wrong (including that it is unreachable
and breaks no stated contract), not only that it is unproven; if you cannot
tell, answer UPHELD. Return no prose before:
ADJUDICATION: FINDING <id>: UPHELD | REJECTED
EVIDENCE:
- file:line, test, or reasoning that settles the finding
```

## Design review

Use only for the conditional consequential-design gate; reuse valid prior review
instead of calling again. Send it through the approved verifier route (default
`verifier.high_impact`: `pl-codex ask --model gpt-6.2-astra --effort high`; Claude-domain designs go to Fable first) with the same terminal,
finding-classification, repair and fallback rules as verification.

```text
Independently review this design decision before dependent implementation.
You did not author the design. Remain read-only.

Approved plan outcome and acceptance criteria: [items]
Decision, design revision, and dependent work: [scope]
Triggering risk and question to resolve: [specific concern]
Relevant repository/contracts and evidence: [paths/references]
Architecture reference and invariants: [path + ids, or none recorded]
Prior review and relevant changes, if any: [scope/conditions]
Authority and exclusions: [bounds]

Assess the decision and dependent assumptions against the approved outcome,
compatibility/data/security obligations, the architecture invariants, and
proposed validation. A design that breaches an invariant is a blocker unless it
proposes the matching reference change or the plan records an accepted
exception. End each blocker with `Reach:` the contract, acceptance criterion or
invariant it breaks, or the caller or input that would trigger it once built;
a concern with neither is nonblocking advice. Do not perform
a whole-plan audit or invent unrelated prerequisites. Identify blockers with
evidence and the smallest justified correction; mark a blocker
`changes approach` when its correction changes the approach or a contract
another lane or collaborator depends on. Distinguish nonblocking advice.
Do not edit, stage, commit, push, deploy, access secrets, or perform live actions.
Return no prose before:
VERDICT: PASS | BLOCKED | INCONCLUSIVE
FINDINGS:
- none, or specific findings; each blocker ends with Reach:
EVIDENCE:
- reviewed decision/revision, inspection basis, and limitations
```

## Conformance check

Commissioned by the planner (or, without one, the coordinator) under
[architecture reference and conformance](../../roadmap-planner/references/retained-planning.md#architecture-reference-and-conformance).
Use a fresh `pl-verifier` on the profile's `verifier.chunk_review` route
(`fable`; `opus` under `cost-tiered` or for a small change). The check is also
the chunk review: step 5 reviews the range's combined diff.

```text
Conformance check: does the code still follow the architecture reference?
You are read-only and did not write the code or the reference.

Architecture reference: [tracked path, revision, or none recorded: then report "no reference" for steps 1-4 and do step 5 only]
Invariants: [ids and text, or "in the reference"]
Range: [last checked commit]..[HEAD]; plan and adopted revision: [paths/commit]
Queued plan steps: [next slices, with one line each]
Known accepted exceptions: [ids and decision, or none]

1. Where the change went: group changed lines in the range by the reference's
   modules (git diff --stat / numstat), and list changed files the map does not
   cover. Say whether code grew outside the planned path while the planned path
   stood still.
2. For each invariant: holds, at risk, or breached, with file:line evidence.
3. Does the reference still match the code and the plan? Name contradicting
   documents.
4. Would any queued step deepen a breach?
5. Chunk review: review the range's combined diff for defects that only show
   across phases: slices that each pass but don't fit together, a shared
   contract changed on one side, duplicated or diverging logic, error paths
   that cross modules, joined behaviour no test covers. Classify each finding
   blocker or nonblocking; end each blocker with `Reach:` the live caller or
   input that triggers it, or the contract, invariant or criterion it breaks;
   a defect with neither is nonblocking. Don't repeat single-phase findings already recorded.
Use git and file reads only: do not run tests, builds or the app, and do not
edit, stage, commit, push, or run live actions. Return the conformance
block from your agent instructions and nothing before it.
```

## UI/UX review

```text
Review Phase [N]: [title] as the dedicated non-editing UI/UX reviewer. You did not
implement this phase.

Objective and acceptance criteria: [items]
Repository/worktree: [path]
UI target and phase diff: [route, paths, or flow]
Expected user sequence and relevant states: [items]
Accepted UI coverage and relevant changes: [evidence scope and conditions]
Selected model/reasoning: [selection and rationale]

Start or reuse an app proven to serve the current worktree and phase diff. Reuse
valid accepted coverage and review the affected routes and states, preserving any
still-required untested coverage. Follow the UI/UX Browser Review procedure in
`references/ui-ux-review.md` (open the target route, prove it serves the current
phase diff, exercise the real user sequence across desktop and a narrow
mobile viewport, apply the review lens, and check for duplicate information). For
an external backend, the orchestrator pastes that procedure (or its
absolute `references/ui-ux-review.md`
path) into this brief. Do not edit, stage, commit, push, deploy, access secrets,
or perform destructive or live actions.

Return only:
- review target, worktree/diff proof, routes, states, and viewports covered
- outcome: ready, ready with follow-ups, or needs revision
- findings with severity, observed evidence, user impact, and smallest change
- limitations or untested scope
```

## Role first-line tags (external backends)

Prepend one line so the external agent adopts the role cleanly:

- Planning: `Act as a dedicated read-only planning agent; your commissioning role owns the judgment and the planning writer owns the canonical plan. Do not edit the workspace.`
- Implementation: `Act as the delegated implementation worker; you are not the orchestrator.`
- UI/UX review: `Act as the dedicated non-editing UI/UX reviewer.`
- Verification: `Act as a fresh read-only verifier; you did not implement this phase. Omit any desired verdict.`
