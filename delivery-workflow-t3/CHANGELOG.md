# Changelog

## 1.8.5 — 2026-12-02

From the 2026-12-02 review (CT-259): S4-7 ran 12 implementer rounds and 3
revisions over about 33 hours; three Astra reviews failed with 2, 5 and 7
blockers, each time new kinds. A read-only Fable consult, asked for by the
human, found the root cause; a later consult took about 10 minutes and 238k
tokens, under 0.1% of what the repair rounds cost.

- **Root-cause consult.** When a phase's second full review in a row is
  blocked with new kinds of confirmed blocker, repairs stop. The orchestrator
  commissions one read-only Fable `pl-planner` consult on the root cause
  before the next repair or revision. The skills keep technical diagnosis
  with execution, so the orchestrator commissions it, not the planner. A plan
  or approach change it proposes goes to the planner, through the owner when
  managed. A second failure of that kind after the consult goes to the human.
  `Confirms: sol` re-checks and narrowed repair re-checks don't count.
- Five regression scenarios and a 1.8.5 migration note. Reviewed by Fable:
  blocked once on two points (who commissions; overlap with `Confirms: sol`
  and reach), both fixed.

Codex sibling: checked `a22edc6` (Codex 1.8.3, unchanged since 11-25). It has
no stop-and-consult rule for reviews that keep finding new kinds of blocker;
this release is our own.

## 1.8.4 — 2026-11-30

From the 2026-11-30 review (A-team, CT-259): the A-team Owner made 815 commits
in 3.5 days, one per ruling; the CT-259 human ruled twice to move repair
checks from Astra to Sol; the review tally was written two ways; two lane
launches needed a typed go-ahead because a card cannot name a folder. Plus an
optional Gemini transport, tested and replayed before release.

Changes:
- **The owner batches minor rulings.** A concurrence, recorded planner answer,
  route clarification or lean goes into the snapshot and the lane's message,
  not the assignment file, with no commit of its own. An assignment change is a
  revision, committed before the orchestrator adopts it, at most one commit per
  turn.
- **`Confirms: sol` (human only).** A Standing delivery practice line
  `Confirms: sol (human, <date>)` moves a re-check that only confirms named
  fixes from an Astra round to Sol, when the repair changes no approach or
  contract. Without the line, 1.8.3's same-tier rule holds. The early
  efficiency trigger now names a third Astra round.
- **Review tally** `blockers=` is raised/upheld/rejected summed over all rounds.
- **Cards and folders.** A card opens only in the launcher's folder or a new
  worktree, so a refused start for a lane in another folder asks the human for
  a typed `Launch <name>` instead of offering a card.
- **`pl-agy` (optional).** A wrapper for the Antigravity CLI with the
  `pl-codex` contract (`plan`/`ask` only): Default mode with `--sandbox` and a
  session-only command rule (workspace and home read-only, network blocked,
  `/tmp` writable), an operating note before the prompt, refusals reported as
  `reason=denied:…` (any refusal) or `reason=finished:…` (cut-off answer),
  rc 70 unless agy's own log confirms the sandbox, an optional Gemini API key
  file (an inherited `GOOGLE_API_KEY` is dropped; the key is redacted from the
  run folder). `pl-doctor` checks it; 18 fake-CLI tests.
- **Gemini is not a review route.** Gemini 4 Neon High on the 10-review replay:
  0 false blockers, but 6 of 18 real blockers raised as blockers and 3 false
  PASS verdicts on 7 blocked slices. Recorded in the review routes; never a
  verifier, fallback or adjudicator.
- Eight regression scenarios and a 1.8.4 migration note. Reviewed by Fable:
  PASS with 14 nonblocking notes, all applied; recheck PASS with 6 more, applied.

Codex sibling: checked `a22edc6` (Codex 1.8.3, unchanged since the last
release). It has no owner commit-batching rule and no Gemini route; all of this
release is our own.

## 1.8.3 — 2026-11-27

From the 2026-11-26 review (CT-259, 14 code commits). All 18 Astra design
reviews across 9 designs came back BLOCKED and each design closed by a planner
ruling; four repair checks moved from Astra to Sol; an orchestrator idled
about 2 h 40 min after a completion notice was lost across a compaction; the
1.8.1 review tally was never written.

