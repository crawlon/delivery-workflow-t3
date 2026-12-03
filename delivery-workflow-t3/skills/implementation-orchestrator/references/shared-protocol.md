# Shared Phase Protocol

The implementation orchestrator uses this protocol. Its recorded coordination
setting selects the standalone ownership here or the
[managed overlay](managed-execution.md); its execution setting selects gated or
autopilot authority in [execution modes](execution-modes.md). The planner and the
owner reuse only the sections they link to (context assessment, role profiles,
provider consent, bounded research, current brief). Workflow selection reads the
[workflow agreement](../../roadmap-planner/references/retained-planning.md).

## Role contract

The orchestrator owns execution reconciliation, the capability assessment,
routing, supervision, diff inspection, tests, verification gates, commits and
reporting. It may directly maintain factual phase status, receipt links, commit
ids and handoff summaries. **It does not implement code.** Delegate
implementation and operational scripts to an edit-capable worker; substantive
verification remains independent. A correction to permissions, acceptance,
dependencies or evidence meaning is substantive even in Markdown. Factual
bookkeeping must not upgrade an evidence claim.

Implementation and verification are separate roles: a verifier must never have
implemented the phase. Delegated agents are never asked to commit, push, deploy,
handle secrets/credentials, approve prompts, or perform destructive or live
actions — those stay with the orchestrator and the user. For a UI-affecting
phase, UI/UX review is a third, non-editing role.

Planning content belongs to the retained planner when one is bound; the
orchestrator adopts its revisions for execution and reports feasibility conflicts
or missing work back to it instead of rewriting the plan. Without a planner,
use Planning And Replanning below. Agent output is advisory until the
orchestrator inspects the real workspace, diff and test evidence.

## Delivery and evidence discipline

Optimize for verified delivery of the approved outcome, not completion of an
expanding verification process. Every phase brief carries `capability
delivered/blocker removed` and `criterion/invariant served`. A new prerequisite
must show why that criterion or safety invariant cannot be met without it, with
evidence. Otherwise schedule it as a nonblocking follow-up; preserve the full end
goal and all explicitly required dependencies.

Distinguish usable capability/current environment, repeatable setup/recovery,
and production hardening. At each accepted milestone, state what is unblocked
and advance the next authorized critical-path step. Changing frozen order,
dependencies, scope or acceptance materially still requires the active mode's
approval.

Record accepted evidence's scope, target, relevant code/configuration,
conditions and invalidation triggers in the current brief. Reuse it until a
relevant change or contradictory evidence invalidates it; recheck the affected
boundary only. A new agent re-establishes workspace, ownership, target and
evidence conditions without replaying whole audits.

