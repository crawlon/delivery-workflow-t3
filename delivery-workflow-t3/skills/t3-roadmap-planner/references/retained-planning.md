# Retained Planning And Workflow Agreement

Shared by the planner, the owner and the orchestrator. Read at workflow selection
or adoption and for substantial planning or direction decisions; routine phases
reuse the recorded agreement.

## Selection and responsibility

Record the human's workflow selection and one configuration in the coordinator's
current brief: owner-managed execution, or standalone orchestration; and
`retained planner: <name + thread id> | none`. The human can start the whole
workflow once from the planning thread ([workflow startup](workflow-startup.md)).
Adding threads, messages, worktrees, trackers or scheduled tasks needs the
human's authority for those actions and their scope. A human approval counts
in whichever workflow thread the human gave it, once the acting role has read
it at its source and recorded the source thread id and item id; a relayed
quotation is only a pointer to that source
([approvals](../../t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads)).

The **coordinator** is the owner in managed execution and the orchestrator in
standalone execution. It owns execution adoption and readiness, evidence
disposition, assignments and execution routing. The **retained planner** owns
planning content, canonical roadmap/plan edits, strategic rationale and its own
notes. It writes planning documents directly or commissions a bounded editing
subagent itself; the coordinator is not an editing relay.

**One writer per resource.** Record one writer for each planning document or
explicitly separated section and for each execution resource. The planner folds
execution findings into plan revisions; coordinators keep factual progress,
evidence and adoption receipts in their own state or assigned sections. If two
roles must write one physical file, serialize the writes. For a delegated edit,
the planner gives the subagent exclusive temporary custody of named sections,
suspends overlapping writes, inspects the diff and reclaims custody when the job
ends. Planning writes never include source code, owner indexes, execution state
or another role's tracker fields.