Changes:
- **Design blockers become amendments.** A design-review blocker with a named
  fix is recorded as a design amendment, applied first in the implementation
  step and listed in the phase review prompt. A blocker that changes the
  approach or a shared contract (marked `changes approach`, or judged so when a
  review has no marks), or one with no named fix, still blocks and gets a
  second round on the changed part.
- **Repair checks keep their tier.** A ruling may narrow a re-check to named
  items, never move it from Astra to Sol (the human kept the 1.7.0 routing).
- **Lost completion notices.** Implementers write their final report to a
  file the prompt names. After a compaction with a subagent job in flight, the
  orchestrator checks that file once and, if it is missing, arms one background
  loop that ends when the file appears or after two hours (a read-only
  subagent gets a 45-minute timer). Still nothing: one `BLOCKED` line for the
  human, no relaunch. No other polling.
- **Example `Cost:` line** in the orchestrator SKILL.md, with the `review:`
  tally and `quota=`.
- A 1.8.3 migration note and six regression scenarios.

Codex sibling: checked `a22edc6` (Codex 1.8.3). Its design review still says
to resolve blockers before implementation, so the amendment rule is ours. Its
"recover from the job record after compaction" is the same direction as the
lost-notice loop; the loop and its wording are our own.

## 1.8.2 — 2026-11-23

- **Codex runs at the Standard tier.** `pl-codex` passes
  `-c service_tier="default"` on every call, so Sol and Astra reviews (and
  any other Codex call) never inherit a fast mode left on in
  `~/.codex/config.toml`.
- **A faster tier is the human's choice.** `pl-codex --tier fast|ultrafast`
  asks for Codex's Fast or Ultrafast tier. The run's `status` file records
  the tier. The skill text allows it only when the human chooses it, recorded
  in the brief; agents never change the Codex config to get one. New wrapper
  tests, four regression scenarios and a 1.8.2 migration note. A role
  that adopts 1.8.2 mid-run keeps its old wrapper; the migration note says
  what it checks and tells the human.

Codex sibling: checked `ff92f0e` (Codex 1.8.1), unchanged since the 13:05
review. It sets no speed tier anywhere, so nothing to adapt.

## 1.8.1 — 2026-11-23

From the 2026-11-23 review (A-team and CT-259, 64 code commits). Sol blocked
63% of its reviews and phases ran 3–6 rounds, with no record of which blockers
were real; planners and owners waived or lost track of the compaction limit
and lost nothing across 6–9 compactions; backstops ran 16 times and did
nothing; about 1 of 10 landed commits got its tracker comment; the human wrote
weekly-quota pause rules by hand four times.

Changes:
- **Repair re-reviews cover the repair.** A re-review checks each prior
  blocker and the repair diff and what it touches; a blocker outside that is
  tagged `new` and still blocks. The `Cost:` line adds
  `review: rounds=<n> blockers=<raised>/<upheld>/<rejected> new=<n>`, so the
  next review can count rounds and blockers raised late outside the repair.
- **No compaction limit for planners and owners.** Compaction is their normal
  reset; they hand off when one reread cannot close a gap (or, with
  auto-compact off, unknown or above about 400k, at 300k or 75%, whichever
  comes first). Orchestrators keep `compactions: N`.
- **Backstops off by default.** Offered only when a role runs unattended for
  more than a day with no other session watching; a backstop message turns the
  next automatic successor launch into a card.
- **Quota guard.** `quota: <pause %>` (95% by default, or `off`), read from
  the highest applicable weekly window in `get_usage` `plan.windows`: from 5
  points below, no long new steps and the handover kept ready; at the pause,
  stop at a checkpoint with one `BLOCKED: quota` line and resume when the human
  writes after the reset. `Cost:` adds `quota=+n%`.
- **Landing comment with the commit.** With a tracker mirror on, an
  orchestrator writer posts it right after the commit, before its phase
  report; an owner writer posts it on the turn it reads that report. It
  @-mentions a collaborator only when the commit touches their files,
  interfaces or issues.
- Planner and owner scenarios that still assumed a final cycle now match.
- A 1.8.1 migration note and seven regression scenarios.