**Drift checkpoint.** After two consecutive preparation-only phases, growing
tooling/review effort without closing criteria, postponed results, or repairs
that add no learning — including at terminal job boundaries inside an unfinished
phase — briefly reassess the critical path against the **last meaningful
capability milestone**: what remains blocked, which accumulated prerequisites are
really needed now, and whether a different sequence reaches the fixed goal more
directly. Use the shared
[direction-review questions](../../roadmap-planner/references/retained-planning.md#direction-reviews).
Continue evidenced preparation; otherwise schedule it as follow-up and advance
authorized work. With a retained planner, ask it when local checks cannot justify
continuation; its advice neither releases a gate nor resets a repair bound.

## Handover readiness

Delivery must survive the loss of any session, harness or machine.
**Handover-ready** means a capable agent in another harness (another Claude
surface, Codex, Cursor, a cloud or remote session) with only a clone of the
pushed branch can find, without asking anyone: the fixed goal and remaining
criteria, the adopted plan revision, the standing working rules, the
architecture reference, what landed last, what comes next, and what is open or
waiting on the human. **Collaboration-ready** means a human or another team can
work beside the delivery from that same entry point without disturbing it.

Keep this cheap by keeping it in the documents the roles already write:

- **One entry point in git.** The plan folder's README (or the repository's
  AGENTS.md or CLAUDE.md) sends readers to the canonical plan first. The plan
  opens with a short **Standing delivery practice** section: where things are
  (in git versus local only), roles and who decides what, scope limits, the
  slice cycle, test and evidence rules, adopted
  [efficiency changes](#efficiency-review), approvals reserved for the human,
  and shared-checkout rules. Each rule cites the ruling it summarizes, and the
  ruling wins on conflict. The planner owns the section; without a planner, the
  coordinator does.
- **Outcomes in git; working files may stay local.** Briefs, claims, packets,
  evidence and notes may live outside the repository. Every ruling, adopted
  revision and accepted milestone still records its outcome in git, so an agent
  without the local folder loses detail, never a decision. The entry names each
  local-only location, what it holds and how a successor obtains it.
- **Tool-neutral durable text.** Durable documents name roles, files, commits
  and commands, not session ids or harness-only tools. Session mechanics stay in
  briefs and packets. A rule that only one harness can follow says so and gives
  the plain-git equivalent.
- **Committed and reachable.** Planning documents are committed when they
  change (minor planner rulings may be batched:
  [retained planning](../../roadmap-planner/references/retained-planning.md)). Commits are pushed only under existing push authority; otherwise
  unpushed commits are a recorded gap, reported to the human once, never pushed
  on your own authority.

**Check at existing boundaries, not every step:** at each outcome checkpoint or
direction review, before every handoff, and at plan completion or a halt. Run
`pl-handover-check <entry> [plan] [architecture reference]` (read-only and
offline; it reports unpushed commits, uncommitted or untracked durable
documents, links to files outside git, a missing Standing delivery practice,
and local-only paths and session ids to account for). Fix gaps within your own
authority, send planning-document gaps to the planner, and record
`Handover: ready | gaps <list> @<sha>` in your brief. A gap never holds a
commit or a phase: fix it at the next quiet point and keep it visible until
then.

## Efficiency review

From time to time, ask whether the same verified result could be reached faster
or more cheaply. The [direction review](../../roadmap-planner/references/retained-planning.md#direction-reviews)
asks whether the route through the plan is the shortest; this asks about the
process: how each slice is built, tested, reviewed, coordinated and handed over.

- **Measure as you go.** Each phase report carries one `Cost:` line: the
  phase's wall-clock time, its dominant step and count (for example "installed
  run ×3, about 45 min each, two red late"), any step repeated without new
  learning, and the review tally `review: rounds=<n> blockers=<raised>/<upheld>/<rejected> new=<n>`
  (three numbers summed over all rounds, never one number per round; raised includes `new`; upheld: repaired; rejected: adjudicated false or
  unreachable; still open: neither; new: blockers first raised after round 1
  outside the repair). Use timestamps and run
  records, not impressions.
- **When.** At every direction review and outcome checkpoint, by whoever runs
  it (planner, owner, or a standalone orchestrator at its checkpoint). Sooner,
  as an early trigger, when one expensive step (an installed run, an Astra
  review round) has run three times in a phase,
  when a late red forces a repeat of a step taking more than about 30 minutes,
  or when waiting (for runs, reviews, approvals or another lane) exceeds
  working time across a phase.
- **Ask.** Where does the time go, and which expensive step repeats? Could its
  failures surface earlier or more cheaply: fail-fast ordering, re-checking a
  stored, verified result when only assertion or reader code changed, folding
  adjacent slices that each need the same expensive run, preparing read-only
  work in an idle lane, or a cheaper model or reviewer the profile allows?
  Which messages, rereads or handoffs could go?
- **Record a costly repeat once.** When a late failure or a repeated expensive
  step could change the next decision, the role whose step repeated (the
  orchestrator, for a lane) writes one `Repeat:` line in its current brief as it
  settles for the outcome checkpoint or direction review: what repeated, its
  cause (or `unknown`), time or usage from its `Cost:` lines, the evidence path,
  and the smallest change that keeps the required evidence. Other roles reuse
  that line instead of re-deriving it; the change itself follows the next bullet.
- **Propose; never self-grant.** Each proposal names what changes, what stays
  (acceptance and exit criteria, required evidence, independent verification,
  architecture invariants), the expected saving and its evidence, and the risk.
  A change to order, gates or required evidence needs the same decision as any
  plan change. A change within delegated authority, such as fail-fast ordering
  or reusing valid evidence, needs none. Record each adopted change in Standing
  delivery practice with its Architecture line, so successors keep it.
- **Never trade evidence for speed.** No skipped verification, relaxed
  acceptance, reset repair bounds, or reviewer below the profile.

Example: in one delivery, reviews took minutes, but one slice needed five
installed runs of about 45 minutes, each red late on a real defect. The adopted
changes re-ran assertion-only repairs against the previous run's byte-verified
store (one clean full run on the final code still gated the commit), moved
read-only design work to an idle lane, and let the owner fold small adjacent
slices that each needed their own run. The exit, slice order and per-slice
review stayed unchanged.

## Review boundaries and outcome checkpoints

At startup, shape phase boundaries under `phase-capability.md` and record which
of the checks below apply in the canonical plan and current brief. They apply to
standalone and managed execution; decision ownership stays with the active
coordination contract.

### Consequential design review

Before implementation relies on a novel shared contract, an irreversible
migration or a similarly consequential design, obtain **one independent
read-only review of the design** through the approved verifier route
(`verifier.high_impact`, Astra by default; Claude-domain designs go to Fable
first, see Choosing a reviewer or consultant; `delegated-jobs.md`) with the Design Review prompt in `agent-prompts.md`. Record
the triggering risk, the precise question, the design revision, dependent work
and required checks. The reviewer must not have authored the design; a planner
reviewing its own plan is strategic feedback, not this review. Reuse an
equivalent valid prior review; routine settled designs need no call. A
blocker whose fix changes the approach or a contract another lane or
collaborator depends on (the reviewer marks it `changes approach`; judge it
yourself when a review carries no marks), or one with no named fix, still
blocks affected implementation: revise the design and run a second round on
the changed part. Every other blocker with a named fix becomes a design
amendment, recorded in the phase brief file with the design-review verdict
path: one of the first items of the implementation step, listed in both the
implementation and the phase review prompt, so the phase review checks it. A
Fable-then-Astra review of a high-impact Claude-domain design is one round:
Astra reads the design with Fable's amendments. A design PASS grants no action
authority and does not replace phase verification. If a triggering risk appears
later, apply the gate before further dependent work.

### Early integration check

For interacting phases or plans, identify the earliest executable shared
boundary, a concrete compatibility check, the required input revisions/commits,
the responsible actor, the authorized target and the dependent work. Run that
check as soon as verified inputs are usable together — before dependent
expansion, not only at plan completion. Split or revise a phase under existing
authority if needed to expose it. Record input revisions, target, result and
invalidation conditions. A missing or failing required check blocks its
consumer; a local phase PASS is not evidence for an untested interaction. An
early PASS is narrow evidence, not final combined acceptance; worktree isolation
proves no compatibility and grants no merge or live-service permission.

### Standalone outcome checkpoints

For long standalone plans, name meaningful delivery milestones for a compact
cumulative outcome check. At each named boundary the orchestrator applies the
shared [goal-progress assessment](../../roadmap-planner/references/retained-planning.md#direction-reviews)
to cumulative evidence, including unfinished work. Without a retained planner,
it also runs a due [conformance check](../../roadmap-planner/references/retained-planning.md#architecture-reference-and-conformance).
Record coverage, rationale
and the next checkpoint in the phase report and current brief. If aligned,
continue without another planner, whole-plan review or approval; if scope, order,
dependencies, acceptance or risk must change, use the active mode's decision
gate. Short plans may use completion. Choose boundaries from delivery and risk,
not a fixed phase count. Managed execution uses the owner's outcome review
instead (see `managed-execution.md`).

## Context assessment

One assessment for planners, owners and orchestrators. Check before substantial
work, after large evidence or repair cycles, at phase and owned-job completion,
and at the next safe checkpoint after Claude Code compacts the conversation.
Replace one line in the role's current brief only when evidence, decision or the
named boundary changes; keep it within 60 words:

```text
CTX <CONTINUE|PREPARE_HANDOFF|HANDOFF_DUE> @<checkpoint> | usage=<pct>%/<compact-at>% <tokens>k|? | compact=<count>/<N> (<source>)|?@<last> | brief=<ok|recovered|gap> | load=<ordinary|raised:reason> | basis=<evidence> | next=<action/safe boundary>
```

### Measure usage

Call `get_usage` with session `"self"` at every check. When it is deferred,
load it first with ToolSearch `select:mcp__ccd_session_mgmt__get_usage`.
Record `context.percentUsed`, `context.autoCompactsAtPercent` and
`context.tokensUsed` (the result also gives `context.contextWindow`), e.g. `usage=62%/92% 248k`. Write `?` only when the tool
is missing or reports `unavailable` (terminal CLI: use `/context` output the
human shares); never estimate from feel. The `plan` windows in the same result
are account quota, a different measure: they never trigger a context handoff
(the weekly windows drive the [quota guard](#quota-guard)), though a nearly
spent 5-hour window is worth naming in a stop. An overseer may read a
live child's usage with `get_usage <child id>` instead of asking it.

Context windows differ between sessions (some 400k, some 1M), so thresholds use
tokens and percent together, whichever is reached first (for orchestrators, in
the final [compaction cycle](#compaction-cycles-orchestrators)). "Percent" always means
the share of the auto-compact point: `percentUsed / autoCompactsAtPercent`, not
`percentUsed` alone. Worked examples: a 400k window compacting at 92% (368k)
prepares at about 221k and is due at about 276k; a 1M window prepares at 250k
and is due at 300k. Per-turn cost grows with tokens used, not with the window.
Running each cycle up to the compaction point makes the calls between about
276k and 368k dearer, but a compaction is far cheaper than a new session's
startup, so cycles cost about the same overall; a compaction point above about
400k is not worth reaching (see below).

### Quota guard

The weekly account quota is usually the binding limit, and humans have written
pause rules for it by hand. The agreement records `quota: <pause %>` (95%
unless the human sets another; `quota: off` disables the guard). At each
context check every role reads `plan.windows` from the same `get_usage` result
and takes the highest `percentUsed` among the weekly windows that apply to it
(`Weekly · all models` and its own model's weekly window) with that window's
`resetsAt`. When `plan.status` is not `ok` (API key, gateway, terminal CLI),
write `quota=?`; the guard is off.
- From 5 points below the pause: start no long new step that cannot finish
  before the pause, and keep the brief, packet and
  [handover check](#handover-readiness) current so the pause needs no extra
  work.
- At the pause: stop at the next checkpoint (phase committed or work
  preserved, jobs settled), launch nothing, and end with one line:
  `BLOCKED: quota <pct>% weekly, resets <time>; handover ready @<sha>`.
  The planner reports it to the human. Resume when the human writes after the
  reset or raises the pause; promise no timed wakeup.
- Each phase's `Cost:` line adds `quota=+<n>%`: weekly points used during the
  phase, by all sessions.

### Compaction cycles (orchestrators)

Claude Code compacts automatically at the auto-compact point; a role cannot
trigger or prevent it. A compaction resets context about as well as a handoff
(after it, sessions measured 82–94k tokens, against 120–150k for a fresh
successor after startup) and costs no new session, claim or launch. So for an
orchestrator, compaction is the normal reset and a handoff is the exception. After a compaction with a subagent job in flight, apply the
[lost-notice check](delegated-jobs.md#terminal-lifecycle).

The brief records `compactions: <N>`, the number of compactions allowed before
the final cycle: 2 by default, 3 if the human chooses. The session's work splits
into cycles, each ending at a compaction:

| Cycle | Rule |
| --- | --- |
| before compaction N (compactions observed < N) | `CONTINUE` regardless of tokens. Work until the automatic compaction. |
| final cycle (compactions observed = N) | The handoff thresholds below apply, so the session hands off before compaction N+1. |
| compactions observed > N (one long step crossed the final limit) | `HANDOFF_DUE` at the next settled-jobs boundary. |

Final-cycle thresholds:

| Usage | State | Action |
| --- | --- | --- |
| under 250k and under 60% of the auto-compact point | `CONTINUE` | Work normally. |
| 250k or more, or 60% or more | `PREPARE_HANDOFF` | Make the brief current now. Finish the current phase, then hand off at its boundary (after its commit or commit gate). Hand off earlier only if the rest of the phase would cross the limit below. Never start the next phase first. |
| 300k or more, or 75% or more of the auto-compact point | `HANDOFF_DUE` | Start no new substantial work. Settle owned handles and hand off at the nearest safe boundary. |

In `PREPARE_HANDOFF`, before each evidence-heavy step of the current phase
(verification, integration run, repair cycle), estimate its cost from the last
similar step (with no comparable step, assume 40k for a verification or repair
cycle) and go on only if usage will stay under the limit (300k and 75%).
Otherwise hand off before it. If usage reaches `HANDOFF_DUE` mid-phase anyway,
hand off at the next settled-jobs boundary; do not finish the phase.

In any cycle, `HANDOFF_DUE` also applies when brief reconciliation after a
compaction finds a gap one reread cannot close.

**Large compaction points.** When the auto-compact point is above about 400k
tokens (a session without the human's 400k `autoCompactWindow` setting), calls
near it cost too much, so treat every cycle as the final cycle.

When usage is `?`, count compactions instead: in the final cycle, hand off
before the next evidence-heavy step. An unknown compaction count (`?` or
`>=N`), or unknown usage with an unknown compaction point, means the final
cycle.

### Compaction

A compaction is harmful only when it loses state, so:

- **Compaction-safe brief.** Before every evidence-heavy step (verification,
  repair, integration run, commit gate), the brief already holds the gates,
  approvals with their sources, repair counts and the next action. Record each
  handle (agent id, Codex run directory) right after launching it, before
  waiting. Write each subagent verdict or finding block to the evidence folder
  as soon as it arrives, before any other step. A compaction at any moment then
  loses nothing that matters. This is the main safeguard now that roles run up
  to the compaction point.
- **After each compaction:** reread the brief, the role's SKILL.md and the
  reference sections the next step needs (the [lean startup](context-rollover.md)
  rule applies), reconcile once (reread the decisive source for a gap, not the
  whole history), recount compactions (below) into the CTX line, and continue.
  - Running jobs keep running: pick them up from the handles in the brief and
    never start duplicates. Read verdicts and findings from their files, never
    from the compaction summary.
  - A pending commit gate or decision is presented again from the brief. An
    approval that is not in the brief with its source counts as not given: ask
    again. Before a commit that follows a compaction, rerun `git status` and the
    diff inspection.
  - If the brief records your relinquishment, do no further work: report the
    pending launch only.
- **Count** compactions from the transcript, never from memory: the compaction
  summary names your transcript file, and
  `grep -c '"subtype":"compact_boundary"' <that file>` is the verified total.
  Write it into the CTX `compact=` field and the brief after each compaction.
  Without the file, use `>=N since <checkpoint>` from the summaries you have
  seen, else `?` — never an assumed zero. Keep each session's count separate.

### Planner and owner

They mostly wait and keep their state in files, so compaction is their normal
reset with no limit: they have no `compactions: N` and no final cycle. They
keep a compaction-safe brief and reconcile it once after each compaction; the
planner keeps its CTX line (with `compact=<count>`, no limit) and the human's
`handoffs: automatic` words in its notes. A handoff becomes due only when that
reconciliation finds a gap one reread cannot close, or, when auto-compact is
off, unknown or above about 400k, at 300k tokens or 75% of the window,
whichever comes first. With
usage `?`, only the reread-gap trigger applies.

- **Owner:** hands off at the next settled-jobs boundary (no decision
  half-made, jobs settled).
- **Planner** (the human's own session): never hands itself off on its own
  judgment. At the owner's points it tells the human once, in its turn's report,
  that a handoff is advisable and why, and hands off only on the human's yes.

### Other inputs

- **Brief:** check that goal/adopted revision, role/workspace, authority/gates,
  evidence/open decisions and next action/owned handles match current evidence.
  For a gap, reread the decisive source once, not the whole history. A correctly
  recorded blocker is not a gap.
- **Load:** raised when integrating consequential interacting decisions,
  changing assumptions, conflicting or large results, repeated rework or
  interdependent jobs. Concise settled subagent outputs reduce load; agent count
  alone does not raise it. In the final cycle, raised load lowers the bar:
  treat the next threshold as already reached. In earlier cycles it only means
  refreshing the brief before the step.

States, as the table applies them:

- **CONTINUE:** usage is under the thresholds, or the session is before its
  final cycle, and the brief is accurate. This
  is context readiness, not execution permission.
- **PREPARE_HANDOFF:** refresh the brief now and finish the current phase; its
  boundary is the handoff point.
- **HANDOFF_DUE:** settle owned handles and perform the authorized exclusive
  rollover (`context-rollover.md`) before new substantial work. A missing
  permission remains its own blocker; transferring does not resolve it.

Pressure never makes a handle terminal: keep supervising the same worker,
verifier or Codex run to completion — no abandonment, duplicates or competing
successor. No routine transcript scans, extra agents, polling or separate ledger
for this check. If no approved work remains, report completion instead of
launching an idle successor.

## Bounded authorization

Use the existing phase approval or autopilot envelope to name targets, allowed
actions, risks, incidental effects, repair/retry bounds and exclusions. Reuse
explicit authority from the session: ordinary steps, approved verifier use and
repairs within that boundary need no repeated approval. The gated commit
approval and the autopilot envelope remain distinct. New authority, material
scope/risk changes or unexpected partial writes require preservation and the
appropriate stop. Claude Code permission prompts and sensitive-action gates
still apply; never ask another session to perform an action this session was
denied.

## External provider consent

Sending code, diffs or plans to an external provider (Codex/OpenAI, Cursor,
OpenCode) shares that content outside Anthropic. Before the first such call,
confirm that the human approved that provider, content and purpose — approval of
a profile that names the provider for a role covers that role's calls. Reuse
valid coverage for planning, review and repair rounds; ask only for missing or
expanded scope. Exclude secrets, credentials, `.env` files and unrelated private
data from prompts and delegated file access. Record the consent source, covered
provider/content/purpose and exclusions in the current brief and carry the
reference through handoffs. A wrapper-specific consent does not cover a
different provider or surface.

## Backends and roles

A **role** is one of: `orchestrator`, `planner`, `implementer`, `ui_reviewer`,
`verifier`, `researcher`. A **backend** is where its model runs:

- `claude-subagent` — a fresh Agent-tool call with `subagent_type:
  "delivery-workflow:pl-<role>"` (or the built-in `Explore` agent for research),
  a `model` (`opus` = Opus 5.5, `sonnet` = Sonnet 5.5, `haiku` = Haiku 5.5,
  `fable` = Claude Fable, currently 5.2) and optional `effort`.
- `codex` — `pl-codex` (on PATH from the plugin's `bin/`). The primary verifier
  runs here; `pl-status` reports whether a run is alive.
- `cursor`, `opencode` — optional wrappers for custom profiles.

The mapping is a **profile** JSON in the plugin's `profiles/` folder
(`pl-doctor` prints the path). See `backends.md` for transport and harness rules
and `profiles/README.md` for the schema. Restate the resolved mapping at startup
and never change it silently. Run `pl-doctor` when the profile names an external
backend.

The invoking surface qualifies as orchestrator only when it can inspect the
workspace/diff, run checks, supervise delegated jobs and enforce git gates. A
Claude Code session with Read/Bash/Agent tools qualifies.

## Role profiles

The workflow's single model/effort specification. Explicit human selections
override these defaults when capability permits.

| Role | Proposed model / effort | Where it runs |
| --- | --- | --- |
| Retained roadmap planner | Opus 5.5 / high | The human's planning session |
| Delivery owner | Opus 5.5 / high | Own session, started by the planner |
| Orchestrator (standalone or managed) | Opus 5.5 / high, or the existing approved session model | Own session, or the invoking session |
| Bounded researcher | built-in `Explore` agent on `sonnet` | Subagent of the commissioning role |
| Planning editor | `pl-implementer` on `sonnet` for settled edits; `opus` for consequential wording | Subagent of the planner, exclusive custody of named sections |
| Implementation worker | by assessed tier: `opus`/high, `sonnet`, `haiku` | `pl-implementer` subagent |
| Bounded technical consultant | `pl-planner` on `opus`/high; `fable`/high for deep questions; Codex `gpt-6.2-astra`/high for an outside view (see [Choosing a reviewer or consultant](#choosing-a-reviewer-or-consultant)) | Subagent / `pl-codex plan` |
| UI/UX reviewer | `pl-ui-reviewer` on `sonnet` | Subagent with Browser-pane tools |
| Independent verifier | one review per phase from the profile's verifier chain (default Codex `gpt-6.2-sol`/high, or `gpt-6.2-astra`/high for high-impact phases, their repairs and design reviews → fresh `pl-verifier`: Fable/high for strong-tier or high-impact phases, else Opus 5.5/high) | `pl-codex ask` / `pl-verifier` |
| Chunk reviewer | `pl-verifier` on Fable/high (`verifier.chunk_review`): the conformance check plus a cross-phase review, at milestones or every 10 phase commits | `pl-verifier` |

Keep one compact row per selected role in the current brief:
`role | model | effort | permitted fallback or none | selection source | successor coverage`.
Present missing selections together at startup. Approval of an explicit profile
covers same-role successors; a suggested default alone is not a human selection.
Do not migrate a running assignment because these defaults change.

**Launching a session for a role:** `start_session` accepts a `model` and
`effort` at or below the launcher's own, so a role can only be started on the
launcher's model or a cheaper one. Pass the approved pair explicitly. If the
approved model is above the launcher's, use a permitted fallback or ask the human.

**Runtime check:** on startup or adoption, compare the session's actual model and
effort with the selected pair before role writes or an exclusive claim. Evidence
is `get_session` on the session (`"self"` for your own) — never prompt text,
title or skill readback. For Codex calls, the run directory's `status` file
records the requested model and effort; Codex's JSON stream does not report the
model that served the call, so record Codex routes as requested, not verified. Record a
mismatch and resolve it with the human; do not claim verified adoption or start
a competing session to repair it.

## Bounded research

Each role directly delegates research supporting its own responsibility — no
other role relays it. Use a fresh read-only `Explore` agent (or `pl-planner` for
analysis that needs judgment) for source discovery, documentation comparison,
repository mapping or planning drafts when the question, evidence access and
expected result are bounded. Supply the question, source scope, constraints and
completion condition; require source pointers, findings and uncertainties. Small
lookups stay local. The researcher gathers evidence; the commissioning role
checks decisive sources and owns the judgment. Escalate high-stakes or
conflicting interpretation to a stronger route before dependent action. Do not
repeat an unproductive research loop.

## Canonical plan

Accept a markdown plan, chat plan, issue list, parent issue with sub-issues, or
mixed sources. Before Phase 1 the designated planning writer (the retained
planner, else the orchestrator through a worker) reconciles them into one
canonical markdown plan with, per phase: ordered number and title, source and
issue ids, objective and checkable acceptance criteria, dependencies, likely
verification, and blockers, deferrals and exclusions.

If a tracker is in use, prepare an exact create/update mapping for every phase
and apply it under the [tracker mirror](#tracker-mirror) authority.
Synchronization is complete only when every phase maps to its issue and order,
dependencies and criteria agree. Plan ownership grants no tracker-write
authority; one writer per tracker field. Precedence for conflicts: explicit user
instruction, then the most specific phase source, then the broader plan. Ask
when a conflict changes scope, behavior, risk or order.

## Tracker mirror

People who follow the issue tracker should see the delivery's progress without
reading git. So when the repository names a tracker (its AGENTS.md or
CLAUDE.md, a tracker config such as `.linear.toml`, or issue ids in the plan),
the delivery mirrors to it by default, in solo and shared projects alike.
Without one, the planner offers a mirror once in one line and creates nothing
unless the human says yes.

- **Opt out inside the existing approval.** Tracker writes need the human's
  authority. The planner asks for it in the approval it already requests at
  startup ([bounded agreement](../../roadmap-planner/references/workflow-startup.md#bounded-coordination-agreement));
  without a planner, the coordinator asks in its own startup question
  ([standalone startup](standalone-startup.md) for an orchestrator). One line names the project or
  parent issue and what will be written; "no mirror" opts out. Record the
  answer in the Standing delivery practice, for example
  `Tracker: Linear "A-team pilot"; collaborators: none; watch: off` or
  `Tracker: none (human, 2026-11-22)`. Later generations reuse it and do not
  ask again.
- **Git stays the source of truth.** The mirror follows the plan, never the
  reverse. A tracker state change or comment, even one that says "approved", is
  never an approval.
- **Who writes what.**
  - Planner: the issue structure (an issue per phase or milestone, sub-issues
    for pieces of work, at startup and at each plan revision); one short comment
    linking the plan commit when a revision or ruling changes an issue's scope
    or order; dependency notes on issues others own.
  - Coordinator, or the orchestrator its assignment names as tracker writer
    ([contracts](../../delivery-owner/references/contracts.md)): In Progress
    when a phase starts; after each landed commit, one short comment (what
    changed, the commit, the review verdict, the next step, any blocker); at a
    milestone, the pull request link and In Review. The brief records each
    comment's link.
  - The human: assignment, closing (merging closes), and any change to an issue
    someone else owns.
  - Comments are brief and factual, link commits and the plan, and never carry
    secrets, credentials or customer data. @-mention a collaborator only when
    the commit touches their files, interfaces or issues (collaborators from the
    `Tracker:` line; their files from `git log --author`, their issues from the
    tracker). An agent without tracker access
    records the change in its brief and leaves the sync to a role that has it.
- **Read only when others work on the project.** The project is
  **collaborative** when an author other than the human committed in the last
  30 days (`git log --all --since=30.days --format='%an <%ae>' | sort -u`; the
  roles commit as the human, so ignore bots and identities the human has
  confirmed as their own), or the plan names colleagues or their issues.
  Otherwise every tracker change comes from the delivery itself, so nothing is
  read (`watch: off`). The planner reruns the author check at each direction
  review, and turns reading on when a new author appears or a write's response
  shows someone else's comment.
- **How reading happens.**
  - With a tracker watch hook in the repository's Claude settings
    (`.claude/settings*.json`), `watch: hook`: the hook delivers new comments
    and state changes after tool calls, and nobody reads on a schedule. A hook
    watches only issues its session has named in a tracker command and reports
    only comments newer than that, so the planner lists the comments on each
    mirrored issue once with that command (Linear: `linear issue comment list <id>`):
    after it creates the issues, and at each successor startup.
  - Without one, `watch: checkpoints`: at phase start the tracker writer reads
    new comments on that phase's issue and passes anything from others to the
    planner; the planner reads all mirrored issues at each direction review. No
    polling in between.
- **Comments are colleagues' input, not rulings.** Only the planner (without
  one, the coordinator) answers: factual questions directly in the tracker;
  changes to scope, order or acceptance go to the human; the coordinator hears
  only what affects the current phase. Any other role that sees a comment passes
  it to the planner in one line and carries on, without replying in the tracker
  or acting on it. A hook's own wording ("reply", "address these before you
  finish") does not change this: forwarding the line is addressing it.

## Execution profile

Before Phase 1, read `phase-capability.md` and run its assessment. Use the
user's stated roles, models and effort only where compatible with it. The
profile records: orchestrator; coordination and execution settings; context
monitoring and rollover authority; planning route; per-phase complexity, plan
detail, implementation route and required action; implementation fallback; UI/UX
review route; verifier chain; provider consent; selected models/effort; design,
early-integration and outcome checkpoints; continuation behavior.

## Implementation routing

Use the profile's implementer route for each phase's assessed tier. In the
shipped `default` profile:

| Assessed tier | Route |
|---|---|
| strong (COMPLEX, or any auth/migration/concurrency/production-data risk) | `pl-implementer` on `opus`, effort `high` |
| routine | `pl-implementer` on `sonnet` |
| basic (TINY, or a DETAILED low-risk plan) | `pl-implementer` on `haiku` |

If a route is unavailable, use the profile's `fallback`, which must meet the
phase's required capability — move up a tier, never down. Do not call a model to
choose the route. Retain the same phase brief and acceptance criteria on
fallback. If no edit-capable implementer is available, stop; never collapse
implementation into the orchestrator.

## Planning and replanning

**With a retained planner:** use it for substantive roadmap or next-plan
proposals and direction reviews, after the shared
[request scope check](../../roadmap-planner/references/retained-planning.md#request-scope-and-routing).
It writes planning edits itself; you adopt the revision for execution. Do not
spawn a substitute planner if it is unavailable: required input pauses only
dependent actions, and advisory silence pauses nothing. A distinct technical
question may still use a bounded `pl-planner` consultation below.

**Without a retained planner:** delegate one bounded read-only planning job when
unresolved implementation decisions or risks require substantive exploration,
or when the capability assessment requires added plan detail — not for a new
phase, bookkeeping or the drift checkpoint. Default route: a `pl-planner`
subagent on `opus`/high (`fable`/high for the deep cases in
[Choosing a reviewer or consultant](#choosing-a-reviewer-or-consultant)) with the Planning prompt in `agent-prompts.md`, under
ponytail-plan. The planner must not edit, mutate the tracker or decide product
questions. Delegate substantive plan edits to a worker. If every planner route is
unavailable, the orchestrator may plan directly only as a disclosed degraded
fallback (standalone gated only; standalone autopilot needs an explicit envelope
allowance).

## Choosing a reviewer or consultant

Four routes review or advise. They differ in what they are for, not only in
strength:

| Route | What it brings | Cost to watch |
| --- | --- | --- |
| Codex `gpt-6.2-sol` / high (`pl-codex`) | The standard reviewer for ordinary phases. A different provider from the Claude implementer and orchestrator. In replays of 10 past reviews it found the same real blockers as Astra, but it also raised false or unreachable ones, so its blockers get the reach check in `delegated-jobs.md`. | Codex quota; about a sixth of Astra per review. |
| Codex `gpt-6.2-astra` / high (`pl-codex`) | The strongest cross-provider reviewer: high-impact phases and their repairs, consequential design reviews, adjudicating Sol's disputed blockers, outside views. Runs in its own sandbox and can run the code. | Codex quota, not the Claude plan. |
| Claude Fable (`fable`) / high | The deepest Claude reasoning: long chains, many interacting files, subtle design or correctness arguments. | About 2.5× Opus per token and long turns; it spends the Claude plan fastest. |
| Claude Opus 5.5 (`opus`) / high | Strong, quick, cheaper. | The default Claude route. |

**Gemini is not a review route.** Gemini 4 Neon High (`pl-agy`, see
[backends](backends.md)) was replayed on the same 10 reviews (2026-11-30). It
raised no false blocker, but it raised only 6 of the 18 real blockers as
blockers, rated 8 more nonblocking, and passed 3 of the 7 slices that had a
real blocker. A false PASS is the worst failure for a gate, so never use it as
a verifier, a fallback tier or an adjudicator. A human may still ask for it as
an extra outside view, whose findings are advice for the coordinator to check.

**Claude-domain work.** When the phase or question is about Claude itself —
Claude models and their API behaviour, Claude Code tools, sessions, subagents
and settings, or skills, plugins, hooks and prompts written for Claude — a
Claude reviewer knows the domain better than Astra. For such work, Fable is
the default consultant and the first verification tier, at every phase tier:
this is the one place Fable reviews routine work, so do not generalise it. It
needs a Fable verifier route in the profile (`strong_fallback`); without one
(for example `cost-tiered`) the normal chain applies. The chain is Fable, then
the phase's Codex tier (Sol, or Astra for high-impact work); Opus only if the
Agent tool refuses `fable`. A Fable `PASS` is still same-provider:
high-impact Claude-domain phases still need Astra's `PASS` to green, so they
are the one case reviewed twice, in sequence: Fable, then Astra. A
consequential design review of Claude-domain work goes to Fable, and also to
Astra afterwards only when the design is high-impact. State the
reason in the startup gate or the phase brief when this rule changes a route.

**Codex speed tier.** Every Codex call runs at the Standard tier, whatever
`~/.codex/config.toml` says; `pl-codex` passes it on each call (a session
still on a pre-1.8.2 wrapper: see the [1.8.2 migration note](../../roadmap-planner/references/migration.md)). Fast
(`--tier fast`, about 2.5× the Standard usage) and Ultrafast
(`--tier ultrafast`, about 8×) are the human's choice only. The human names the
lane, phase or job it covers. Record it with its source in the brief
(`Codex tier: fast for <scope> (human, <date>)`), and name the tier in that
job's record. A coordinator passes it in the orchestrator's assignment, and
the orchestrator copies it into its own brief. Never pick a faster tier yourself to save time, and never change
the Codex config to get one.

**Routes come from the approved profile.** The rules below describe the
`default` profile. A profile key that is absent means that route does not
exist: without `verifier.strong_fallback` the chain's own Claude tier is used
for every phase; without `verifier.high_impact` the chain's first tier also
reviews high-impact work and design reviews; without
`verifier.standard_adjudicator` a disputed Sol blocker goes to
`verifier.adjudicator`; without `verifier.chunk_review` the conformance check
runs on Fable / high (Opus 5.5 under `cost-tiered`); without `verifier.adjudicator` a
disputed finding goes to the human; without `consultants`, consultation is the `planner` route only. A
custom profile whose implementer is Codex keeps the independence rule in
`delegated-jobs.md` (verify with a Claude tier first).

**Verification.** One review per phase. The first tier is Codex: `chain[0]`
(Sol) for ordinary phases; `high_impact` (Astra) for high-impact work (the
classes listed under the same-provider gate in `delegated-jobs.md`), for every
repair of such work, and for consequential design reviews. Claude-domain work
starts with Fable (above). Independence matters more than depth for a GREEN
gate; depth across phases comes from the chunk review below. When the chain falls back to a Claude
verifier, use `strong_fallback` (Fable) for strong-tier phases and for
high-impact work (the classes listed under the same-provider gate in
`delegated-jobs.md`), and the chain's Claude tier
(Opus) for the rest. A Fable `PASS` is still `same-provider-verification` and
never clears high-impact work alone.

**No dual review.** Never run a second reviewer alongside the first on the
same phase. Over 66 measured dual rounds the second reviewer added one
serious catch for about $400; on code and UI phases it added almost nothing.
A profile or brief that still names `verifier.dual_review` gets one review on
the phase's first tier; tell the human the key is no longer used.

**Chunk review** (`chunk_review`). Depth comes from reviewing larger chunks:
the conformance check in `retained-planning.md` → Architecture reference and
conformance also reviews the range's combined diff for defects that only show
across phases. It runs at milestones (before acceptance or merge) and every 10
phase commits, on Fable / high (Opus under `cost-tiered`). Its blockers become
repair phases verified by the normal chain (`high_impact` when the repair
touches high-impact work). Before a milestone is accepted or merged, the
chunk review must cover its HEAD with no open blocker.

**Disputed findings** (`adjudicator`, `standard_adjudicator`). `BLOCKED` handling in
`delegated-jobs.md` still holds: never overrule a blocker yourself, never rerun
a reviewer or switch verifier hoping for a different verdict. The one exception is
this bounded check, at most once per finding: when you have concrete evidence
that a specific blocking finding is wrong (including that it is unreachable and
breaks no stated contract), give the finding, the evidence and the diff to
the adjudicator with the Adjudication prompt in `agent-prompts.md`: Astra
(`standard_adjudicator`, `pl-codex ask`) for a blocker raised by `chain[0]`
(Sol by default), otherwise a fresh `pl-verifier` on `fable`/high. The
adjudicator is always a different model from the one that raised the finding;
when `standard_adjudicator` would be that model, use `adjudicator`. It is not a
phase verdict and changes no other finding. If `standard_adjudicator` is unavailable,
times out or returns no `ADJUDICATION` block, use `adjudicator`; if
`adjudicator` fails the same way, go to the human.

Skip adjudication and go to the human when the finding is on high-impact work,
or when the tier that raised it was Fable (Fable judging Fable adds cost, not
independence).

- `UPHELD`: repair it as a blocker.
- `REJECTED`: re-run the tier that raised the finding on the same boundary
  with both reports attached. If it withdraws the finding, continue normally.
  If it maintains it, raise `DECISION NEEDED` for the human with both reports.

**Consultation.** One consultant per question:

- `opus` (`pl-planner`) — the default for bounded technical questions.
- `fable` (`consultants.deep`) — architecture or shared-contract choices with
  long-lived consequences, root causes still unclear after a repair failed
  (always after two blocked full reviews in a row with new kinds of blocker:
  the root-cause consult in `delegated-jobs.md`), a whole-plan or cross-plan
  consistency review.
- Astra (`consultants.outside_view`, `pl-codex plan`) — an outside view on a
  direction the Claude roles already lean toward, or a question best answered
  by running code in a sandbox.

Escalate once to a second consultant when the first left the question
unresolved (Opus → Fable), or when its answer is decisive for a consequential
choice and contested by evidence; record both. Never ask Fable and Astra the
same question by default. A retained planner keeps ownership of planning
questions, and recorded answers are reused (`contracts.md`,
`retained-planning.md`).

If the Agent tool refuses `fable`, record that,
use `opus` (same-provider rules unchanged) and say so in the report. Record the
route, model and effort of every review and consultation so the reviews can
compare them.

## UI/UX review gate

Classify a phase as UI-affecting when it changes a user-visible screen,
interaction, responsive layout, navigation or user-facing copy/flow. For each
UI-affecting phase, after functional checks and before the verifier, delegate a
fresh non-editing review to the profile's `ui_reviewer` (default `pl-ui-reviewer`
on `sonnet`, driving the Browser pane) following `ui-ux-review.md`. Only Claude
subagents have Browser-pane tools; if the session has none (terminal CLI), say so
at startup and agree a waiver or another route. Return findings to a worker and
re-run affected checks and coverage. Non-UI phases record `UI/UX review: N/A`
with the reason. A UI-affecting phase cannot be GREEN without the review or an
explicit user waiver stating the untested scope and risk.

## Common phase state machine

For each phase:

1. Reconfirm the capability assessment, then write a phase brief file (once —
   later prompts point to it; [write once, point by path](agent-prompts.md); it is
   not the 150-line current brief): objective,
   scope, likely files, constraints, acceptance checks, risks, stop conditions,
   capability delivered, criterion served, and the architecture invariants the
   phase touches (passed to its verifiers), and any design amendments with the
   design-review verdict path. Resolve any required `add plan
   detail` or `use stronger implementer` action first. Satisfy an applicable
   consequential design review before affected implementation.
2. When substantive planning is needed, use Planning And Replanning and adopt the
   result before implementation. Perform a triggered drift checkpoint directly.
3. Select and record the implementation backend, model and effort.
4. Delegate implementation under ponytail/minimal-diff (`pl-implementer` invokes
   `ponytail:ponytail`) and drive it to a terminal result per `delegated-jobs.md`.
5. Inspect `git status --short` and the actual diff; every changed path belongs to
   the phase and no unrelated work was overwritten.
6. Run the smallest relevant verification, then broaden by risk and repository
   norms. Run a planned early integration check as soon as its inputs are usable.
7. Complete the UI/UX review gate or record N/A.
8. For substantive work, run the verifier chain in `delegated-jobs.md`; classify
   findings under its Finding And Repair Scope and repeat affected verification
   only. Factual bookkeeping alone needs orchestrator inspection.
9. If a repair exposes interpretation drift or capability mismatch, reassess
   plan detail and implementer strength first. After two materially similar red
   repair cycles without new evidence or a distinct fix, stop with the exact
   blocker or decision.
10. Update the current brief, perform a due outcome checkpoint, surface a due
    conformance check (`CONFORMANCE DUE` first line; without a planner, run it),
    refresh the CTX line, and perform a due authorized rollover before the next substantial step.

A phase is GREEN only when its acceptance criteria are met, the orchestrator has
inspected the diff, relevant tests pass (or an explicit approved waiver exists),
substantive work has independent verification with no unresolved blocker at
confidence appropriate to the risk, required design and integration checks hold,
no unrelated change is staged, no delegated job is in flight, the implementation
route matches the capability assessment, and durable state can reconstruct the
result. A UI-affecting phase additionally requires a completed UI/UX review or
explicit waiver.

## Shared fallback and stop rules

- Planning unavailable: with a retained planner follow its recorded recovery
  route; never silently switch planner. Without one, use the planner route and
  fallback above.
- Implementation unavailable: use the profile fallback (same or stronger tier).
- Verification unavailable: follow `delegated-jobs.md` and disclose degradation.
- Do not repeat the same failed command, prompt, backend call or repair without
  new information.
- Stop for material scope/architecture decisions, unexpected partial writes,
  unavailable important tests, conflicting high-risk findings, uncertain
  workspace ownership, sensitive actions outside established authority, or
  exhausted fallbacks.

## Current brief

Keep one replaceable current brief at the top of the role's existing state (the
canonical plan's status section or an adjacent state file); each role writes only
its own brief and links the others. Retain superseded decisions, failed attempts
and evidence in linked append-only history; history is evidence, not active
instructions. The orchestrator's brief records:

```text
Goal, remaining criteria, adopted plan revision; role, skill path, coordination/execution/handoffs/compactions/quota settings:
Workspace: host, worktree, branch/HEAD, dirty-path custody:
Now: phase, running jobs (handles, Codex run dirs), actual blocker:
Next observable result and actor; last outcome checkpoint and next one:
Profile rows; provider consent; Codex tier (only if not Standard, with source); authority, pending gates and their sources:
Evidence: accepted commits, tests/UI/verifier results, validity conditions:
Planner binding and review checkpoint/backstop (if any); coordinator binding (if managed):
Architecture reference (path, invariant ids); conformance every N phase commits; last check (verdict, commit, date):
Handover: ready | gaps <list> @<sha>; last efficiency review (date, adopted changes):
CTX line:
```

At rollover add the transfer generation/claimant, handoff pointer, preserved gate
and next authorized action. Do not create a second status ledger.

**Size cap.** Keep the brief under about 150 lines, so a successor or a
compacted session starts small (a target not yet met: under about 100k tokens
after startup; a bare session starts near 73k and successors have measured
120–150k). Always keep the standing items: execution, handoff and compaction settings, the
architecture reference and last conformance check, the handover and
efficiency line, standing
authority and its sources, profile rows, provider consent and any Codex tier, workspace
identity, planner and coordinator bindings, and repair counts. Beyond those,
keep only what is open: the current phase, open gates and decisions, running
handles, evidence still needed for a pending decision. Move closed gates,
finished phases and superseded evidence to the linked append-only history
described above (not a second status ledger) with a one-line pointer. A successor reads history
only for an entry the brief points to.
