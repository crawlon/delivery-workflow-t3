# Changelog

## 1.19.2 — 2026-12-25

Require independent disposition after scope changes. Bind repeat-review stops
to both verdicts and the consultation answer. Split usage at verified role appointments.

Claude sibling: `5843a22` unchanged, no new review or approval rules.
Codex sibling: `3f982a8` unchanged. Weekly notes inaccessible (Operation not permitted).

## 1.19.1 — 2026-12-24

Wait once for the last supervised role run before yielding. Reject scheduled
IDs as approval evidence. Recognize successor owners and matching lane
packets in usage reports. Keep examples generic and release history here.

Claude sibling: `5843a22` review only, no overlapping changes.
Codex sibling: `3f982a8` unchanged. Weekly notes inaccessible (Operation not permitted).

## 1.19.0 — 2026-12-22

Recommend Opus and Sonnet 5.6. Pin Sonnet High to preserve effort.
Offer explicit ordinary review and implementation fallbacks. Codex implements with Astra 6.3 High,
Sol 6.2 High and Luna Max by tier. Escalate repairs that exceed the tier.
Use Astra 6.3 High for bounded planning and standard ordinary review,
XHigh for consequential reviews and deep consultation. Preserve existing
selections and cost-tiered ordinary Sol reviews.

Claude sibling: `1ff2068` unchanged. Dec 14 review assessed Dec 21.
Codex sibling: `3f982a8` unchanged. Weekly notes not read (Operation not permitted).

## 1.18.0 — 2026-12-21

Index decisions by source and scope. Check successor interpretations on real
cases. Track the ten-commit trigger on receipt and verify follow-up review
coverage. Recognize paired planner and orchestrator openings in review metrics.

Claude sibling: `1ff2068` unchanged, Dec 14 review covered Dec 21.
Codex sibling: `3f982a8` unchanged. Weekly notes not read (Operation not permitted).

## 1.17.1 — 2026-12-20

CT-259 uses a stable timer command with read-only local schedule checks.
Check the bound planner and claim on every timer scan. Report stale
bindings, timer and manual coverage separately. Upgrade in observation.

Claude sibling: `1ff2068` unchanged. Dec 14 review covered Dec 20.
Codex sibling: `3f982a8` unchanged. Weekly notes not read (Operation not permitted).

## 1.17.0 — 2026-12-20

Start persistent roles as independent T3 threads. Verify the first run,
route actionable events explicitly and check failures by current bindings.
Keep workers delegated and migrate legacy roles at authorized handoffs.

Claude sibling: `1ff2068` unchanged. Dec 14 review covered on Dec 20.
Codex sibling: `3f982a8` unchanged. Weekly notes not read (Operation not permitted).

## 1.16.0 — 2026-12-20

Keep a ready queue and check independent work outside a busy slot.
Before voluntary waits, check candidate decisions and idle resources with
pl-brief check --parallelism. Follow dispatch through to actual startup.
Existing modes, grants and timers stay unchanged.

Claude sibling: `1ff2068` unchanged, Dec 14 review covered in Dec 20 review.
Codex sibling: `3f982a8` unchanged, weekly notes not read (Operation not permitted).

## 1.15.1 — 2026-12-18

Carry the named check and exact operation limits into every assignment.
Keep advisory templates separate and flag malformed returns. Replace
superseded live settings at source. The Linear watcher records scan gaps,
failed attempts and late own receipts. Reconcile gaps at checkpoints.
Existing schedules need both the gate and prompt updated in place.

Claude sibling: `1ff2068`, unchanged. Dec 14 review covered in Dec 18 review.
Codex sibling: `3f982a8`, unchanged. Weekly notes not read (Operation not permitted).

## 1.15.0 — 2026-12-16

H32 offers three scheduling modes and checks capacity before waiting.
Carry exclusions through delegation and stops, preserve advisory reviews
on route changes and reconcile parked profiles before resuming.
Update existing briefs in place. No automatic changes to running roles.

Claude sibling: `1ff2068`, unchanged. No new scheduling or review changes.
Codex sibling: `3f982a8`, unchanged. Review notes not read (Operation not permitted).

## 1.14.0 — 2026-12-15

H31 adds a provider-independent Linear gate for the Alytiqa pilot.
Observe before notifying. Preserve pending events across planner changes.
No watcher is enabled by installing the plugin.

Claude sibling: `1ff2068`, ledger only. Keep the repository hook option.
Codex sibling: `3f982a8`, unchanged. Keep checkpoint fallback.

## 1.13.1 — 2026-12-14

Reject re-import over damaged brief history. Preserve the first snapshot
on new imports and report hashes for non-UTF-8 sources. Coordinators supply
current decisions and verify them on readback. Existing valid briefs
continue in place without re-import.

Claude sibling: `b7be678`, unchanged since 1.13.0.
Codex sibling: `3f982a8`, unchanged since 1.13.0.

## 1.13.0 — 2026-12-14

Trial H30 adds a checked current brief with lossless history, delivery-scoped
role routing, duplicate event handling and read-only health reporting. T3
still controls native wake-ups. Evaluate components independently over three
reviews. Keep the 1.12.0 release available for rollback.

Claude sibling: `b7be678` (1.8.10), verdict-count clarification is separate
from this trial. Preserve repair counts when archiving.
Codex sibling: `3f982a8`, no new commits. Review notes inaccessible under
macOS privacy (Operation not permitted).

## 1.12.0 — 2026-12-13

Orchestrators on all providers can continue through unlimited compactions
(H28). After each one, verify the phase, authority, jobs, evidence and next
action. Transfer at a safe checkpoint on human request, an unresolved gap,
repeated state loss or demonstrated reasoning failure. Keep the existing
launch permissions and exclusive claim. Startup drops the count choice.
The next three reviews with this policy measure usage and state loss.

Codex coordinator recommendations (H29) use `gpt-6.3-astra` at high for the
retained planner and medium for owner and orchestrator. Existing approvals,
provider assignments and worker routes carry forward.

Claude sibling: `7758f66`, no new commits. December 10 reported lanes running
through 8–17 compactions without a handoff.
Codex sibling: `3f982a8`, no new commits. Retain reassessment after compaction
and per-thread counts. Review notes inaccessible under macOS permissions.

## 1.11.0 — 2026-12-11

The human asked why work on T3 used as much Claude as it did on Claude
alone. Since 2026-12-10, about 82% of the Claude tokens went to coordinator
threads (owner, planner and two Claude orchestrators) re-reading about 215k
of context on every step, not to the work. The human then adopted that
finding and the 2026-12-11 review's suggestions (ledger T24–T32).

