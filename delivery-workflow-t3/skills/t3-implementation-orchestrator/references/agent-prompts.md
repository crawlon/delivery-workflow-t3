# Shared prompt contracts

Use these shapes with the route the profile selects. English by default;
user-facing reports may use the user's language. The templates are
provider-neutral: the same text goes to a Claude, Codex, Cursor or other
thread. Pass the body as the `task` of `delegate_task` for a new worker or
reviewer thread ([backends](backends.md)), or as a `t3_thread_send` message for a
follow-up to an existing one. Start every new worker's or reviewer's prompt,
on every route, with the [two-line header](#role-first-line-tags). The receiving agent sees only this
text: it has no plugin agent definition, so every prompt carries its role,
prohibition and output block inline.

After the two-line header include the five [authorization lines](shared-protocol.md#bounded-authorization)
for every dispatch. Repeat controlling constraints inline even when the
phase brief is linked. Resolve conflicts before sending.

**Write once, point by path.** Everything an orchestrator writes stays in its
context until handoff, so don't restate the same text in each prompt:
- Keep these files in a `briefs/` folder beside the role's durable state,
  outside the worktree and apart from reports, verdicts and job records.
  Every worker and reviewer thread must be able to read it; one that cannot
  read the repository gets [evidence excerpts](#evidence-excerpts) instead.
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
  the receiving thread sees only the prompt.
- Tell reviewers to read only the files the prompt names. At diff inspection,
  confirm the phase brief is unchanged (no implementer edits to `briefs/`).
- A field marked `[...]` below may be "see <path> §<section>".
- Bind every job and verdict to the brief revision and the candidate it used.
  The candidate is the base commit plus an id of the reviewed diff:
  `git diff <base> -- <phase paths> | git hash-object --stdin` (new files
  included, for example with `git add -N`; the diff also carries file-mode
  changes). In the current brief and the evidence folder, for example:

  ```text
  Brief:   briefs/P7-brief-r2.md (implementation, review and repair cite r2)
  Job:     review P7, Codex gpt-6.3-astra/high (author: anthropic), thread
           Review-P7-1 <threadId>, task <taskId>, 14:05Z, r2,
           candidate 3fa91c0+d41b7e2, verdict to evidence/P7-review-1.md
  Verdict: PASS for r2 at 3fa91c0+d41b7e2 (evidence/P7-review-1.md)
  ```

  A repair keeps citing r2 while its scope and criteria hold. The repair prompt
  names the finding and the candidate it repairs; re-review names the repaired
  candidate. A verdict for another revision or candidate does not count. Before
  the commit, recompute the diff id from the staged change and compare it with
  the verdict's ([staged-candidate check](execution-modes.md#commit-and-continuation)).
  Update these records as each job moves on; don't add new ones.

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
never the goal. If the `ponytail-plan` skill is installed where you run, read
and apply it; otherwise follow these principles as written.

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
The planning worker is read-only and returns advice to its commissioning role;
it must not edit the canonical plan, mutate the tracker, or make user decisions.

## Consultation

For a bounded technical question (a root-cause consult, an outside view, a
design alternative) on the consultant route in
[choosing a reviewer or consultant](shared-protocol.md#choosing-a-reviewer-or-consultant).
Record the question, trigger, route and thread id in the brief.

```text
Act as a read-only technical consultant to [role name]. Do not edit, stage,
commit, push, deploy, access secrets, message other roles, start workers, or
decide for the human.

Question: [one question]
Fixed outcome and acceptance criteria: [items or brief path]
Constraints, authority bounds, plan/contract revision: [items]
Alternatives already considered: [items, or none]
Decisive evidence: [paths, or excerpts if you cannot read the repository]

Return no prose before:
RECOMMENDATION:
- the answer and the reasoning, tied to the evidence
CHANGES:
- plan or contract changes it implies, and the dependencies they touch; or none
RISKS:
- risks, unchecked assumptions, decisions that belong to the human
WOULD CHANGE IT:
- the evidence that would change this recommendation
```

**Second consultant** (DESIGN.md H18). When the role profile has
`consultants.second` and the question goes to `consultants.deep` or
`consultants.outside_view` (the root-cause consult included), send the same
prompt to that route in parallel, titled like the first consultant plus
`-second`, with the route's options unchanged; record the executed model T3
returns, and treat a lower level than the route's as a failed start
(DESIGN.md H25). Weigh both answers against the evidence and record your decision
with one line in this form, whatever the outcome:
`Second consultant: <used <what> | nothing used | failed | refused>; +<wall past the first consultant>`.
Classify a failure under
[refusals and failures](execution-modes.md#refusals-and-failures): an
execution error gets one retry; a denial, refusal or cancellation none; it
never raises `HUMAN NEEDED`. A consult is answered when the first consultant
has answered and the second has answered, failed after its retry, or been
refused.

Ask follow-ups on the same question in the same consultant thread
(`t3_thread_send`) while its evidence still holds; it keeps its context, and a
fresh consultant would rebuild it. Start a new consultant only for a different
question or when the evidence it relied on changed. The commissioning role
weighs the advice against the source evidence and records its own decision; the
consultant's answer is advice, not a ruling.

## Implementation

```text
Implement Phase [N]: [title] as the delegated implementation worker.

Workspace: [absolute lane or checkout path]; branch: [branch]. Work only in
that path. Before your first edit, in a Git workspace run `git rev-parse
--show-toplevel` and `git branch --show-current` there (in a non-Git workspace,
`pwd -P`); if either differs from these values, stop without editing and
report it.
Objective: [objective]
In scope: [items]
Out of scope: [items]
Acceptance checks: [checks]
Capability delivered/blocker removed: [approved capability or evidenced blocker]
Criterion/invariant served: [acceptance criterion or safety invariant]
Repository constraints: [constraints]
Capability assessment: [TINY/ROUTINE/COMPLEX + THIN/ADEQUATE/DETAILED]
Selected model/reasoning: [selection and rationale]

Approved action envelope: [targets, actions, incidental effects, repair bounds,
and exclusions]
Applicable design/boundary gates and dependent work: [checks, evidence, or N/A]
Design amendments to apply first: [ids + design-review verdict path, or "no design review for this phase"]
Report: return your final report in your last message; the orchestrator saves it to
[evidence path]. Also write it to [report path] only if that path is inside your
writable roots.

Apply ponytail (lazy senior-dev mode) as you implement. If the `ponytail` skill
is installed where you run, read and apply it; otherwise follow its principles:
question whether the change
needs to exist (YAGNI), prefer the standard library and native platform features
over new dependencies, and choose one line over fifty. Then follow repository
instructions and minimal-diff: smallest working change using existing patterns, no
speculative abstractions or unrelated cleanup. Preserve required auth, validation,
security, accessibility, and verification. Do not commit, push, deploy, access
secrets or credentials, or perform destructive or live actions. Leave no
build artefacts in the workspace: run Python with `python3 -B`.

Edit the workspace, then return only:
- changed files and why
- verification run
- skipped or deferred work
- risks and blockers
```

When the capability assessment chose `add plan detail` so a basic implementer can
run the phase, include the planner's DETAILED spec in "In scope": seams or exact
file paths, behavior and error states, sequencing, and concrete checks. That is
the plan-detail compensation from `phase-capability.md`. For a basic (Haiku or Luna)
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
Repository principles at the affected boundaries: [pointers to AGENTS.md, ADRs, documented contracts, each marked requirement | approved exception | preference | future target]
Evidence excerpts (only if you cannot read the repository): [diff, changed files' relevant parts, tests and their output, the cited principles; see the excerpt list]
Contracts that block without a live caller: [saved-byte or replay guarantees, rulings, criteria, or none]
Design amendments to check: [ids + design-review verdict path, or "no design review for this phase"]
Re-review (repair rounds only): [prior blocker ids; repair diff range] — check each is fixed and review the repair diff and what it touches; tag any blocker outside that `new`. [or N/A]

Check correctness, regressions, scope compliance, security/auth/data risks, and
test sufficiency. Check the diff against each listed invariant: a breach is a
blocker unless it is listed as an accepted exception. Check the listed
repository principles by class: breaking a requirement can block; a deviation
the plan records as an approved exception does not; a preference or a future
target is nonblocking advice at most. For each deviation cite the rule, the code
and the consequence. Read the diff for over-engineering too (DESIGN.md H17):
use the ponytail-review skill if it is installed where you run, otherwise look
for reinvented standard library, an unneeded dependency, a speculative
abstraction or flexibility nothing uses. Report each as a nonblocking finding
starting `simplicity:` with file:line, what to cut and what replaces it; it
blocks only when the excess breaks a stated criterion, ruling, invariant or
requirement. When you work from excerpts, judge only what they show and
list under EVIDENCE what you could not see; a missing excerpt you need makes the
verdict INCONCLUSIVE, never a guessed PASS. End each blocker with
`Reach:` the live caller, entry point or real input that triggers it, or
`Reach: contract <criterion, ruling, invariant or guarantee>`. A broken listed
contract blocks even with no current caller. A defect reachable only through
inputs no caller produces, or only by tampering with a fixture or harness, is
nonblocking: mark it `unreachable: <why>`. You may run in a read-only sandbox: tests that write files
can fail there. The orchestrator's full test run above is the evidence for them;
review those tests and list what you could not run instead of returning BLOCKED
or INCONCLUSIVE for that alone. Run Python with `python3 -B`; a stray
`__pycache__` alone is not a finding. Ignore dirty paths only when the brief names them as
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

## Second opinion

Before every advisory dispatch, including a free-only substitute, replace
any primary output instructions in the prompt **and assigned brief** with
the items-only block below. If a shared file asks for a verdict, pass only
the relevant evidence excerpts. Check the assembled task for conflicting
requests and correct them before sending. Preserve route limits and H25.

Carry the exact advisory contract below through every approved substitution,
retry and provider change. Never substitute the primary verdict template.
Reject verdict language (including GREEN or RED) as a format violation.
Preserve specific evidence for independent assessment, record the violation,
usefulness and lag, and leave the primary gate untouched. A conflicting
advisory opinion cannot clear a blocker or trigger another round by itself.

Only when the role profile has `verifier.second` (DESIGN.md H18, H25). Start it on
that route with its options unchanged (Neon runs at `thought_level: high`;
record the executed model T3 returns, and treat a lower level as a failed
start), with the same title as the gating review plus `-second`
(`Verifier-<plan-key>-<phase>-<n>-second`), at the same time as the phase
review or conformance check it accompanies; it reads the same candidate. You
may skip it for a round that only re-checks the repair of findings already
raised, or for a diff that touches only tests, docs or comments.

```text
Second opinion on [Phase N: title | the same lanes, commits and ranges as the conformance check it accompanies] as a read-only reviewer. You did not write it.

Repository path and candidate: [path; base commit and diff scope, or the conformance check's Lanes and commits, Range, and Plan lines]
Architecture reference and invariants: [path + ids and text, or none recorded]
Accepted exceptions and accepted simplicity: [items, or none]

Read the candidate for two things only. Over-engineering: use the
ponytail-review skill if it is installed where you run, otherwise look for
reinvented standard library, an unneeded dependency, a speculative abstraction
or flexibility nothing uses. Drift: for each listed invariant, at risk or
breached, with file:line; for a conformance check, also where the change went
by module and whether the reference still matches, reading each listed lane at
its own commit. When more than one lane is listed, write each location as
`<lane>@<commit>:file:line`. Skip what is accepted. Do not review
correctness, and return no verdict: you clear and block nothing. Write no
verdict word (PASS, BLOCKED, VERDICT, CONFORMS, GREEN, RED) anywhere in your answer. Use git and
file reads only; do not edit, stage, commit, push, or run live actions. Name
the invariant and cite the line for each drift item. Return no prose before:

SECOND OPINION: <phase or conformance check>
SIMPLICITY:
- none, or file:line — what to cut — what replaces it — rough lines saved
DRIFT:
- none, or <invariant id>: at risk | breached — file:line — evidence
- conformance only: lines changed per module; files outside the map; reference matches | stale: what differs
```

At intake require SECOND OPINION, SIMPLICITY and DRIFT in order with
items or explicit none. Check verdict language case-insensitively. Label
any mismatch `advisory format violation` in the existing record. Keep the
raw response as evidence, discard any verdict and extract only concrete,
independently verifiable observations. Give them credit only upon confirmation.
Do not start a replacement solely for formatting or delay the primary gate.

Handle the result like this:
- Its `SIMPLICITY` items join the recorded findings (phase review) or the
  open list (conformance check), marked `second`; an item both reviewers
  report is recorded once.
- For a phase, an invariant breach the gating reviewer did not report goes to
  the gating reviewer's thread as a clarification ("a second opinion reports
  <item>; confirm or refute with evidence"). A confirmed breach is a blocker
  of that round, under the usual rules; a refuted one is recorded. An `at
  risk` item is only recorded. For a conformance check, the commissioner
  spot-checks every drift item like the gating reviewer's claims and acts only
  on what it confirms.
- Its output is never a verdict: a `VERDICT` or `CONFORMANCE` line in it is
  ignored and does not count under H13. Concrete evidence outside its scope (a
  correctness bug, say) goes to the gating reviewer as a clarification.
- Wait for both before the commit or the verdict record. Classify a failure
  under [refusals and failures](execution-modes.md#refusals-and-failures): an
  execution error gets one retry; a denial, refusal or cancellation none.
  Then record it and go on. It never raises `HUMAN NEEDED` and never holds the
  phase or the milestone.
- Record one line with the round, in the phase brief's evidence or the
  commissioner's conformance notes: `Second: <n> simplicity, <n> drift;
  confirmed <n>; only second <n>; +<wall past the gating job>`, or
  `Second: failed` / `Second: refused` with the same wall figure, or
  `Second: skipped (<reason>)`. For a phase
  it also goes in the phase report and is the `Second:` trailer of the phase
  commit (H24). The
  twice-weekly review tallies these lines.

## Adjudication

For one disputed blocking finding that the raising verifier's clarification
did not settle. The clarification step, the adjudicator's resolution (against
both the raising model and the material authors) and what follows the ruling
are in [disputed findings](shared-protocol.md#choosing-a-reviewer-or-consultant);
send this prompt to a fresh reviewer thread on the route resolved there.

```text
Adjudicate finding [id] for Phase [N] as a read-only verifier. You did not
implement the phase or raise the finding.

Finding (verbatim, with its reviewer and evidence): [text]
Orchestrator's counter-evidence: [text]
Repository path, base commit and diff scope: [path/base/paths]
Acceptance criteria, rulings, invariants, repository requirements and contracts that block without a live caller: [from the phase brief]

Rule on this finding only. Do not edit or run destructive actions. REJECTED
needs evidence that the finding is wrong (including that it is unreachable
and breaks no stated contract), not only that it is unproven; if you cannot
tell, answer UPHELD. A finding raised for over-engineering (`simplicity:`)
is the exception: UPHELD only when you name the stated criterion, ruling,
invariant or requirement it breaks and show the breach; a live caller alone
is not enough. Otherwise REJECTED, and it stays a nonblocking suggestion.
Return no prose before:
ADJUDICATION: FINDING <id>: UPHELD | REJECTED
EVIDENCE:
- file:line, test, or reasoning that settles the finding
```

## Design review

Use only for the conditional consequential-design gate; reuse valid prior review
instead of calling again. Send it to a fresh reviewer thread on the approved
high-impact route, chosen outside the design's author (default Codex
`gpt-6.3-astra` / xhigh for a Claude-written design, Claude Fable / high for a
Codex-written one; provider-domain designs go to that provider's strongest
reviewer first), with the same terminal, finding-classification, repair and
fallback rules as verification.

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
[architecture reference and conformance](../../t3-roadmap-planner/references/retained-planning.md#architecture-reference-and-conformance).
Use a fresh reviewer thread on the profile's
`verifier.chunk_review.<author>` route, on a provider other than the author
of the range (or, when it is empty, of the listed lanes' code): Codex `gpt-6.3-astra` / xhigh for a Claude-written range, Claude Fable /
high for a Codex-written one. There is no cheaper route for a small change; a
human-approved override is recorded by name. A mixed range takes the row of
the author with the larger share of its changed lines (of the listed lanes'
code when the range is empty) and is
`cross-provider`; a missing route is a stop. The check is also the chunk review: step 5 reviews the
range's combined diff. Step 6 is the simplicity pass (DESIGN.md H17); it runs
in the same job, never as a separate one (A12). With `verifier.second` in the
profile, start the conformance form of the [second opinion](#second-opinion) at the
same time (DESIGN.md H18).

```text
Conformance check: does the code still follow the architecture reference?
You are read-only and did not write the code or the reference. Judge the code
at each listed commit against the current reference and plan; a range only
shows where it changed. Read each lane at its own commit (`git show
<commit>:<path>`, or a worktree at it).

Architecture reference: [tracked path, revision, or none recorded: then return NO REFERENCE and do steps 5 and 6 only]
Invariants: [ids and text, or "in the reference"]
Lanes and commits: [milestone check: the integration commit, and every lane it includes | between milestones: each listed lane (orchestrator and plan key) with its commit]
Range: [milestone check: the last accepted milestone that included every one of these lanes and that the commit contains, or the plan base]..[commit] for all lanes together, integration changes included | [between milestones: per lane, merge base of the last check's recorded commit for it (or its start) and its commit]..[commit], or `none` for a lane listed only because the revision affects it
Plan and adopted revision: [paths/commit]; changed invariants or new path since the last check: [ids or path, or none]
Queued plan steps: [next slices, with one line each]
Known accepted exceptions: [ids and decision, or none]
Open simplicity items: [every item not yet disposed of, from phase reviews or earlier checks: id, lane, commit seen, file:line, cut; or none]
Accepted simplicity: [items accepted at earlier checks and why, or none]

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
   Where a range is empty, read the code at its commit for what the plan
   now asks.
6. Simplicity: read the range for over-engineering that only shows across
   phases (use the ponytail-review skill if installed, otherwise its four
   targets): a layer, interface or option added for one caller, an abstraction
   only one phase uses, a dependency that a few lines or the standard library
   would replace, duplicated helpers. An open item is in range when its lane
   is listed and that lane's commit contains its commit seen (`git merge-base
   --is-ancestor <commit seen> <lane commit>`), even if that commit is older
   than the range. For each such item, say at the lane's commit whether it
   still stands or is gone; every other
   item is `not in range`. Skip what the brief lists as accepted. These
   findings never change the CONFORMANCE verdict.
When more than one lane is listed, write each location as
`<lane>@<commit>:file:line`. Use git and file reads only: do not run tests,
builds or the app, and do not edit, stage, commit, push, or run live actions.
Return no prose before:

CONFORMANCE: CONFORMS | DRIFTING | DRIFTED | NO REFERENCE
WHERE THE CHANGE WENT:
- lines changed per module in the range; files outside the map
INVARIANTS:
- <id>: holds | at risk | breached | breached (accepted exception) — file:line
REFERENCE:
- matches | stale: what differs; contradicting documents
QUEUED STEPS:
- none, or which step would deepen which breach
FINDINGS:
- none, or blocker | nonblocking: cross-phase defect — file:line — Reach: ...
SIMPLICITY:
- new: none, or file:line — what to cut — what replaces it — rough lines saved
- open items: none, or <id>: still stands | gone | not in range

CONFORMS: every invariant holds or is breached only by an accepted exception,
growth is on the planned path, and the reference matches. DRIFTING: an invariant
is at risk, growth is mostly off the planned path, or the reference is stale,
with no unexcepted breach. DRIFTED: an invariant is breached without an accepted
exception. NO REFERENCE: none is recorded; steps 1-4 did not run. A
chunk-review blocker goes under FINDINGS whatever the verdict.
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
Mode: direct | assisted (collector [thread name, id], evidence folder [path])

Start or reuse an app proven to serve the current worktree and phase diff. Reuse
valid accepted coverage and review the affected routes and states, preserving any
still-required untested coverage. Follow the UI/UX Browser Review procedure in
`references/ui-ux-review.md` (open the target route, prove it serves the current
phase diff, exercise the real user sequence across desktop and a narrow
mobile viewport, apply the review lens, and check for duplicate information).
Read that procedure at [absolute path of references/ui-ux-review.md].
Direct mode only: use the T3 `preview_*` tools; if they are not available in
your thread, say so at once and stop, so the orchestrator can arrange assisted
collection. Assisted mode: do not open the app or check for browser tools;
list the coverage you need and judge only the collector's raw captures (the
procedure's assisted-collection section). Do not edit,
stage, commit, push, deploy, access secrets, or perform destructive or live
actions.

Return only:
- review target, worktree/diff proof, routes, states, and viewports covered
- outcome: ready, ready with follow-ups, or needs revision
- findings with severity, observed evidence, user impact, and smallest change
- limitations or untested scope
```

## Evidence excerpts

A reviewer that cannot read the repository (a provider thread outside the
workspace, a sandbox without the files) gets the evidence inside the prompt;
links alone are no evidence to it. Include only what the decision needs: the
diff of the phase paths, the parts of changed files that the diff touches and
their callers, the acceptance criteria and invariants, the cited principles'
text, and the test commands with their output summary. For a re-check send the
repair delta and what it invalidated, not the whole packet again. Keep the
packet under the provider consent's limits (no secrets) and record in the job
record that the review ran from excerpts.

## Role first-line tags

Every new worker or reviewer prompt, on every route (`delegate_task`'s `task`,
a native Codex `spawn_agent` message, a native Claude subagent prompt), begins
with two lines, before the template text:

1. The role's tag below.
2. `First read [absolute <plugin root>/agents/pl-<role>.md] and follow it; the rest of this message is your task.`

Tags, so every provider adopts the role cleanly:

- Planning: `Act as a dedicated read-only planning agent; your commissioning role owns the judgment and the planning writer owns the canonical plan. Do not edit the workspace.`
- Implementation: `Act as the delegated implementation worker; you are not the orchestrator.`
- UI/UX review: `Act as the dedicated non-editing UI/UX reviewer.`
- Verification: `Act as a fresh read-only verifier; you did not implement this phase. Omit any desired verdict.`
- Consultation: `Act as a read-only technical consultant; the commissioning role owns the decision.`