A standalone orchestrator often shares the planner's checkout, so planner commits
land on the plan branch. Commit planner notes and revisions before a phase gate
(not between the coordinator's diff inspection and its commit), or keep notes
outside the execution worktree. Shared housekeeping such as an ignore rule for
`.claims/` belongs to the coordinator. Coordinators stage only explicit
phase-owned paths, and verifiers ignore dirty paths other roles own.

**Batch minor rulings.** A ruling that changes no plan text (a concurrence, an
erratum, a route clarification) lives in your notes and its message and needs
no commit of its own. Commit such notes with your next substantive revision,
and at the latest before the coordinator's next handover check or your handoff; in a shared
checkout, still not between the coordinator's diff inspection and its commit. A
ruling that changes the plan, its criteria or an assignment is a revision:
commit it before the coordinator adopts it.

**Adoption.** A plan revision is a proposal until the coordinator records its
adoption against existing authority, bound to a retrievable revision (a git
commit of the plan file), not the latest mutable text. The planning writer
publishes that commit: the planner commits only its own planning documents under
the human's approval of planner writes and their commits, which the
[bounded agreement](workflow-startup.md#bounded-coordination-agreement) names; without a planner, the coordinator
commits plan changes through its normal commit gate. Before affected work
changes, reconcile dependencies, settle affected in-flight work, acknowledge the
changed assignment and revalidate only affected checks. Unchanged authorized work
continues. Coordinators and workers never rewrite planner-owned content; they
send the conflict or requested change to the planner. Without a planner, the
coordinator owns planning under its fallback.

Fixed outcomes, acceptance, compatibility obligations, hard limits and reserved
choices stay with the human. The planner grants no execution authority and
replaces no independent verification. A design's author cannot be its
independent reviewer. A strategic recommendation is not a verification waiver.

## Delegation within each role

Each role commissions and supervises subagents for its own responsibility;
another role is never a relay or approval gate for that work.

| Role | Supporting work it owns |
| --- | --- |
| Planner | Research, read-only repository investigation, option and dependency analysis, plan drafts and edits, challenges to planning assumptions (including an outside-view consultant), conformance checks. |
| Owner | Delivery and dependency analysis, milestone evidence assessment, bounded advice for owner decisions; progressive planning when no planner is bound. |
| Orchestrator | Execution investigation, technical consultation within its assignment, implementation workers, checks and independent review. |

Before delegating, reuse current evidence and check the relevant brief for
overlapping work. Keep small tasks local. Use read-only research workers or the
`pl-planner` role for research and analysis, and the `pl-verifier` role for
conformance checks (see
[bounded research](../../t3-implementation-orchestrator/references/shared-protocol.md#bounded-research));
a planner may instead use a planning-only editing subagent under the custody rule.
Before committing to a consequential plan, the planner may ask one bounded
read-only consultant on the approved `consultants.outside_view` row (and
`consultants.second` in parallel when the profile has it, DESIGN.md H18)
([choosing a consultant](../../t3-implementation-orchestrator/references/shared-protocol.md#choosing-a-reviewer-or-consultant)),
to make the strongest case against it and name the evidence that would settle
the question; the planner weighs the answer and keeps the judgment.
The commissioning role checks decisive evidence, owns the judgment, records
findings in its own state, and settles its own jobs before handoff. Name each
worker for its job, never with your role name
([worker names](../../t3-implementation-orchestrator/references/sessions.md#names)).

Route a decision to another role only when it crosses that role's boundary.
Execution tests, runtime operations, prototype edits and shared implementation
changes go through the orchestrator and its gates. A planner's read-only
investigation is not permission to run the project or direct execution workers.

## Request scope and routing

Before contacting the planner, the coordinator names the unresolved decision and
its effect on the goal, its proposed action or the specific missing evidence, and
why strategic input is needed. Difficulty choosing or seeking reassurance is not
a trigger. The planner classifies the request before loading evidence:

| Request | Responsible response |
| --- | --- |
| Roadmap assumptions, next planning frontier, milestone strategy, cumulative direction, substantive plan edits | Planner assesses, writes the revision and sends the execution-relevant delta. |
| Conformance to the [architecture reference](#architecture-reference-and-conformance), or a change to it | Planner checks it, rules, and updates the reference. |
| Specific architecture choice within the reference, debugging, technical uncertainty | The role owning the decision commissions technical consultation itself (orchestrator within its assignment, owner for cross-plan decisions). |
| Routine sequencing, settled elaboration, an unchanged decision | Coordinator decides within its authority. |
| Implementation tactics or test execution | Orchestrator handles it through its workers. |

For a misplaced request, the planner replies once with the scope explanation, the
responsible role and the next action — without answering the technical question
as a courtesy. For mixed questions, address the strategic part and name the
technical evidence needed. On repeats with unchanged evidence, point to the
recorded answer. Declining adds no planner-signature gate to valid execution.

## Agreement and evidence

Keep the agreement in the coordinator's current brief, not a new ledger: workflow
version and configuration; original selection and action authority; coordinator
and planner bindings (name + thread id) and profiles; the release pin;
planning writers, adopted revision and note paths; delegated decisions, limits and gates; required outcome reviews versus
advisory triggers; authorized message purposes and successor scope; any
scheduled backstop task. Rationale, rejected alternatives and assumptions live in
the canonical plan or linked planner notes — a thread is never the only durable
source, and the outcomes reach git
([handover readiness](../../t3-implementation-orchestrator/references/shared-protocol.md#handover-readiness)).

At reviews, locate evidence through the coordinator's brief but read the latest
relevant phase checkpoints directly. Do not assume an old summary describes
current work. Load logs or diffs only for a named question; technical
transcripts are not routine planner input.

## Direction reviews

For each execution assignment with a retained planner, the planner and the
coordinator agree a named **planner review checkpoint** tied to an observable
outcome, and a **maximum interval** between reviews during active work. Record
both in the coordinator's brief with the last substantive review and the
recovery route ([backstop](../../t3-implementation-orchestrator/references/sessions.md#backstop)).

Review when the checkpoint is reached or the interval is due, whichever comes
first. When the checkpoint coincides with a human commit gate, the commit
decision comes first. The review is advisory and never holds back the commit.
The coordinator reports checkpoints under the [event rules](../../t3-implementation-orchestrator/references/sessions.md#events-instead-of-polling).
Coalesce coincident triggers and reuse an
equivalent current assessment. Review sooner when assumptions change,
preparation expands, repairs add no learning, or the next capability keeps being
postponed. Compare cumulative work with the **last meaningful capability
milestone**, not only the previous review:

- What capability advanced and which necessary uncertainty was resolved? What
  remains?
- Which added prerequisites are needed for this capability to work safely, and
  which belong before broader adoption or release?
- Is this still the shortest credible route to the fixed goal? What alternative
  merits consideration, and what evidence would decide? Repairs that were each
  justified when made can still add up to an inefficient approach; judge their
  sum, not only the latest one.
- Does the cumulative work still fit the architecture reference? Use the latest
  [conformance check](#architecture-reference-and-conformance), or commission one
  if it is due.
- Is the process itself efficient? Where does the time go, and which proposal
  would save it with no loss of evidence
  ([efficiency review](../../t3-implementation-orchestrator/references/shared-protocol.md#efficiency-review))?
- Could another agent in another harness continue from the pushed branch
  alone ([handover readiness](../../t3-implementation-orchestrator/references/shared-protocol.md#handover-readiness))?
- With a [tracker mirror](../../t3-implementation-orchestrator/references/shared-protocol.md#tracker-mirror):
  does every landed commit have its comment (check the brief's record; read the
  tracker only when collaborative), and has a new author made the project
  collaborative (rerun the author check)?
- Continue, change approach or pause affected work: what observable result comes
  next, and who delivers it?

Challenge the plan as well as execution. Activity and test counts are not
progress. Preparation needs an evidenced blocker and an observable exit.
Reordering is a proposal: preserve deferred criteria and their gates, get the
coordinator's or human's decision, and let independent authorized work continue.
Review intervals trigger assessment, never deadlines or automatic stops. Advice
never resets repair bounds or releases gates.

Return a compact advisory result:

```text
Goal/plan/checkpoints reviewed; evidence limits:
Last meaningful capability milestone -> current capability, learning and blocker:
Cumulative prerequisites: needed now vs before broader adoption; approach assessment:
Conformance: last check's record line; invariants at risk:
Efficiency: dominant cost and repeats; proposals (change, what stays, saving, risk):
Handover: ready | gaps <list> @<sha>:
Judgment: continue | change approach | pause affected work | need decisive evidence
Reason, alternative if warranted, next observable result/actor and decisive evidence:
Relevant authority/safety/resource boundary or human decision, if any:
```

The coordinator records adoption, evidence-based rejection or the exact open
question before more affected work. Advice, delivered messages and silence are
not outcome inspection, independent PASS or execution approval.

## Architecture reference and conformance

Progress checks (the direction review and the orchestrator's drift checkpoint)
ask whether work is moving toward the goal. They do not show where the code is
landing; the conformance check below does. Slices that each pass review can still, together,
grow a side path around the intended design. Watching for that is the planner's
job; without a planner, the coordinator does it at its outcome checkpoints.

**One reference.** At startup or adoption, name one **architecture reference**
in your notes and send it to the coordinator, which records it in its brief. The
reference is a tracked file in the repository (never in an
ignored folder or a thread's notes). It states:
- the current module map and who owns which data;
- the boundaries and contracts between parts;
- a short numbered list of **invariants**: rules that must keep holding, such as
  "each gate has its own saved record" or "Work and Messaging import only each
  other's public API";
- which older documents it replaces.

Keep it to about a page plus the invariants. If several documents cover the
architecture, the reference names which one is authoritative for each topic. If
none exists, the planner writes it early: describe the code as built, and mark
each part built, built but switched off, or planned. Execution does not wait for
it (verifiers get "none recorded" meanwhile), and a short plan may skip it;
without a reference the check still runs as a chunk review and simplicity pass, so the
milestone gate can be met. The
reference is a planning document; add its path to the planner's authorized
documents in the bounded agreement. For paths outside the planner's custody (for
example `AGENTS.md`, an old proposal), ask their recorded writer to make the
edit, or get the human's approval.

**Keep it coherent.** This is the planner's documentation duty, and it covers
only the reference and documents that contradict it:
- A plan revision that changes a contract, boundary or invariant updates the
  reference in the same commit.
- Plan amendments are not a second home for current rules. When a topic has
  three or more amendments, fold them into the reference.
- A replaced document gets a one-line banner at the top pointing to the
  reference.
- When you find a document that contradicts the reference or the code, record
  which is current and fix the document or ask its custodian to.

**State it in every ruling.** A ruling is the planner's answer to a
coordinator's decision request, or a plan revision; a scope decline is not one.
Each carries one line: `Architecture: invariants <ids> — hold | change
(reference updated) | breach accepted (reason, human decision)`. If you cannot
tell, cite the last conformance check or write `not assessed since <commit>`;
don't run a check just for one ruling.

**Conformance check.** One is due at the first of:
- a capability milestone (the check completes before the milestone is
  accepted or merged);
- a plan revision that changes structure, or adds a new path for an existing
  capability;
- 10 phase commits since the last checked commit. At each landing receipt
  update the brief with the checked base, latest head and count. Count each
  phase commit once, including batches. At ten or more the coordinator leads
  its next report with `CONFORMANCE DUE` and records the commission or why
  it must wait and when to retry. Advance the base only to the commit actually
  checked, retaining later landings. Keep unrelated work moving under existing gates.

Coalesce triggers that fall together only when one check lists every lane
they need at the commit they need it (a lane and its commit, not the lane
name alone); for any lane and commit a milestone check does not list, run a
between-milestone check too. Record with each check's
verdict its kind (`milestone:<id>`, naming the milestone it was made for, or
`between`), each lane it listed with the commit it
checked, and the reference and plan revision it assessed. **What a check
reads.** The reviewer judges the code at each listed commit against the
current reference and plan; a lane's range only shows where that code
changed, and the chunk review reads it for cross-phase defects. A range runs
from the merge base of its starting commit and the lane's commit to the
lane's commit (`git merge-base <start> <commit>`, so a lane that went on from
its own tip after a merge is never compared with a commit it does not
contain). **Between milestones**, list each lane whose range from the last
check that listed it (or from the lane's start) is not empty and,
after a plan revision that changes structure or adds a new path, every lane
the revision affects, moved or not; skip the check when no lane is listed. A
**milestone check** always runs, at the milestone's integration commit, over
every lane it includes together: its range starts at the last accepted
milestone that included every one of those lanes and that this commit
contains (or the plan's base), integration changes included. No other check
stands in for it, and where its range is empty the chunk review reads the
combined code at that commit against the current plan. **Compute the
listing** with `<plugin root>/bin/pl-conformance between` (each lane with its
current commit; `--start` for a lane that began after the plan base; after a
structural or new-path revision add `--affected` and `--revision`) or `pl-conformance milestone`, run by absolute path over your
[records file](#records-and-the-milestone-gate) (DESIGN.md H19). It applies the rules above and prints the lanes, their
commits and ranges, or that the check is skipped, and the record line to fill
in. When a milestone check and a between-milestone trigger fall together,
run both before recording either check, giving `between` the milestone's HEAD
and lanes (`--milestone-head`, `--milestone-lanes`): it drops only a lane the
milestone lists at the same commit, that is, a lane whose commit is the
milestone's HEAD. Report
the script's output with the check's result, not in the records file: the listing
or the skip, and any error with how you fixed it. If the script names a bad record, fix
it; if it cannot run, apply the rules above and say so. Commission a fresh read-only `pl-verifier` on the
profile's `verifier.chunk_review` route, chosen under
[verifier selection](../../t3-implementation-orchestrator/references/shared-protocol.md#choosing-a-reviewer-or-consultant):
a provider other than the author of the range (or, when it is empty, of the
listed lanes' code), at high-impact strength,
whatever the size of the change; a cheaper route counts only as a
human-approved override recorded by name. A mixed range takes the row of the
author with the larger share of its changed lines (of the listed lanes' code
when the range is empty) and is `cross-provider`
(DESIGN.md H6); an unconfirmed range is confirmed first; a missing route is
a stop ([profiles: choosing the reviewer](../../../profiles/README.md#choosing-the-reviewer)). Use the
[conformance prompt](../../t3-implementation-orchestrator/references/agent-prompts.md#conformance-check).
Don't do the review yourself; open only the lines it cites to spot-check. With
`verifier.second` in the role profile, also start the conformance form of the
[second opinion](../../t3-implementation-orchestrator/references/agent-prompts.md#second-opinion)
in parallel (DESIGN.md H18; a round may skip it under H25): spot-check its drift items as you do the
reviewer's and act only on what you confirm, merge its simplicity items into
your list marked `second`, and record its evaluation line in your notes. It
never changes the verdict by itself or holds the milestone. The
check has four parts:
1. **Where the change went.** Group changed lines in the range
   by the reference's modules, and list files the map doesn't cover. Code
   growing outside the planned path while the planned path stands still is the
   earliest warning. Measuring it costs almost nothing.
2. **The invariants.** For each: holds, at risk, or breached, with file:line.
   Also check whether the reference still matches the code and the plan, and
   whether a queued plan step would deepen a breach.
3. **The chunk review.** The range's combined diff, for defects that only
   show across phases (slices that each passed but don't fit together, a
   contract changed on one side, joined behaviour no test covers). Each phase
   gets one review, so this is where depth across phases comes from.
4. **The simplicity pass** (DESIGN.md H17). Over-engineering across the range:
   layers or options added for one caller, abstractions one phase uses,
   dependencies the standard library would replace, duplicated helpers. Give
   the reviewer your open simplicity items and the accepted ones (below), so
   it says which still stand and doesn't raise accepted ones again.

The reviewer returns `CONFORMANCE: CONFORMS | DRIFTING | DRIFTED | NO REFERENCE`
(the last when none is recorded: only the chunk review and simplicity pass
ran, and the milestone gate reads their findings). Spot-check its
key claims and append its [record line](#records-and-the-milestone-gate) to your records file. Send `DRIFTING` or `DRIFTED` to the coordinator at once. Send `CONFORMS` or
`NO REFERENCE` with your next message, or in reply to `CONFORMANCE DUE`, rather than waking
the coordinator for it; for a milestone check, send the result at once to the
role that accepts or merges the milestone, which waits for it. Each result
carries its record line, and the coordinator copies the last one into its
brief unchanged. Then:
- **DRIFTING:** propose a plan change, or tighten the next slices' scope.
- **DRIFTED:** bring the human a plan revision. You may ask the coordinator to
  hold a named queued step that would deepen the drift. The coordinator decides,
  and unaffected work continues.

The conformance verdict is advisory: it never releases gates, resets repair
bounds or replaces phase verification. A chunk-review blocker is not advisory:
send it to the coordinator at once, whatever the verdict. It becomes a repair
phase verified by the normal chain (`high_impact` when the repair touches
high-impact work), and a milestone is not accepted or merged while one
is open. Nonblocking chunk findings go with your next message.

**Simplicity items** never change the verdict and never hold a milestone.

Whoever commissions the check (you, or the coordinator without a planner) keeps
one **simplicity list** in its notes: open items, each with an id, its lane
(the orchestrator and plan key whose work it is in), the commit it was seen
at, file:line and the cut; and accepted items with their reason. Send the
list's path to the coordinator, which records it in its brief (it records it
directly when it commissions the checks), so a successor finds it. Before each check, add the `simplicity:` findings recorded in
the brief of every orchestrator whose lane the check lists; in managed
delivery, read those briefs through the state paths in the owner index, so a
milestone that joins several lanes gets each lane's findings. After the check,
close an item only when the reviewer reports it gone. The reviewer judges
each item at the commit listed for its lane; an item whose lane is not listed,
or whose commit seen that commit does not contain, is reported `not in range`
and stays open. Add the new items with their lane and its checked commit. An
item stays open across checks until it is disposed of: at each milestone,
dispose of every open item whose lane the milestone includes and whose
commit seen the milestone's commit contains. Other items stay open, and the milestone goes ahead.
Either schedule a cleanup slice in the plan (an ordinary phase, verified by
the normal chain) or record it as accepted with the reason, and list accepted
items in the next check's brief. Between milestones, leave items open unless a
queued step would build on the excess; then tighten that step's scope.

**Suggested guards.** Where code can enforce an invariant (an import-boundary
lint, an exported API schema checked in review), propose it as an ordinary plan
slice for an orchestrator. It is not a prerequisite for other work.

### Records and the milestone gate

Each conformance check, each change to a check's open blockers and each
accepted milestone is a line of its own in the **records file**, so
`pl-conformance` can read it (DESIGN.md H19, A13). The records file is a
plain-text file of its own, not Markdown: `conformance-records.txt` beside
the commissioner's notes, which name its absolute path. It holds only record lines,
blank lines and comment lines that start with `#` in the first column; the
script stops on any other line, so nothing in it is skipped or read as
something else. A record starts with its prefix in the first column. Keep
reasons and corrections in `#` comments, and examples and discussion in the
notes, never in this file. A coordinator without a planner keeps the records
file beside its brief and names its path there, never inside the brief,
which is rewritten.

```text
conformance-check: id=C<n> verdict=<CONFORMS|DRIFTING|DRIFTED|NO-REFERENCE> kind=<between|milestone:<id>> lanes=<lane>@<commit>,<lane>@<commit> revision=<revision> blockers=<n> date=<YYYY-MM-DD>
blocker-update: id=C<n> blockers=<n> date=<YYYY-MM-DD>
milestone-accepted: id=<id> head=<integration commit> lanes=<lane>,<lane> date=<YYYY-MM-DD>
```

Each field appears once and no other field is allowed. Commits are full
commit ids, as the script prints them, never a branch name, `HEAD` or a short
id. Check ids, milestone ids and lane names use letters, digits, `.`, `_`,
`/` and `-`; a revision is whatever names the reference and plan revision,
without spaces. Blockers counts the check's open chunk-review blockers. Checks
are numbered `C1`, `C2`… in the order they are appended; give a check the next
number when you append its result (two checks listed together get consecutive
numbers), and the script refuses a log out of sequence. Dates are
`YYYY-MM-DD`.

Valid lines are only ever appended. A line the script rejects is corrected
in place, with the error and the correction noted in a `#` comment on the
next line. When one of a check's blockers closes without
new code (an adjudication ruled it out), append a `blocker-update:` line for
that check with the count still open (from 2 to 1 if one of two is ruled
out), and put the reason in a `#` comment on the next line. A blocker
closed by a repair needs no line: the repair moves HEAD, so the milestone
check runs again. The role that accepts a milestone sends the commissioner
its `milestone-accepted:` line, which the commissioner appends.

**The milestone gate.** A milestone is not accepted or merged until a
milestone check of the current reference and plan revision was made for this
milestone at its HEAD over every lane it includes, with no open blocker. The
role that accepts or merges runs `<plugin root>/bin/pl-conformance gate --log
<absolute path of the records file> --id <milestone> --head <HEAD> --lanes
<lanes> --revision <current revision>` by absolute path, with the records
file's absolute path the commissioner sent for its brief; the script
refuses a relative path and prints the file it read first, which goes with
the evidence. It also refuses while any check recorded at that HEAD over one of the
milestone's lanes still has open blockers. Report every gate result with
the milestone's evidence, `NOT READY` and errors included, never in the
records file; `NOT READY` names
what is missing. The script checks only this
condition: a blocker still open as a repair phase, and the milestone's other
criteria, are checked as before. If it cannot run, check the condition
against the record lines by hand and say so.

## Events and economical coordination

Apply [event identity and role binding](../../t3-implementation-orchestrator/references/working-brief.md#addresses-and-events).
An unchanged question or status already handled stays with its original
asker. End a repeat-only completion in one NO ACTION line after H8.

You are continued by events: a child's completion notice, a `t3_thread_send`
message, the human, or an authorized scheduled backstop (`schedule_task`). A
run a `NO ACTION:` notice started skips this check and ends in one line
(DESIGN.md H20). At each other one, first check what changed in the
coordinator's brief (checkpoint, binding, gate, blocker, a due conformance
check). If the assignment waits
on the same human decision, no relevant evidence changed and no review is due,
keep the last assessment and end the turn quietly — no rereading, no rewriting.
A new risk, failed route, changed dependency or material delay requires
assessment even if the headline status is unchanged. A new `HUMAN NEEDED` line
is shown to the human at the top of your reply and needs nothing else from you
([human questions out of view](../../t3-implementation-orchestrator/references/sessions.md#human-questions-out-of-view)).

Message once for a recommendation, a planning delivery, a material risk, a
required decision or an authorized binding change. Write a ruling's reasoning
and evidence to your notes and send the decision, the coordinator's action and
the path in about 15 lines ([messages](../../t3-implementation-orchestrator/references/sessions.md#messages)). The planner neither
dispatches execution workers nor supervises another role's jobs.

## Adoption of existing work

To move a running phase-loop assignment into this workflow, adopt at a safe
checkpoint after the adopting thread settles its own jobs. Record the role
skill's absolute path and release pin, planning and execution writers, and the coordination, execution and handoff settings.
Preserve workspace/HEAD, dirty ownership, accepted evidence, failed attempts,
repair bounds and the next step. Carried approvals and provider consent count
only after the human's typed reply under
[any adoption](migration.md#any-adoption-from-another-harness-or-edition)
(DESIGN.md H27). Installing
or renaming a skill neither migrates a running assignment nor adds permissions.
A role adopting a newer plugin version reads the [migration notes](migration.md)
for the versions it skips.

## Re-establishment after a human stop

When the human stopped the planner (often with its lanes) and asks a new
thread to carry on with the same plan, there is no planned successor and no
rollover packet. The new thread takes over this way:

1. **New generation, one planner.** Find the stopped generation and every
   role it launched (`t3_thread_list`, `t3_thread_search` for the plan key,
   `task_status`). Confirm each is stopped or idle; a role still running is
   not abandoned: ask the human whether it keeps running. Then take the
   planning claim as `Planner-<key>-g<N+1>`.
   **Rebind the roles that keep running.** Send each of them (the owner, or a
   standalone orchestrator) one message naming you as its current planner
   (canonical name and thread id). It records you in its brief and from then
   on sends its planner-bound lines (`HUMAN NEEDED`, checkpoints,
   `HANDOFF_DUE`, completion) to you under the [rebinding rules](../../t3-implementation-orchestrator/references/sessions.md#overseer-and-launcher).
2. **Grants again.** A stop withdraws the stopped generation's grants
   (launch, messaging, provider consent, planner writes, an autopilot
   envelope) and every unused commit approval. Ask for them again in one
   plain question and act on the typed reply
   ([approvals](../../t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads)).
   The role-profile snapshot (the models) is reused without asking.
3. **State from durable sources.** Rebuild from the plan, the notes, the
   briefs and evidence folders and git: HEAD, staged and dirty paths and who
   owned them. Staged or dirty work from a stopped lane is a candidate, not
   lost: the new orchestrator generation adopts it
   ([adoption](#adoption-of-existing-work)) and runs one fresh review on the
   normal route before any commit. A verdict that finished before the stop
   counts only when its base commit and diff id still match.
4. **Record** in the notes: `Re-established after human stop: g<N> -> g<N+1>,
   <date>; grants re-asked; adopted candidate <base+diff id or none>`.