Codex sibling: checked `8440514` (Codex 1.7.2), unchanged. It already judges
an owner's handoff by reconstruction burden rather than a compaction count
(`delivery-owner/references/validation-scenarios.md`), which agrees with the
planner and owner change here; our wording and threshold are our own. It
treats account quota as separate from context with no cutoff (we add one at
the human's repeated request) and has no repair re-review scope.

## 1.8.0 — 2026-11-22

From the human (2026-11-22). Both active deliveries had a hand-written tracker
rule, added on 21 November when the human asked for one: A-team's Linear mirror
in its Standing delivery practice, and CT-259's "keep Linear updated so others
can follow" in its plan. The skills mapped phases to issues once at startup and
then never updated or read them; A-team's Linear copy was stale from
4 November.

Changes:
- **Tracker mirror by default.** When the repository names a tracker, the
  delivery mirrors to it, in solo and collaborative projects alike. The opt-out
  is one line in the startup approval the human already gives; the answer is
  recorded as a `Tracker:` line in the Standing delivery practice. Without a
  named tracker the planner offers a mirror once and creates nothing unasked.
- **Who writes what.** The planner owns issue structure, scope-changing
  rulings and dependency notes; the coordinator (or the orchestrator its
  assignment names) sets In Progress, posts one short comment per landed commit and
  links the pull request at a milestone; assignment, closing and other
  people's issues stay with the human. Git stays the source of truth, and a
  tracker change is never an approval.
- **Read only when others work on the project.** A project is collaborative
  when someone outside the delivery committed in the last 30 days or the plan
  names colleagues. Solo projects never read the tracker. Collaborative ones use
  a tracker watch hook when the repository has one (the planner lists each
  mirrored issue's comments once after creating the issues and at each
  successor startup, since a hook watches only issues its session named),
  else the tracker writer reads the phase's issue at phase start and the
  planner reads all mirrored issues at direction reviews. The author check
  reruns at each direction review.
- **Comments are input, not rulings.** Only the planner answers tracker
  comments or takes scope changes to the human; other roles that see one pass
  it to the planner in one line.
- A 1.8.0 migration note and nine regression scenarios.

Codex sibling: checked `8440514` (Codex 1.7.2), unchanged since 2026-11-19. It
maps phases to Linear issues at startup and requires authority for every
write; it has no ongoing mirror, no comment reading and no collaborative test.
This release is our own, from the two projects' rules.

## 1.7.1 — 2026-11-19

From the 2026-11-19 review. Cost per landed code commit rose to about 118M
tokens, with 81% of subagent messages on Opus; A-team never used the 1.7.0 Sol
route because nothing asked the human to re-confirm its standing Astra ruling;
planners made 53 docs commits against 25 code commits.

Changes:
- **Upgrades state a reason.** An implementer above the profile's route for the
  assessed tier needs `Upgrade: <reason>` in the brief and the implementation
  prompt. Repairs and re-runs keep the original tier. At outcome inspection the
  owner sends a phase above its tier with no reason back to the orchestrator,
  which records a reason or uses the tier's route for remaining attempts; a
  running job continues.
- **Migration notes.** New `roadmap-planner/references/migration.md`: per
  release, what changed and what to re-confirm. Each role reads it when its
  brief records an older version. A new default never overrides a standing
  ruling; the coordinator asks the human once per release. The 1.7.0 note asks
  whether a standing Astra-only review route should move ordinary phases to Sol.
- **Jobs and verdicts bound to brief revision and candidate.** The candidate
  is the base commit plus an id of the reviewed diff, recomputed before the
  commit. An example in `agent-prompts.md` shows the records; a verdict for
  another revision or candidate does not count.
- **Costly repeats.** At outcome checkpoints and direction reviews, a late
  failure or repeated expensive step that could change the next decision gets
  one `Repeat:` line in the lane's brief, written by the role whose step
  repeated and reused by other roles; the owner reassesses the slice from it.
- **Batch minor rulings.** Concurrences, errata and route clarifications stay
  in the planner's notes and are committed with the next substantive revision,
  at the latest before the next handover check or handoff. Rulings that change the plan are still
  committed before adoption.
- `plugin.json` and the plugin README no longer claim to mirror Codex 1.3.0.
- New regression scenarios for each change.

Codex sibling: reviewed `a328acd` (Codex 1.7.1) and `8440514` (Codex 1.7.2).
Adapted the brief-record example, the costly-repeat prompt and migration notes.
1.7.2's Sol 6.2/Astra 6.2 recommendations are already our routes since 1.7.0;
its native role and consultant model table is Codex-only. 1.7.0 shipped without
this line; its review routes were our own measurements, not sibling ideas.

## 1.7.0 — 2026-11-18

Reviews were most of the non-implementation spend: from 6 to 18 November, 136
Codex runs on `gpt-6-astra` (about $405) and 110 Fable verifier runs (about
$725). Two measurements drove this release:
- **Sol 6.2 replays.** 10 past CT-259 first-round reviews were replayed on
  `gpt-6.2-sol` against the identical code state. Sol at high effort found 15
  of the 18 real blockers as blockers, as Astra did, at $0.48 a review
  against about $3. It also raised 6 false and 3 unreachable blockers, against
  none for Astra. Max effort found nothing more and raised 7 unreachable ones.
- **Dual reviews.** Over 66 rounds where Astra and Fable reviewed the same
  phase, Fable added one serious catch (a repair to an access-control
  migration) for about $400. On code and UI phases it added almost nothing.

Changes:
- **One review per phase.** The standard reviewer is Codex `gpt-6.2-sol` at
  high effort. The new `verifier.high_impact` route (Codex `gpt-6.2-astra`,
  high) reviews high-impact work, every repair of it, and consequential design
  reviews. The opt-in dual review is removed; a `dual_review` key is ignored
  with a note to the human.
- **Reach rule.** Every blocker ends with `Reach:`: the live caller, entry
  point or real input that triggers it, or the contract, ruling, invariant or
  saved-byte guarantee it breaks. A broken contract blocks even with no
  current caller. A defect reachable only through inputs no caller produces,
  or by tampering with a fixture, is nonblocking (`unreachable`). Verification
  briefs list the contracts that block without a caller. Before ordering a
  repair, the orchestrator opens the cited reach; a blocker with none, or one
  the code contradicts, goes to adjudication before any repair round.
- **Adjudication by the stronger Codex model.** A disputed Sol blocker goes to
  Astra (`verifier.standard_adjudicator`) with the Adjudication prompt, which
  now carries its own output block; others still go to Fable.
- **Chunk review.** The conformance check (now on `verifier.chunk_review`:
  Fable, or Opus under `cost-tiered`) also reviews the range's combined diff
  for defects that only show across phases. It runs every 10 phase commits and
  completes before a milestone is accepted or merged. Its blockers are not
  advisory: they become repair phases, and the milestone waits for them.
  The owner does not accept, and the integration orchestrator does not merge,
  until a chunk review covers the milestone HEAD with no open blocker.
- **Adjudication rules restated.** The adjudicator is never the model that
  raised the finding; an unavailable adjudicator falls to Fable, then the
  human. Findings on high-impact work, or raised by Fable, go to the human.
  A blocker missing `Reach:` is repaired when the orchestrator finds the
  reach itself. High-impact Claude-domain phases are the one case reviewed
  twice, in sequence (Fable, then Astra).
- **Models.** `gpt-6-astra` becomes `gpt-6.2-astra` everywhere. Claude routes
  already use the current aliases (Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2).
- Profiles: `default` and `cost-tiered` gain `high_impact`,
  `standard_adjudicator` and `chunk_review`; `claude-only` gains
  `chunk_review`. New regression scenarios cover the reach rule, contract
  blockers, high-impact routing and chunk-review blockers.
- Running assignments keep their approved routes until the human approves the
  new ones (Role profiles: "Do not migrate a running assignment because these
  defaults change").

## 1.6.1 — 2026-11-16

From the 2026-11-15 review. The app refused an owner's messages after about 20
sends since the human last typed there, and both CT-259 lanes waited overnight
(about 10 hours). One orchestrator lost its compaction count, kept writing
`compact=0/2`, and went through 4 compactions instead of handing off after 2.

- **Send limit** (sessions.md, Messages). One message per recipient per turn.
  On a refused send, the role saves the replies to a held-replies file, writes
  one `BLOCKED: sends paused …` line for the human and sends nothing until the
  human writes. The owner never answers `NO ACTION`, `ACK` or status-only
  notes. Held notes now name the backstop only when one is scheduled.
- **Compaction count from the transcript** (shared protocol). After each
  compaction the role counts `"subtype":"compact_boundary"` in the transcript
  file the summary names, and writes that total into the CTX line and brief.
- New regression scenarios cover both.
- Codex sibling: checked against `b84bceb` (Codex 1.7.0), no new commits. It
  has no send limit, and it also keeps compaction counts in the agent's state
  with no verified source; nothing to adopt.

## 1.6.0 — 2026-11-14

A delivery could depend on one Mac: briefs, rulings' context and adopted
speed-ups were easy to find only for sessions that had lived through them, and
nothing asked whether the process itself was wasting time. One delivery found
both by asking: its working rules were scattered across a 2,100-line plan, and
one slice needed five 45-minute installed runs, each red late.

- **Handover readiness** (shared protocol). An agent in any harness, with only
  a clone of the pushed branch, must be able to continue. The plan opens with a
  planner-owned **Standing delivery practice** section reached from one entry
  point; outcomes reach git while working files may stay local; durable text is
  tool-neutral; unpushed commits are a recorded gap, never a reason to push.
- **`bin/pl-handover-check`**: a read-only, offline check of the above (unpushed
  commits, uncommitted or untracked durable documents, links outside git, a
  missing Standing delivery practice, local-only paths and session ids). Run at
  outcome checkpoints, direction reviews, before handoffs and at completion; the
  result goes on a `Handover:` line in the brief.
- **Efficiency review** (shared protocol). Phase reports carry a `Cost:` line.
  Each direction review and outcome inspection asks where the time goes and
  proposes savings that keep all evidence; early triggers fire on a third
  repeat of an expensive step, a late red that forces a repeat over about 30
  minutes, or waiting that exceeds working time. Adopted changes are recorded in
  Standing delivery practice.
- Neither check holds a commit or a phase. New regression scenarios cover both.
- Codex sibling: checked after release against `b84bceb` (Codex 1.7.0); see
  the sync log in `maintenance/delivery-workflow.md`.

## 1.5.2 — 2026-11-12

Orchestrators handed off at about 276k (75% of a 368k compaction point), so
they never compacted and had only 100–150k of working room after startup. A
compaction resets context as well as a handoff (82–94k afterwards, against
120–150k for a fresh successor) at no launch cost.

- **Compaction is the orchestrator's normal reset.** It works through
  `compactions: N` automatic compactions (2 by default, 3 if the human
  chooses) with no token thresholds, reconciling the brief once after each.
- **Handoff thresholds apply only in the final cycle**, after the Nth
  compaction: from 250k or 60%, finish the phase and hand off at its boundary;
  hand off by 300k or 75%. The session hands off before compaction N+1.
- **Compaction-safe brief** before every evidence-heavy step is now the main
  safeguard; after a compaction, running jobs are picked up from their handles
  and pending gates are presented again.
- Sessions whose compaction point is above about 400k tokens treat every cycle
  as final; an unknown compaction count means the final cycle.
- **Mid-step safety:** handles are recorded right after launch, subagent
  verdicts are written to files as they arrive, and after a compaction the role
  rereads its skill and needed references. An approval missing from the brief
  counts as not given, and a commit after a compaction reruns the diff check.
- **Planner and owner use the same cycles.** The owner hands off at its next
  quiet point once usage reaches 75% or 300k in the final cycle; the planner advises the
  human at that point. Neither reacts right after a compaction any more.
- `compactions: 2 | 3` is asked at startup with the other settings.

## 1.5.1 — 2026-11-11

From 25 orchestrator sessions: each started at about 73k tokens, reached
115–170k by its 40th call, and handed off at the 250k prepare threshold after
100–170 calls. A higher cap alone costs more tokens per call, so this release
slows growth instead, and lets 1M-window sessions finish their phase.

- **Short messages.** About 15 lines: the decision, the recipient's action, and
  a path to a file with the details. Planner rulings keep their reasoning in
  the planner's notes.
- **Write once, point by path.** The phase brief is written once to a file;
  implementation, review and repair prompts point to it and add only what
  differs. Long rule text lives in one rules file per assignment; prohibitions
  and the output header stay inline. Briefs sit in their own `briefs/` folder,
  and a changed brief gets a new revision.
- **Lean successor startup.** Read the packet, the brief and what the next step
  needs; reconcile with short git commands; never skip authority checks.
  Target: under about 100k tokens at the first turn end (a bare session starts near 73k), recorded in the CTX line.
- **Hand off at a phase boundary.** From 250k or 60%, finish the current phase,
  then hand off. The hard limit is 300k or 75% of the auto-compact point,
  whichever comes first; 400k-window thresholds are unchanged.

## 1.5.0 — 2026-11-11

From two planners that missed drift. In CT-259, about 88 commits grew two gates
on a side path around the planned workflow; every slice passed review, and the
planner approved each one on its own terms. In A-team, no single current
architecture document existed, and the first one written exposed a contract
drift at once.

- **Architecture reference.** Each plan names one tracked file with the module
  map, contracts and numbered invariants. The planner writes it if none exists
  and keeps it coherent: contract changes update it in the same commit,
  amendments get folded in, replaced documents get a banner.
- **Architecture line in every ruling**: which invariants it touches, and
  whether they hold, change or are breached by an accepted exception.
- **Conformance checks** at milestones, structural plan changes, or every 10
  phase commits (the coordinator flags `CONFORMANCE DUE`): a read-only Fable `pl-verifier` reports
  where the code grew and whether each invariant holds
  (`CONFORMS | DRIFTING | DRIFTED`). Without a planner, the coordinator runs them.
- **Verifiers and design reviews check invariants.** A breach blocks unless the
  plan records an accepted exception.
- **Automatic handoffs** are a recorded startup choice (`handoffs: automatic`,
  the default). An overseer where the human chose it in words starts each
  successor without asking, when the app allows the start: on a chain of child
  notes since the human's last message. Otherwise, after a backstop message, for
  a rebound child, or in an owner the human never spoke to, the human gets a
  one-click card, flagged `HANDOFF_CARD`. The planner can give the human one
  line to type in an owner's session to make its launches automatic too.
- **Conformance checks are coalesced**, skipped when the last one covers HEAD,
  and only `DRIFTING`/`DRIFTED` wake the coordinator. A ruling may cite the last
  check instead of running a new one.
- The scheduled backstop also flags a due conformance check, and never reviews
  direction itself.

## 1.4.2 — 2026-11-10

From a review of 23 role sessions and 12 handoffs (Nov 7–10): handoffs came at
good checkpoints but were judged by feel; no session called `get_usage`, several
auto-compacted before handing off, one orchestrator compacted four times, and
successors started at 145–170k tokens.

- **Measured handoffs** (review ledger R2): every check calls `get_usage`; the
  call and its ToolSearch load are now in each role's SKILL.md. The CTX line
  records tokens too (`usage=62%/92% 248k`).
- **Thresholds for orchestrators**, tokens or percent, whichever comes first:
  prepare at 250k or 60% of the auto-compact point (hand off before the next
  verification, integration run or repair cycle), hand off by 75%, and hand off
  after a second compaction.
- **Compaction is normal.** Keep the brief compaction-safe before every long
  step; after a first compaction, reconcile and continue. Planner and owner rely
  on compaction: the owner hands off after a second compaction or above 500k
  tokens; the planner only advises the human at those points.
- **Brief size cap** (review ledger R5): about 150 lines, closed gates and
  finished phases move to history; handoff packets under about 60 lines.

## 1.4.1 — 2026-11-10

- **Dual review is opt-in.** The `default` profile no longer sets
  `verifier.dual_review`. When a plan has high-impact phases, the startup gate
  offers "dual review of high-impact phases by Astra and Fable" as an option
  that is off unless the human selects it. Without it, high-impact phases get
  one Astra review, as before 1.4.0; the rules for running a dual review when
  selected are unchanged.
- Startup gate: the disputed-findings line now says "the tier that raised the
  finding" (stale "same Codex tier" text).

## 1.4.0 — 2026-11-10

- **Claude Fable as a reviewer and consultant.** A new section in
  `shared-protocol.md`, "Choosing a reviewer or consultant", says when to use
  each route: Codex Astra for independence (still the first verifier on every
  phase, and the outside-view consultant), Fable for depth, Opus as the cheaper
  default.
- **Verifier fallback by phase:** a fresh `pl-verifier` on Fable/high for
  strong-tier and high-impact phases, Opus/high otherwise. A Fable `PASS` is
  still same-provider and never clears high-impact work alone.
- **High-impact phases get a planned dual review:** Astra and a fresh Fable
  verifier in parallel, both must pass; Astra re-verifies every repair delta (review
  ledger R7 and the CT-259 profile the human approved).
- **Disputed findings:** a bounded Fable check (once per finding, finding-only
  output, never a phase verdict). If Fable rejects the finding, the tier that
  raised it re-reviews with both reports; if it maintains the finding, the
  human decides.
- **Claude-domain work:** phases or questions about Claude models, Claude Code,
  or skills and plugins use Fable as first verifier and default consultant,
  since Astra knows that domain less well. A Fable PASS is still same-provider.
- **Adjudication mode** in `pl-verifier` with its own output block and prompt.
  Adjudication re-runs the tier that raised the finding; Fable never
  adjudicates its own finding.
- **Profile-resolved routes:** absent profile keys mean the route does not
  exist; `cost-tiered` and `claude-only` keep their own rules.
- **Consultation:** Fable/high for architecture and shared contracts, unclear
  root causes after a failed repair, whole-plan reviews, or questions Opus left
  open. One consultant per question.
- Profiles gain optional `consultants` and `verifier.strong_fallback`,
  `verifier.adjudicator` and `verifier.dual_review` keys. Model references now name Fable 5.2.

## 1.3.2 — 2026-11-08

- **CTX usage from `get_usage`** (review ledger R1): 1.3.1 wrongly said a session
  can't see its own context usage. `get_usage` reports percent used and the
  auto-compact point, so the CTX line records `usage=<pct>%/<compact-at>%`, and a
  handoff is prepared before a step that could cross auto-compact. Account quota
  windows are reported separately and never trigger a handoff. Overseers can read
  a live child's usage directly.

## 1.3.1 — 2026-11-08

Fixes from a dry run (two-phase plan, planner session plus one standalone gated
orchestrator, Codex verification). "O" numbers refer to the orchestrator's
findings, "P" numbers to the planner's.

- **Commit approval prompt** (O1, O6): a blocked `wrap_up` question names one recommended
  option, with no buttons, because the app reserves commit buttons for its own
  `commit` action. Never use that action: it can't be limited to phase-owned
  paths. A bare "yes" means the recommended option (P11).
- **Approval source is strict** (O8, O9, P10): only the human's answer in the
  orchestrator's own session approves a commit; a relay from the planner, the owner or a
  peer is advisory. A peer message can't change commit identity, settings or
  authority, and commit identity now needs the human's own authority.
- **Titles** (O5): every role session, planner and owner included, sets its own
  title to its canonical name.
- **Tier names** (O2): profile keys renamed to `strong` / `routine` / `basic` to
  match the skill; complexity classes stay TINY / ROUTINE / COMPLEX.
- **Plan branch** (O3): a branch named by the launch brief is created with git, and
  `propose_branch` is skipped.
- **CTX usage** (O4, P5): `usage=?` is the norm in the app; judge from compactions,
  how well the brief matches reality, and load.
- **Read-only verifier sandbox** (O10): tests that write files may fail under
  `pl-codex ask`; the orchestrator's full run is the evidence for them, and the
  verifier lists what it couldn't run. Verifiers ignore dirty paths that other roles own.
- **Shared checkout** (O7, P3, P8): the planner commits notes before phase gates or
  keeps them outside the worktree; shared housekeeping such as ignoring `.claims/` belongs to the coordinator.
- **Completion order** (O11): when the final GREEN and the planner checkpoint coincide,
  the human's commit decision comes first, then the advisory planner review, then the completion report.
- **Basic-tier briefs**: edge cases are stated as concrete rules, never as hints at a technique.
- **Effort cap** (P1): the launcher checks its own model and effort before the
  agreement, because the app only allows children at or below the launcher's.
- **Commit identity at startup** (P2): checked in step 1 and asked about in the
  startup question.
- **Quiet watcher** (P4, P9): `pl-status --watch` stays silent while the run is healthy
  and speaks only when health turns quiet or unknown, or the run ends. A turn
  that changes nothing for the launcher ends with a `NO ACTION:` line.