- **Quiet coordination** (H20, T26). A message goes only when the recipient
  must act or its work changes; never an acknowledgement, thanks, "noted",
  FYI or a copy of a notice. One message per recipient per turn. The owner
  sends the planner `HUMAN NEEDED` lines and the planner-bound events, one
  list in owner `coordination.md` → Events, even when a lane's notice started
  the owner's turn; the planner reads the rest in the owner index at its
  review checkpoint. A run started by a `NO ACTION:` notice ends in one line;
  its only tool call is the H8 failed-child check when it waits on a child. A
  new lane's ready startup acknowledgement still gets its `CONTINUE`
  (`sessions.md`, owner `coordination.md` and `SKILL.md`, planner
  `SKILL.md`). The full fix is a T3 option to notify a parent only
  for failures, questions and explicit sends.
- **No answering another thread's question** (H21, T24) and **one asker per
  decision** (H22, T25), in `sessions.md` → Human questions out of view,
  with the owner and planner lines pointing to it.
- **After a refusal, the human's route is the decision** (H23, T27) and the
  same lane runs it; no relabelling a refusal as an availability failure
  (`execution-modes.md` → Refusals and failures).
- **`Cost:` and `Second:` commit trailers** (H24, T29), beside
  `Implemented-by` and `Reviewed-by`.
- **Second opinion kept and tightened** (H25, T31): no longer a trial; the
  route's options pass unchanged (`thought_level: high`), the prompt forbids
  verdict words, a repair re-check or a test-, doc- or comment-only diff may
  skip it, and the `Second:` line goes in the phase report and the trailer.
- **Pull requests** (H26, T32): only the coordinator opens one, at a
  milestone, on a typed go-ahead or a standing exception.
- **Any adoption** (H27, T30): a version-free checklist at the top of
  `migration.md` (typed consent, full H5 profile, release pin).
- **Metrics** (T28, maintenance): `dw3-metrics.py` counts a Codex native
  sub-agent of a role at any depth (its ancestors found by thread id, even
  before the cutoff), a provider switch's handoff session when the handed-off
  thread is a role, and a task a role delegated as delivery, not `other` (on
  2026-12-10/11 data: other went from 256M to 0).
- 24 new and one rewritten regression scenarios; a 1.11.0 migration note.
- Fixes from Astra's first review: the owner still answers a lane's startup
  acknowledgement; one list of planner-bound events; a `NO ACTION` run keeps
  the H8 check; H25 "may skip"; `Second:` in the phase report; the metrics
  tool reads only the handed-off thread id, needs T3's task header for a
  delegated job, and resolves Codex ancestry in any scan order.
- Fixes from Neon's second opinion: a GREEN phase is never sent up; a
  `NO ACTION` run of the planner skips the change-first check, whoever sent
  it; the owner sends a `HUMAN NEEDED` line after a notice-started turn;
  H21 wording in `execution-modes.md` and `sessions.md`; `Second:` in both
  phase reports and the orchestrator's report step; the second consultant
  also passes options unchanged; `pl-verifier` forbids the verdict words;
  H26 also in owner `coordination.md` and `execution-modes.md`; the
  adoption checklist applies to work from another harness or edition and
  the role entry points send such work to it (A14: an upgrade within this
  edition reads only the version notes); the 1.11.0 migration note points
  to the rules instead of restating them.
- Fixes from Astra's second review: a brief with no release pin of this
  edition also sends a role to the adoption checklist; after a policy
  denial, only a route the human names runs, with the request unchanged and
  under that provider's own policy and only where host restrictions and
  existing grants allow it (DESIGN.md Refusals, H23; Astra's third review);
  the metrics
  tool reads a handoff only by its thread id and walks Codex ancestry to the
  root.

Claude sibling: checked `7758f66` (Claude 1.8.9), no commits since the
2026-12-11 review. Its open R51(b) (owner-managed orchestrators message only
their owner, only for decisions, blockers, phase results or handoffs) is the
idea H20 restates for both levels; its R63 compaction window needs a
per-thread setting T3 does not offer yet.

Codex sibling: checked `3f982a8` (Codex 1.8.5), no commits since the
2026-12-11 review; nothing in these areas.

## 1.10.0 — 2026-12-10

The human asked which processes could be code rather than agent bookkeeping,
and chose to try one script for the part that cost the most review rounds in
1.9.0: conformance ranges and the milestone gate (DESIGN.md H19, a trial).

- **`bin/pl-conformance`** (H19, ledger T23). `between` lists the lanes a
  between-milestone check covers, each with its commit and its range from
  the merge base, or says to skip the check; `--affected` and `--revision`
  list lanes a structural revision touched. `milestone` gives the milestone
  range from the last accepted milestone with all its lanes that HEAD
  contains (or the plan base) and says when the chunk review must read the
  combined code. `gate` says whether a milestone check of the current revision
  was made at the milestone's HEAD over every lane with no open blocker. It
  is read-only and offline, starts no agent, and checks no other acceptance
  criterion. The written rules stay binding; it applies them.
- **One record line per check, blocker change and accepted milestone**
  (`retained-planning.md` → Records and the milestone gate). The commissioner
  appends numbered `conformance-check:`, `blocker-update:` and
  `milestone-accepted:` lines, with full commit ids, to its records file: a
  plain-text `conformance-records.txt` beside its notes, holding only
  records, blank lines and `#` comments (A13: any other line stops the
  script);
  the coordinator and the role that accepts or merges copy the check line
  unchanged. The four gate sentences (owner, coordination, orchestrator,
  shared protocol) now point to that one section, and the brief, contract and
  rollover lines carry the record line.
- **Fallback.** A bad record is fixed, never worked around; when the script
  cannot run, the role applies the written rules and says so.
- 75 `run.sh` cases for the script; 18 new and three rewritten regression
  scenarios; a 1.10.0 migration note; README tools section.
- **First parallel review** (Verifier-dw3-1.10.0-1 Astra: 7 blockers, 3
  minor; Verifier-dw3-1.10.0-2 Neon: 2 blockers, 4 minor; overlapping on
  record parsing, the log living in a rewritten brief and the migration; all
  confirmed and fixed). Records name commit ids, never refs; the script never
  lazy-fetches in a partial clone; the last accepted milestone is the last
  recorded one; duplicate fields, lanes and empty or spaced names are
  rejected; only a line of its own is a record (a reason goes on the next
  line, saved output and prose are ignored); the gate also refuses while any
  check at that HEAD over a milestone lane has open blockers, reads the
  commissioner's notes rather than a brief, and prints the
  `milestone-accepted:` line the accepting role sends back; coinciding
  triggers are listed before either check is recorded; the migration writes
  the last check of every active lane; the gate sentences no longer require
  the script, and the script's output is kept as trial evidence.
- **Second parallel review** (Verifier-dw3-1.10.0-3 Astra: 6 blockers, 3
  minor, 1 simplicity; Verifier-dw3-1.10.0-4 Neon: 3 blockers, 3 minor, 1
  simplicity; overlapping on name validation, git errors and loose record
  parsing; all confirmed and fixed). Rather than patch re-recorded checks,
  checks are numbered and a blocker closes with a `blocker-update:` line, so
  closing an old blocker never moves a lane's last check. One `--log`; records
  need the full commit id exactly and exactly their fields; a record's fields
  must follow its prefix, so prose that starts with one is ignored, and any
  list or quote marker still counts; git errors exit 2 instead of giving an
  empty range; `between` drops the milestone's own lane-and-commit pairs
  itself (`--milestone-head`, `--milestone-lanes`) and checks `--start`
  lanes; migration writes every recorded check with its open blockers; every
  gate result is kept; the integration assignment and the planner's
  checkpoint carry the notes path.
- **Third parallel review** (Verifier-dw3-1.10.0-5 Astra: 4 blockers, 4
  minor; Verifier-dw3-1.10.0-6 Neon: 2 blockers, 4 minor, 1 simplicity;
  overlapping on clashing check ids, a repeated `--log`, error exit codes and
  migration timing; all confirmed and fixed). Check ids must run `C1`, `C2`…
  in append order and are given when a result is appended; records behind
  nested list and quote markers count; any line starting with a prefix is a
  record (a mistyped one exits 2) unless the prefix is in backticks; unknown
  keys, unfilled dates, a second `--log`, non-UTF-8 notes and a missing `git`
  exit 2; a ruled-out blocker lowers the open count by one; migration runs
  before the first listing or gate; tests no longer write to an inherited
  `LOG`.
- **Fourth parallel review** (Verifier-dw3-1.10.0-7 Astra: 3 blockers, 2
  minor; Verifier-dw3-1.10.0-8 Neon: 2 blockers, 4 minor; overlapping on
  repeated options, shallow clones, task-list markers and the append-only
  wording; all confirmed and fixed). Every single-value option given twice
  exits 2; `between` and `milestone` refuse a shallow clone; records in task
  lists and notes with a byte-order mark are read; empty option values are
  errors, not "none"; a rejected line is corrected in place with a note, valid
  lines stay append-only; each bad-record test asserts its own error so the
  id-sequence check cannot shadow it.
- **Fifth parallel review** (Verifier-dw3-1.10.0-9 Astra: 1 blocker, 1
  minor, confirmed and fixed; Verifier-dw3-1.10.0-10 Neon: pass). A name that
  is both a branch and a tag exits 2 instead of letting git pick the tag and
  give a false READY; a record wrapped in a double-backtick code span is read.
- **Sixth parallel review** (Verifier-dw3-1.10.0-11 Astra: 1 blocker, 1
  minor; Verifier-dw3-1.10.0-12 Neon: the same blocker and minor found
  independently; confirmed and fixed). Only backticks the record opened are stripped,
  and they must close with the same number, so stray backticks on a
  `blocker-update:` can no longer close a blocker and give a false READY; a
  full commit id is accepted when a branch shares its spelling.
- **Seventh parallel review** (Verifier-dw3-1.10.0-13 Astra: 2 blockers;
  Verifier-dw3-1.10.0-14 Neon: the same 2 blockers and 1 minor; all confirmed
  and fixed). A prefix followed by a backtick is a mention only
  inside a code span the line opened, so `conformance-check:` followed directly
  by a backtick with no opening one exits 2 instead of being skipped; backtick
  runs in the markers no longer add up to a span, only one run right before
  the prefix opens one; a mention closes the prefix with exactly the span's
  backticks; a backtick run inside a span that would close it early exits 2.
- **Eighth parallel review** (Verifier-dw3-1.10.0-15 Astra: 2 blockers, 1
  minor; Verifier-dw3-1.10.0-16 Neon: 1 blocker, 2 minor, 1 simplicity that
  proposed this very rule; all confirmed). A pasted diff line
  (`-blocker-update: id=C1 ...`), a tab in a task box and a prefix alone in
  backticks still slipped past the Markdown marker grammar. Rather than patch
  it again, records are now bare lines (DESIGN.md A13): no list, quote or code
  marker and no label before the prefix, and any other line where a prefix is
  followed by `id=` exits 2. Prose that names a record kind without `id=`
  (`**blocker-update:** was corrected`) is read past. Script output and gate
  results are reported with the result, not pasted into the notes. The
  marker, task-list and span cases became one table of lines that must exit 2.
- **Ninth review** (Verifier-dw3-1.10.0-17 Astra on 4d2dc2e: 2 blockers, 1
  minor; Verifier-dw3-1.10.0-18 Neon on 34b51f7: 3 blockers, 1 minor, the same
  ground plus capitalised prefixes and a lone carriage return; all confirmed,
  the stale docstring was already fixed). A bullet or
  label before a record whose first field is not `id=` still hid it, and a
  record quoted in a code fence cleared a blocker. A13 is tightened: records
  start in the first column; any other line naming a prefix (in any case)
  with a `key=` later in the line, or with only punctuation after it, exits
  2, as does a record-like line in or on a code fence; the notes split only on
  newlines, so a Unicode line separator or a lone carriage return no longer
  starts a record.
- **Tenth review** (Verifier-dw3-1.10.0-20 Neon: 2 blockers, 1 minor,
  confirmed). A colon outside bold or backticks (`**conformance-check**:`) or
  a missing colon hid a record, and an inline span of three backticks opened a
  phantom fence that could flip a later fenced example into a record. A line
  now looks like a record when it names a record kind in any form and holds
  an `=`, or holds `id=` or `blockers=` (which also catches a record wrapped
  after its prefix); a prefix with only punctuation after it is prose again;
  a backtick fence's info string holds no backtick, as in CommonMark; the
  rule reads the same in DESIGN.md, the docs and the script. Astra's tenth
  review (Verifier-dw3-1.10.0-19 on 7c95435: 2 blockers, 2 minor, confirmed)
  shared the colon case and found two more: a fence opened in a list item
  was missed, so its closer opened a phantom fence and a later fenced example
  cleared a blocker; and a no-break space after a closing marker closed the
  fence. Fences are now read twice, strictly and with list, quote or any
  indentation before the marker; a record-like line that either reading puts
  in a fence stops the script, and only spaces or tabs may follow a closer.
  The README names python3 as a dependency.
- **Eleventh review** (Verifier-dw3-1.10.0-21 Astra on e896aa6: 1 blocker, 3
  minor, confirmed). Both fence readings still missed that leaving a list
  item ends its fence, so a fenced example cleared a blocker; a record in an
  HTML comment counted too. The human chose (H19, 2026-12-11) to keep the
  records in a file of their own instead of the notes. The script no longer
  reads Markdown: each line of the records file is a record, a blank line or
  a `#` comment, and any other line exits 2. The bare-line, fence and
  look-alike rules and their tests are replaced by that one rule; the counts
  above are corrected.
- **Twelfth review** (Verifier-dw3-1.10.0-23 Astra on c86b54f: 1 blocker, 2
  minor; Verifier-dw3-1.10.0-24 Neon: PASS; confirmed). A relative `--log`
  could read an older copy of the records file and give READY. `--log` must
  now be the absolute path the commissioner sends (its own brief slot, apart
  from the simplicity list), and the first output line names the file read,
  for the evidence. A carriage return inside a line now exits 2, so a comment
  cannot hide a record; A13 counts eleven rounds.

Claude sibling: checked `bca271d` (Claude 1.8.9), no commits since the 1.9.0
check. Its conformance check is worked out by hand and it ships no script for
it; nothing to restate.

Codex sibling: checked `9947be8` (Codex 1.8.5), no commits since the 1.9.0
check. It has no conformance check; nothing to restate.

## 1.9.0 — 2026-12-10

The human asked for a simplicity checkpoint (DESIGN.md H17): ponytail was an
instruction to the planning worker and the implementer, and no review checked
it.

- **The phase verifier checks simplicity** (H17, ledger T21). `pl-verifier`
  and the verification prompt read the diff with the ponytail-review lens
  (the skill where installed, otherwise its four targets: reinvented standard
  library, unneeded dependency, speculative abstraction, unused flexibility)
  and report each as a nonblocking `simplicity:` finding with what to cut. It
  blocks only when the excess breaks a stated criterion, ruling, invariant or
  requirement. A review with only nonblocking findings and enough evidence is
  a `PASS`, so it is no red under H13 and starts no repair round; the
  orchestrator records the findings in its brief (`delegated-jobs.md` → Finding and repair
  scope).
- **The conformance check has a simplicity pass** (H17). Step 6 of the
  conformance prompt looks for over-engineering across the range, says which
  open simplicity items still stand and skips accepted ones, and returns a
  `SIMPLICITY:` section that never changes the verdict. At a milestone the
  planner (or the coordinator without one) schedules a cleanup slice or
  records each item as accepted; this never holds the milestone
  (`retained-planning.md` → Architecture reference and conformance).
- **No new gating job or model** (A12). Both checks run inside the reviews
  already in the loop, on their H3 and chunk-review routes.
- **Neon second opinion and second consultant, a trial** (H18, the human's
  decision after the parallel re-checks below). Optional profile rows
  `verifier.second` and `consultants.second` (recommended: Antigravity
  `gemini-4-neon` / `thought_level` high in `default`, `codex-planner` and
  `claude-led`). The second opinion runs beside each phase review and
  conformance check for simplicity and drift only, returns no verdict, and
  clears or holds nothing; a breach only it reports acts once the gating
  reviewer or the commissioner's spot-check confirms it. The second consultant
  gets each deep or outside-view question, the root-cause consult included,
  in parallel. A failure gets one retry, then is skipped. Each round records
  a `Second:` line for the twice-weekly review, which recommends after 20
  rounds. "No dual review" and "Gemini is not a review route" still hold for
  gating; `pl-verifier` gains a second-opinion mode; `check-profiles.py`
  requires both rows to be complete read-only routes (`run.sh` cases).
- 50 regression scenarios; a 1.9.0 migration note; README Ponytail section.
- **Codex review (Verifier-dw3-1.9.0-1, Astra / high): 5 blockers, 1 minor,
  all fixed.** The simplicity pass also runs without an architecture
  reference; the verifier's standing conformance output has `SIMPLICITY`;
  open items stay in the commissioner's notes until a milestone disposes of
  them, also when it reuses a check; the commissioner collects each lane's
  findings through the owner index; a live caller does not make an
  over-engineering blocker (it needs a broken rule); an `INCONCLUSIVE` keeps
  its verdict and counts.
- **Parallel re-check, a trial of Neon** (the human's request). Codex
  (Verifier-dw3-1.9.0-2, Astra / high: 2 blockers, 1 minor) and Antigravity
  (Verifier-dw3-1.9.0-3, Gemini 4 Neon / high: 1 blocker, 4 minor) reviewed
  the same commit with the same brief; all findings confirmed and fixed. An
  open simplicity item is tied to its lane and closed only by a check covering
  that lane (`not in range` otherwise); an adjudicator upholds an
  over-engineering blocker only with a named breach; a missing reference
  returns `NO REFERENCE`; the owner's brief, the rollover prompt and the
  planner's and owner's carry lists keep the simplicity list's path (open and
  accepted); the commissioner sends the path and the coordinator records it;
  open simplicity items never hold an owner's acceptance or merge. The
  comparison is in the maintenance ledger (T22).
- **Second parallel re-check** (Verifier-dw3-1.9.0-4 Astra: 1 blocker, 1
  minor; Verifier-dw3-1.9.0-5 Neon: 1 blocker, 3 minor; all confirmed and
  fixed). The conformance brief names the lanes in range, and an open item is
  in range when its lane is listed and HEAD contains its commit seen (also
  when that commit predates the range); a milestone disposes only of items it
  contains; `NO REFERENCE` is reported like `CONFORMS` and defined in the
  verifier's contract; two scenarios match the repaired fields.
- **Third parallel re-check** (Verifier-dw3-1.9.0-6 Astra: 5 blockers, 3
  minor; Verifier-dw3-1.9.0-7 Neon: 1 blocker, 7 minor; all confirmed and
  fixed). A check is reused only when it listed every lane the milestone
  includes; a second job retries only on an execution error (a denial or
  cancellation is skipped at once) and never escalates; results are sorted by
  job first, so a second opinion never becomes a verdict or a red; only a
  breach goes to the gating reviewer, `at risk` is recorded; the owner, the
  planner's outside view and the root-cause consult use the second
  consultant; A11 covers it; the profile check rejects incomplete second
  rows; evaluation lines share one prefix and live in
  the commissioner's notes; the migration asks for Antigravity consent; the
  second-opinion prompt carries its own output block.
- **Fourth parallel re-check** (Verifier-dw3-1.9.0-8 Astra: 2 blockers, 2
  minor; Verifier-dw3-1.9.0-9 Neon: `PASS` with 3 minor, missing both
  blockers; all confirmed and fixed). A check is reused only for the same
  HEAD and every lane; otherwise each lane is checked from the last commit a
  check listing it covered, so a lane added at a checked HEAD gets its whole
  range; the check's lanes go into the notes; a migration scenario for
  Antigravity consent; the profile check rejects a `null` second row; the
  second-consultant line has one complete format and the refusal rule.
- **Fifth parallel re-check** (Verifier-dw3-1.9.0-10 Astra: 2 blockers, 1
  minor; Verifier-dw3-1.9.0-11 Neon: `PASS` with 3 minor, one of them Astra's
  first blocker rated minor; all confirmed and fixed). The second opinion gets
  the conformance check's per-lane ranges; accepting or merging a milestone
  needs a chunk review that covers HEAD and listed every lane it includes,
  and briefs and the rollover prompt carry the checked lanes; the root-cause
  scenario covers a refused second consultant.
- **Sixth parallel re-check** (Verifier-dw3-1.9.0-12 Astra: 1 new blocker, 1
  minor; Verifier-dw3-1.9.0-13 Neon: `PASS` with 3 minor, missing the
  blocker; all confirmed and fixed). Three rounds of lane-range edge cases
  pointed at an over-built rule, so it is simpler now: a **milestone check**
  always reviews the whole milestone (every lane together, from the previous
  accepted milestone or the plan's base to HEAD), and only an earlier
  milestone check of the same HEAD and lanes can stand in for it; checks
  between milestones keep a per-lane range and never gate.
- **Seventh parallel re-check** (Verifier-dw3-1.9.0-14 Astra: 2 blockers, 1
  minor; Verifier-dw3-1.9.0-15 Neon: 2 blockers, 2 minor; all confirmed and
  fixed). A milestone check starts at the last accepted milestone that
  included all its lanes; each check records its kind (`milestone` or
  `between`) in notes, briefs and the rollover prompt; a between-milestone
  check leaves out lanes already checked at HEAD; a stale scenario that let a
  ten-commit check stand in for a milestone check is rewritten; an open
  chunk blocker holds a merge as well as acceptance.
- **Eighth parallel re-check** (Verifier-dw3-1.9.0-16 Astra: 1 blocker, 1
  minor; Verifier-dw3-1.9.0-17 Neon: 1 new blocker, 2 minor; different
  blockers, all confirmed and fixed). Every range starts at the merge base of
  its starting commit and HEAD; a milestone check of the same HEAD that listed
  all the lanes (and maybe more) stands in for a smaller milestone; the
  conformance prompt names only lanes not yet checked at HEAD; two scenarios
  carry the check's kind.
- **Ninth parallel re-check** (Verifier-dw3-1.9.0-18 Astra: 1 new blocker;
  Verifier-dw3-1.9.0-19b Neon, retried once after a network error: 1 new
  blocker, 1 minor; different blockers, all confirmed and fixed). Each check
  records the reference and plan revision it assessed; a structural revision
  always reassesses its changed invariants at HEAD, and only a check of the
  current revision can stand in. A lane is left out when its range is empty
  (its merge base is HEAD), and a milestone check whose HEAD contains this
  HEAD can stand in.
- **Tenth parallel re-check** (Verifier-dw3-1.9.0-20 Astra: 2 blockers, 1
  minor; Verifier-dw3-1.9.0-21 Neon: 3 blockers, 2 minor; overlapping, all
  confirmed and fixed). A stand-in must have recorded the same commit for
  every lane, the current reference and plan revision and no open blocker (a
  check of a later merge no longer clears an earlier commit); a milestone
  range starts at an accepted milestone HEAD contains. After a structural or
  new-path revision, and for a milestone with no stand-in, lanes with empty
  ranges are listed with their commits for the reviewer to read whole. The
  milestone gates require a check of the current revision; records and result
  delivery carry each lane's commit and the revision.
- **Eleventh parallel re-check** (Verifier-dw3-1.9.0-22 Astra: 1 blocker, 1
  new blocker, 1 minor; Verifier-dw3-1.9.0-23 Neon: 3 blockers, 3 minor;
  overlapping, all confirmed). The range rules were simplified rather than
  patched again: a check judges the code at each listed lane's commit against
  the current reference and plan, and a range only shows where it changed; a
  revision lists every lane it affects, moved or not; every milestone runs its
  own check (no stand-ins), and an empty milestone range has the chunk review
  read the combined code; simplicity items are judged at their lane's commit.
- **Twelfth parallel re-check** (Verifier-dw3-1.9.0-24 Astra: 2 new blockers,
  2 minor; Verifier-dw3-1.9.0-25 Neon: 1 blocker, 4 minor; all confirmed and
  fixed). Triggers coalesce only when one check lists every lane they need; a
  milestone check records the milestone it was made for, and the gates
  require this milestone's own check; multi-lane reviews write locations as
  `<lane>@<commit>:file:line`; an empty range picks the reviewer by the listed
  code's author; second-opinion wording says conformance check, not range.
- **Thirteenth parallel re-check** (Verifier-dw3-1.9.0-26 Astra: 1 blocker, 1
  minor; Verifier-dw3-1.9.0-27 Neon: PASS, 2 minor; all confirmed and fixed).
  Coalescing compares each lane with its commit, not the lane name alone; the
  general reviewer rule names the listed code's author for an empty range,
  with a scenario; the verifier's open-item sentence reads in order.
- **Fourteenth parallel re-check** (Verifier-dw3-1.9.0-28 Astra: PASS, 2
  minor; Verifier-dw3-1.9.0-29 Neon: PASS, 3 minor; fixed). The reviewer
  summaries in the shared protocol's routing table, the standalone launch
  template and the profiles README name the larger-share and empty-range
  rules; a scenario shows that an integration commit containing a lane's tip
  does not cover that tip.

Claude sibling: checked `bca271d` (Claude 1.8.9), no commits since the 1.8.0
check. It instructs ponytail in its planner and implementer and has no
simplicity review; nothing to restate. Its "no dual review" and "Gemini is not
a review route" rules are unchanged; H18 departs from them only as a
non-gating trial, noted in the sync log.

Codex sibling: checked `9947be8` (Codex 1.8.5), no commits since the 1.8.0
check. No ponytail or simplicity review rule and no second-reviewer route;
nothing to restate.

## 1.8.0 — 2026-12-10

From review 2026-12-10 and the sibling releases of the same day (Claude
1.8.9, Codex 1.8.5); the human's decision of 2026-12-10 (DESIGN.md H13–H16).

- **The root-cause consult is due by count** (H13, ledger T12). It used to
  need two blocked full reviews in a row with a new kind of blocker, a
  judgement both siblings found rarely fired. Now: the phase's second red
  review in a row (`BLOCKED` or `INCONCLUSIVE` on substance; full reviews,
  repair re-checks and design reviews alike, one count per round). A failed
  or refused job adds nothing; only a `PASS` that clears the phase resets
  the count. The phase brief keeps `Reds in a row: <n>`. After the consult,
  two more reds go to the human; the consult resets no repair limit
  (`delegated-jobs.md` → Root-cause consult; owner `contracts.md`,
  `shared-protocol.md` → Consultation).
- **One role per thread** (H14, T19). A start prompt or handover entry never
  names two roles for one thread; a thread started by one takes the role
  named first and has the other launched by its usual launcher
  (`shared-protocol.md` → Handover readiness; planner and owner `SKILL.md`).
- **Exceptions travel with restrictions** (H15, T20). A brief, launch prompt,
  handover entry or Standing delivery practice that quotes an action reserved
  for the human carries its verified standing exceptions beside it, with
  receipts; a successor checks the sources before asking again.
- **Shorter `Cost:` line** (H16, T17): wall time, dominant step, and
  `quota=` only where a reading exists. The review tally is gone; the review
  counts rounds from job titles and verdict files.
- **Planner wording** (T16): a `HUMAN NEEDED` question is answered in the
  linked thread "because an answer typed here does not reach the asking
  thread", instead of calling such an answer invalid.
- 18 regression scenarios added or rewritten; a 1.8.0 migration note.
- Maintenance (T15): `dw3-metrics.py` scans `~/.codex/archived_sessions`
  (round 4's Codex jobs were missing), counts only tokens inside the window,
  sorts transcripts into `role`, `worker` and `other` (a subagent follows its
  parent session), skips Codex's own approval reviewer, survives an unreadable
  parent, and reports totals per kind; its self-test, run from
  `tests/run.sh`, grows to 25 checks.
- **Codex review (Verifier-dw3-1.8.0-1, Astra / high): 9 blockers, 3 minor,
  all fixed.** A second red raised by a `Confirms: sol` re-check or a repair
  round now waits for the consult before its repair; adoption rebuilds the
  count and holds a phase already at two; the planner leaves a managed
  orchestrator to the owner; the H15 scenario uses a real commit grant (an
  autopilot envelope), not a reviewer choice; the asking role's approval is a
  verified typed reply, not one valid only in its own thread (H4); the
  one-role paragraph is rewritten as T3 steps; the `Cost:` line keeps only
  H16's fields; the metrics tool resolves a subagent's parent before
  filtering, caches an unreadable parent, reads worker briefs before the
  release pin and counts UI reviews as reviews; the self-test fails when any
  of these is removed.
- **Codex re-check (Verifier-dw3-1.8.0-2, Astra / high): 6 blockers, 3
  minor, all fixed.** An Opus `Confirms: sol` red waits for the consult too,
  and a limited confirmation's red follows the phase's actual count (consult
  or human); the one-role rule names each role's launcher, so an owner
  named first launches its managed orchestrator, and a live orchestrator
  keeps its role instead of being duplicated; H15 receipts may carry thread
  and item ids in durable text; the `Cost:` example and the review's title
  index (verifier and design-reviewer jobs) match H13 and H16; the metrics
  tool reads job names (a conformance reviewer is a review), checks a review
  header before the pin, leaves an unstated job unknown, and its
  unreadable-parent test no longer depends on file permissions.
- **Second Codex re-check (Verifier-dw3-1.8.0-3, Astra / high): 2 blockers,
  3 minor, all fixed.** A planner named first with a managed orchestrator
  second asks the owner to launch it (launching the owner when none runs);
  only an unreachable launcher sends the gap to the human. The metrics tool
  takes a job name only from "You are <Job>-…", so another job named in a
  brief or a human's question decides nothing; `pl-handover-check` says to
  keep H15 receipts; the maintenance guide lists every `job` value.
- **Third Codex re-check (Verifier-dw3-1.8.0-4, Astra / high): 1 blocker, 1
  minor, both fixed.** A job counts only when the brief opens with it (after
  T3's optional sub-agent line), so a quoted "You are Verifier-…" decides
  nothing; `tests/run.sh` checks the handover note's H15 receipt hint.

Claude sibling: checked `bca271d` (Claude 1.8.9). Restated its one role per
agent (R48) and count-based consult (1.8.8, R58/R61), its tally removal
(1.8.7, R59) and window tokens (R49); its owner compaction-window trial uses
a Claude Code setting T3 does not expose, so it is not adopted.
Codex sibling: checked `9947be8` (Codex 1.8.5). Restated its repeated review
stop details (once per round, transport failures excluded, design reviews
counted), one retained role per chat and standing exceptions beside quoted
limits; its refusal-fallback scope was already covered.

## 1.7.0 — 2026-12-09

From the human's decision of 2026-12-09 (DESIGN.md H12).

- **The setup follows the planner.** The human starts the planner on Opus
  5.5 or on Sol, and the rest mirrors: the owner shares the planner's
  provider, the orchestrator takes the other one, workers follow the
  orchestrator (H10), the consultant sits opposite the planner (H11), and
  reviewers follow the code's author, so they land on the planner's side.
- **New `codex-planner` profile**, the mirror of `default`: Sol / high plans
  and owns, Opus 5.5 / high orchestrates, Claude implements (Opus / Sonnet /
  Haiku 5.5), Codex reviews (Sol, Astra), Terra (`gpt-6.1-terra`) / max reviews UI (the human's
  choice: strong at UI review and browser handling), Sol / high
  does bounded planning, and Fable 5.2 / high consults. The planner
  recommends it when it runs on Codex, `default` when it runs on Claude,
  and no profile on any other provider.
- The planning worker and UI reviewer are now named as the profile's routes
  (planner's side) in the role table, consultation list and startup shape.
  A11 is narrowed to the split planner and owner case.
- `check-profiles.py` checks `codex-planner` and, for `default` and
  `codex-planner`, that the orchestrator is not on the planner's provider
  (new `run.sh` case). Two regression scenarios; a 1.7.0 migration note.
- **Codex review (Verifier-dw3-1.7.0-1, Astra / high): 3 blockers, 1 minor,
  all fixed.** The profile guide recommends by the planner's provider; the
  standalone planning rule and startup shape use the `planning_worker` row;
  the H12 check asserts each mirror profile's direction (planner,
  orchestrator), with a case for a copy of `default` shipped as
  `codex-planner`; the consultation text no longer says every Codex profile
  consults Astra.

Claude sibling: checked `9176cdd` (Claude 1.8.8); the two commits since
`5f1028a` are ledger-only. Its roles all run on Claude; nothing to adapt.
Codex sibling: checked `d315af5` (Codex 1.8.4), no new commits. Its roles
all run on Codex; nothing to adapt.

## 1.6.0 — 2026-12-09

From the human's decision of 2026-12-09 (DESIGN.md H10, A9).

- **Workers follow their orchestrator's provider.** Every implementer row,
  fallback included, runs on the orchestrator's provider: Codex workers under
  a Codex orchestrator, Claude workers under a Claude one. The human may still
  name another provider in the H5 answer. `tests/check-profiles.py` enforces
  it for the shipped profiles (new `run.sh` case).
- **New recommended setup (`default`).** Planner and owner on Claude Opus 5.5
  / high, orchestrator on Codex `gpt-6.2-sol` / high, implementers Sol / high
  for strong work and Luna (`gpt-6-luna`) / max for routine and basic work,
  as the Codex edition uses it, with Astra / high as fallback. Reviewers are unchanged: Codex-written
  work goes to Opus 5.5 (ordinary) and Fable 5.2 (high-impact, repairs,
  design reviews, chunk reviews). The 1.5 default is kept as `claude-led`.
- **The consultant comes from the other side (DESIGN.md H11).** Deep
  consults (the root-cause consult included) and outside views run on the
  provider other than the planner and owner's: Codex Astra / high when they
  run on Claude, as in `default` and `claude-led`, where Claude reviews the
  Codex-written code; Claude Fable 5.2 / high when they run on Codex. Its
  fallback stays on that provider (Astra → Sol, Fable → Opus).
  `tests/check-profiles.py` enforces it (new `run.sh` case).
- **`Confirms: sol` on Codex-written work** runs on Opus, the author's
  ordinary reviewer, never on the Sol `confirm` row (profiles/README.md,
  delegated-jobs.md).
- **Codex review (Verifier-dw3-1.6.0-1, Astra / high): 5 blockers, 1 minor,
  all fixed.** `cost-tiered` gets the Astra consultant rows; the owner
  contract, standalone planning rule, `pl-planner` description and outage
  rule use the consultant rows with both fallback pairs; the planner
  recommends the owner on its own provider and asks for the consultant when
  planner and owner are split (DESIGN.md A11); reviewer text follows the
  author, not the orchestrator; `check-profiles.py` checks shipped profiles
  for completeness, A11, H10 and the H11 model, and skips those checks for
  custom profiles (six `run.sh` cases).
- **Codex re-check (Verifier-dw3-1.6.0-2): 3 blockers, 1 minor, all fixed.**
  The `pl-implementer` and `pl-planner` descriptions had an unquoted `: `
  that broke their YAML frontmatter; `run.sh` now checks agent and skill
  frontmatter (with a self-test). The profile check also requires complete
  routes, the reviewer groups each profile needs, and `high` under the
  provider's own effort key (three more cases). The retained planner's
  challenge uses `consultants.outside_view`; two wording fixes.
- **Codex re-check (Verifier-dw3-1.6.0-3): 2 blockers in the test scripts,
  1 minor, all fixed.** Reviewer routes must be complete routes; the
  frontmatter check also reads a plain value's continuation lines (four
  more cases).
- Planner SKILL.md recommendation, role table, implementation routing,
  startup shape, consultation choice, README; ten regression scenarios; a
  1.6.0 migration note (existing snapshots keep their rows).

Claude sibling: checked `5f1028a` (Claude 1.8.8). Its orchestrator always
runs on Claude with Claude subagents, so workers already share the
orchestrator's provider; no implementer-routing change to adapt. Its 1.8.7
and 1.8.8 consult and compaction changes stay open as T12.
Codex sibling: checked `d315af5` (Codex 1.8.4), no new commits. Its
orchestrator uses Codex workers, the same rule as H10; nothing to adapt.

## 1.5.1 — 2026-12-09

From the round-4 smoke test (`dw3-smoke`, roadmap `11c58c1`).

- **No duplicate events.** A role sends a line its launcher acts on only from
  a turn a child's notice started; a message-started turn's own notice
  carries it. Sending from both made the planner handle about 7 of 16 turns
  twice. Repeats and late, older notices are `NO ACTION`; the planner shows
  each `HUMAN NEEDED` line once (sessions.md, owner coordination, rollover,
  DESIGN.md H7 and mechanics table).
- **One startup question allowed.** The planner may ask the role models and
  the bounded agreement as one plain question; the typed reply answers both.
- **Native subagents may not block.** A native subagent asked for the
  foreground may run in the background; end the turn and resume on its
  notification (backends.md).
- Scenarios; migration note.

Claude sibling: not consulted; T3 event delivery only (sync log unchanged).
Codex sibling: not consulted; same reason (sync log unchanged).

## 1.5.0 — 2026-12-08

From the first review (2026-12-07) and the human's decisions on it.

- **A parent reacts to a failed child (DESIGN.md H8).** In round 3 a network
  error failed Owner-dw3r3-g1's turn; T3 sent no notice, and the delivery
  stalled 6 h until the human typed `go on`. Before ending a turn that waits on
  a T3 child, a role now looks for its failed children with one
  `t3_thread_list` (`statuses: ["failed"]`), retries a transient error once
  with `go on`, and otherwise passes a `HUMAN NEEDED` line up. It acts only
  on children that still hold a live job, records the retry first (one per
  job), inspects the workspace before retrying a writing child, and
  uses only an already-recorded fallback (such as the reviewer fallback). A
  failed thread further down is reported to its own parent (`FAILED CHILD`).
  Replies name the
  thread being waited on (sessions.md "A failed child", planner SKILL.md,
  coordination.md, delegated-jobs.md; backstop prompt names failed children).
- **No `Upgrade:` line (DESIGN.md H9).** Neither edition's roles wrote it, so
  the line and the owner's send-back check are gone; repairs keep the phase's
  tier (phase-capability.md, agent-prompts.md, review-policy.md).
- T3's agent tree now shows every level (the human, 2026-12-08); H7 text
  updated, behaviour unchanged.
- **T2 re-check of `be26836`** (Codex Sol, 2026-12-08): five fixes made
  consistent. Phase-file hashing survives file names that start with `-`
  (backends.md). A successor whose acknowledgement names a pending human gate
  gets no `CONTINUE` (planner SKILL.md). Rollover prompt: `pwd -P` for non-Git
  lanes (context-rollover.md). The planner writes nothing before its claim
  (SKILL.md step on the H5 answers). `pl-planner` answers the Consultation tag
  in the consultation format (agents/pl-planner.md). The `claude-only`
  same-provider adjudication is recorded as author default A10 in DESIGN.md
  (rule 11 was silent on it).
- Codex Sol review of this release (Verifier-dw3-1.5.0-1): five blockers and
  three minor findings fixed, including the shared rollover step's `CONTINUE`
  and the startup template's adjudication line (A10); the metrics tool skips
  sessions working in this repository.
- Twelve new regression scenarios, two rewritten, one removed; migration note.

Claude sibling: checked `b931b1d` (Claude 1.8.7). No failed-child rule there
(its harness wakes on session ends); its 1.8.7 keeps the `Upgrade:` clause.
Its no-compaction-limit, count-based consult and no-review-tally changes are
candidates for a later release (ledger T12).
Codex sibling: checked `d315af5` (Codex 1.8.4), no new commits; nothing on
failed child runs or upgrade reasons beyond what 1.0.0 restated.

## 1.4.1 — 2026-12-03

- **Recovery rebinds running roles.** A planner taking over after a human stop
  tells each role that keeps running that it is the current planner, so their
  lines reach it instead of the stopped thread (retained-planning.md).
- The owner sends every planner-bound event with `t3_thread_send`, never
  relying on its notices (coordination.md; follows 1.4.0).
- Scenario.

Claude sibling: not consulted; T3 recovery only (sync log unchanged).
Codex sibling: not consulted; same reason (sync log unchanged).

## 1.4.0 — 2026-12-03

From the round-2 smoke test (`dw3-smoke`, roadmap complete at `2b39eb1`).

- **Launcher lines are sent, not only left for notices.** T3 sends a child's
  completion notice only for a turn a message started; a turn started by the
  child's own worker's notice ends silently. In round 2 that hid both commit
  questions (`HUMAN NEEDED`) from the owner and the planner, and stalled the
  owner's after-A1 planner checkpoint. Every line a launcher acts on
  (`HUMAN NEEDED`, `DECISION NEEDED`, `BLOCKED`, `PHASE GREEN`,
  `WAITING_OWNER`, `HANDOFF_DUE`, `CONFORMANCE DUE`, `PLAN COMPLETE`, planner
  checkpoints) now also goes to the launcher with `t3_thread_send`
  (sessions.md, DESIGN.md H7 and mechanics table).
- **Commit trailers name the real author.** `Implemented-by:` and
  `Reviewed-by:` trailers; a harness `Co-Authored-By` trailer names only the
  committing thread (A1 `00edf1d`, Codex-written, carried only a Claude
  trailer).
- Scenarios; migration note.

Claude sibling: not consulted; T3 notice behaviour only (sync log unchanged).
Codex sibling: not consulted; same reason (sync log unchanged).

## 1.3.1 — 2026-12-03

- **Worker threads named for their job.** Workers started by any role
  (implementers, verifiers, consultants, planning editors, researchers) are
  titled `<Job>-<key>[-<phase>]-<n>` (for example `Verifier-auth-P3-1`,
  `Consultant-roadmap-1`) instead of starting with the launching role's name,
  so they are not mistaken for role threads (DESIGN.md A8, sessions.md Names).
  `clientRequestId` adds the launcher's generation.
- Scenario; migration note.

Claude sibling: not consulted; T3 thread titles only (sync log unchanged).
Codex sibling: not consulted; same reason (sync log unchanged).

## 1.3.0 — 2026-12-03

- **Questions reach the human's thread (DESIGN.md H7).** T3's Agents panel
  shows one level of subagents, and T3 marks a parent thread only for a
  subagent's approval, so a question asked two levels down was easy to miss.
  Each question for the human now also travels up the launch chain as one line,
  `HUMAN NEEDED: <name>: <question> → <link>`. The asking role (or, for a
  question-tool question, its launcher) writes the line. Each launcher copies
  it to the top of its turn so completion notices carry it up, or sends it with
  `t3_thread_send` when its launcher was replaced. The planner shows it first
  in its reply. It is passed once per question and carries no authority: the
  human still answers in the asking thread (sessions.md, "Human questions out
  of view").
- Five scenarios added and one updated; migration note.

Claude sibling: `16017f8` (1.8.6) read; it changes approval quoting, Sol
confirmations and the Upgrade clause, none of which touch how questions reach
the human. Not applicable.
Codex sibling: no commits since `d315af5`; no rule about surfacing a deep
question. Not applicable.

## 1.2.0 — 2026-12-03

From the 1.1.0 smoke test (`dw3-smoke`, plan complete at `cc80d3a`).

- **Two providers are enough (DESIGN.md H6).** `degraded-independent-verification`
  now applies only when one provider both wrote and reviewed the work, or the
  author is unconfirmed. Mixed Claude and Codex work, and chunk reviews of
  ranges built and reviewed across both, are `cross-provider`; a mixed
  candidate or range takes the reviewer row of the author with the larger
  share of the changed lines. No third provider is needed.
- **Approvals need a typed reply.** T3 stores question-tool answers without
  human provenance, so they never counted and cost an extra round. Approvals
  and grants are now asked as a plain question; question tools stay for
  choices that grant nothing, such as models.
- **Re-establishment after a human stop.** A new planner thread confirms the
  stopped roles, asks for the grants again, reuses the role profile and has
  the new orchestrator adopt staged work with one fresh review
  (retained-planning.md).
- **`python3 -B`** in implementer and verifier prompts and the orchestrator's
  test runs.
- Scenarios for each change; migration note.

Claude sibling: not consulted; the findings came from this edition's smoke
test (sync log unchanged at `7c81677`).
Codex sibling: not consulted; same reason (sync log unchanged at `d315af5`).

## 1.1.0 — 2026-12-03

- **Renamed role skills.** `t3-roadmap-planner`, `t3-delivery-owner` and
  `t3-implementation-orchestrator`, so the T3 edition installs beside the
  native Claude and Codex delivery workflows without shadowing their names.
  Descriptions start with "T3 Code only."
- **T3-only guard.** Each role skill calls `orchestrator_capabilities` before
  any other step and, outside T3, stops with a pointer to the native skill.
  The manual-handoff fallback now covers only a running role that loses
  `delegate_task` (sessions.md, "Without session tools").
- Scenarios for both cases; migration note.

Claude sibling: not consulted; rename and guard are T3-edition packaging only
(sync log unchanged at `7c81677`).
Codex sibling: not consulted; same reason (sync log unchanged at `d315af5`).

## 1.0.0 — 2026-12-03

First release of the T3 Code edition. Lineage: the base text is the Claude
delivery-workflow 1.8.5 (`crawlon/claude-skills` at `7c81677`); ideas from the
Codex edition 1.8.4 (`crawlon/delivery-owner` at `d315af5`) are restated in
this repository's own words. Earlier history lives in those repositories.

- **Roles as T3 threads.** The planner, optional owner and orchestrator run as
  T3 threads started with `delegate_task` on any provider T3 offers. Completion
  notices replace polling; `t3_thread_send` carries decisions and handoffs.
- **One plugin, two hosts.** Claude and Codex manifests load the same skills;
  Codex skills run only when named.
- **Reviewer outside the author.** Each phase is reviewed by a provider other
  than the one that wrote it: Codex `gpt-6.2-sol` / `gpt-6.2-astra` for
  Claude-written work, Claude Opus 5.5 / Fable 5.2 for Codex-written work.
  Mixed or unconfirmed authorship without an outside provider is labelled
  `degraded-independent-verification` and never clears high-impact work.
- **Models chosen at read-in.** The planner asks which models each role uses,
  offering only models T3 lists; profiles are the recommended answers.
- **Profiles as T3 routes.** Each route names a T3 provider, model, options,
  worker template and read-only flag.
- **Provider-neutral workers.** `agents/*.md` remain Claude subagents and
  double as prompt contracts for workers on other providers. UI review uses
  T3 preview tools.
- **Approvals verified at their source.** A human approval counts in any
  workflow thread once the acting role reads it there.
- **Removed:** the CLI bridges and helpers `pl-codex`, `pl-agy`, `pl-cursor`,
  `pl-opencode`, `pl-status` and `pl-doctor`, and the Claude desktop session
  mechanics. `pl-handover-check` stays, git-only, and recognizes T3 thread ids.

Codex sibling: checked `d315af5` (Codex 1.8.4); its ideas listed in
`DESIGN.md` are restated here, none of its text is copied.
