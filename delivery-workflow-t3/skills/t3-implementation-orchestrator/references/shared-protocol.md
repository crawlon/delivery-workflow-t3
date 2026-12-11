# Shared Phase Protocol

The implementation orchestrator uses this protocol. Its recorded coordination
setting selects the standalone ownership here or the
[managed overlay](managed-execution.md); its execution setting selects gated or
autopilot authority in [execution modes](execution-modes.md). The planner and the
owner reuse only the sections they link to (context assessment, role profiles,
adopted skill release, provider consent, bounded research, current brief). Workflow selection reads the
[workflow agreement](../../t3-roadmap-planner/references/retained-planning.md).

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
[direction-review questions](../../t3-roadmap-planner/references/retained-planning.md#direction-reviews).
Continue evidenced preparation; otherwise schedule it as follow-up and advance
authorized work. With a retained planner, ask it when local checks cannot justify
continuation; its advice neither releases a gate nor resets a repair bound.

## Handover readiness

Delivery must survive the loss of any session, harness or machine.
**Handover-ready** means a capable agent in another harness (another provider
in T3, a provider's own app or CLI, a cloud or remote session) with only a clone of the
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
  [efficiency changes](#efficiency-review), approvals reserved for the human
  with their standing exceptions,
  and shared-checkout rules. Each rule cites the ruling it summarizes, and the
  ruling wins on conflict. The planner owns the section; without a planner, the
  coordinator does.
- **Outcomes in git; working files may stay local.** Briefs, claims, packets,
  evidence and notes may live outside the repository. Every ruling, adopted
  revision and accepted milestone still records its outcome in git, so an agent
  without the local folder loses detail, never a decision. The entry names each
  local-only location, what it holds and how a successor obtains it.
- **Tool-neutral durable text.** Durable documents name roles, files, commits
  and commands, not thread ids or harness-only tools. One exception: the
  receipt beside a standing exception (thread id and item id, below) stays,
  because it is how a successor verifies the grant. Thread mechanics stay in
  briefs and packets. A rule that only one harness can follow says so and gives
  the plain-git equivalent.
- **Committed and reachable.** Planning documents are committed when they
  change (minor planner rulings may be batched:
  [retained planning](../../t3-roadmap-planner/references/retained-planning.md)). Commits are pushed only under existing push authority; otherwise
  unpushed commits are a recorded gap, reported to the human once, never pushed
  on your own authority.
- **One role per thread** (DESIGN.md H14). Each thread holds one role, and
  each role has one launcher ([launch a role session](sessions.md#launch-a-role-session)):
  the planner launches the owner or a standalone orchestrator; the owner
  launches managed orchestrators. A prompt that gives one thread two roles
  ("Planner-g2, also acting as Orchestrator-g5") is a handover gap. The
  thread it starts:
  1. Binds the role named first and does no work of the other role.
  2. Reconciles the threads already running for the delivery. A live thread
     that still holds the other role keeps it; nothing is launched for it.
  3. Otherwise gets the other role launched by its launcher. If this thread is
     that launcher, it launches it (an owner named first with a managed
     orchestrator second). If the launcher is another role this thread
     reaches under its existing authority, it asks that launcher: a planner
     named first with a managed orchestrator second sends the owner the
     request, launching the owner first when none runs. Only when the
     launcher cannot be reached or started that way (an orchestrator named
     first, which launches no role) does it launch nothing and tell the
     human.
  4. Has the gap fixed by whoever owns the entry: the planner, or the
     coordinator when there is none.
- **Exceptions travel with restrictions** (DESIGN.md H15). Wherever a brief,
  launch prompt, handover entry or the Standing delivery practice quotes or
  summarizes an action reserved for the human, put the verified standing
  exceptions to it beside the restriction, each with its receipt
  ([approvals](execution-modes.md#human-approvals-across-threads), step 4). A
  successor that finds a restriction without them reads the original sources
  before asking the human again; a newer restriction or a withdrawal still wins.

**Check at existing boundaries, not every step:** at each outcome checkpoint or
direction review, before every handoff, and at plan completion or a halt. Run
`<plugin root>/bin/pl-handover-check <entry> [plan] [architecture reference]`
by absolute path (read-only and
offline; it reports unpushed commits, uncommitted or untracked durable
documents, links to files outside git, a missing Standing delivery practice,
and local-only paths and thread ids to account for). Fix gaps within your own
authority, send planning-document gaps to the planner, and record
`Handover: ready | gaps <list> @<sha>` in your brief. A gap never holds a
commit or a phase: fix it at the next quiet point and keep it visible until
then.

## Efficiency review

From time to time, ask whether the same verified result could be reached faster
or more cheaply. The [direction review](../../t3-roadmap-planner/references/retained-planning.md#direction-reviews)
asks whether the route through the plan is the shortest; this asks about the
process: how each slice is built, tested, reviewed, coordinated and handed over.

- **Measure as you go.** Each phase report carries one `Cost:` line: the
  phase's wall-clock time, its dominant step and count (for example "installed
  run ×3"), plus `quota=` where a reading
  exists (DESIGN.md H16). No review tally: review rounds are counted from the
  job titles and verdict files. The same line is a `Cost:` trailer on the
  phase commit (H24). Note a step repeated without new learning in
  the phase report, for the efficiency review below. Use timestamps and run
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
read-only review of the design** at high-impact strength from a provider
outside the design's authors (Astra for a Claude-written design, Fable for a
Codex-written one; provider-domain designs go to that provider's strongest
reviewer first; see Choosing a reviewer or consultant and `delegated-jobs.md`)
with the Design Review prompt in `agent-prompts.md`. Record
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
two-reviewer review of a high-impact provider-domain design is one round: the
outside reviewer reads the design with the first reviewer's amendments. A design PASS grants no action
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
shared [goal-progress assessment](../../t3-roadmap-planner/references/retained-planning.md#direction-reviews)
to cumulative evidence, including unfinished work. Without a retained planner,
it also runs a due [conformance check](../../t3-roadmap-planner/references/retained-planning.md#architecture-reference-and-conformance).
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
and at the next safe checkpoint after the provider compacts the conversation.
Replace one line in the role's current brief only when evidence, decision or the
named boundary changes; keep it within 60 words:

```text
CTX <CONTINUE|PREPARE_HANDOFF|HANDOFF_DUE> @<checkpoint> | usage=<pct>%/<compact-at>% <tokens>k|? | compact=<count>/<N> (<source>)|?@<last> | quota=<pct>%|? | brief=<ok|recovered|gap> | load=<ordinary|raised:reason> | basis=<evidence> | next=<action/safe boundary>
```

T3 gives a role no reading of its own context or quota. So the assessment is a
judgement from the compaction count, the brief and the load, and numbers are
used only when a real reading exists.

### Measure usage

Write `usage=?` unless a reading exists. A reading is a figure the provider
itself shows for this thread (for example its own context display, or one the
human copies from the T3 window), with its source in `basis=`. Never estimate
from feel or from transcript length. A reading is for this thread only: an
overseer cannot read a child's usage and does not ask for it; the child's CTX
line in its brief is the record.

When a reading exists, thresholds use tokens and percent together, whichever is
reached first (for orchestrators, in the final
[compaction cycle](#compaction-cycles-orchestrators)). "Percent" always means
the share of the auto-compact point: `percentUsed / autoCompactsAtPercent`, not
`percentUsed` alone. Worked examples: a 400k window compacting at 92% (368k)
prepares at about 221k and is due at about 276k; a 1M window prepares at 250k
and is due at 300k. Per-turn cost grows with tokens used, not with the window.
A compaction is far cheaper than a new thread's startup, so a compaction point
above about 400k is not worth reaching (see below).

### Quota guard

The weekly account quota is usually the binding limit, and humans have written
pause rules for it by hand. The agreement records `quota: <pause %>` (95%
unless the human sets another; `quota: off` disables the guard). The guard is
per provider: each role applies it to the quota of the provider its thread
runs on, and the coordinator applies it to a provider before launching work on
it.

The guard is active only where a quota reading exists: a figure the provider
or the human gives for that account, with its reset time. Otherwise write
`quota=?`; the guard is off for that provider, and the role says so once in its
startup report. With a reading:

- From 5 points below the pause: start no long new step that cannot finish
  before the pause, and keep the brief, packet and
  [handover check](#handover-readiness) current so the pause needs no extra
  work.
- At the pause: stop at the next checkpoint (phase committed or work
  preserved, jobs settled), launch nothing on that provider, and end with one
  line: `BLOCKED: quota <provider> <pct>% weekly, resets <time>; handover ready @<sha>`.
  The planner reports it to the human. Resume when the human writes after the
  reset or raises the pause; promise no timed wakeup.
- Each phase's `Cost:` line adds `quota=+<n>%` for each provider with a
  reading: weekly points used during the phase, by all threads.

### Compaction cycles (orchestrators)

The provider compacts a thread automatically near its context limit; a role
cannot trigger or prevent it. In Claude measurements a compaction reset context
about as well as a handoff (after it, sessions measured 82–94k tokens, against
120–150k for a fresh successor after startup) and costs no new thread, claim or
launch. So for an orchestrator, compaction is the normal reset and a handoff is
the exception.

The brief records `compactions: <N>`, the number of compactions allowed before
the final cycle: 2 by default, 3 if the human chooses. The thread's work splits
into cycles, each ending at a compaction:

| Cycle | Rule |
| --- | --- |
| before compaction N (compactions observed < N) | `CONTINUE` regardless of size. Work until the automatic compaction. |
| final cycle (compactions observed = N) | The handoff rules below apply, so the thread hands off before compaction N+1. |
| compactions observed > N (one long step crossed the final limit) | `HANDOFF_DUE` at the next settled-jobs boundary. |

**Final cycle without a reading** (the usual case): judge from the brief and the
load. Record `PREPARE_HANDOFF` at the start of the final cycle, finish the
current phase, and hand off at its boundary (after its commit or commit gate);
hand off earlier, before the next evidence-heavy step (verification,
integration run, repair cycle), when the load is raised or the brief needed a
reread to stay accurate.

**Final cycle with a reading:**

| Usage | State | Action |
| --- | --- | --- |
| under 250k and under 60% of the auto-compact point | `CONTINUE` | Work normally. |
| 250k or more, or 60% or more | `PREPARE_HANDOFF` | Make the brief current now. Finish the current phase, then hand off at its boundary (after its commit or commit gate). Hand off earlier only if the rest of the phase would cross the limit below. Never start the next phase first. |
| 300k or more, or 75% or more of the auto-compact point | `HANDOFF_DUE` | Start no new substantial work. Settle owned handles and hand off at the nearest safe boundary. |

In `PREPARE_HANDOFF` with a reading, before each evidence-heavy step of the
current phase, estimate its cost from the last similar step (with no comparable
step, assume 40k for a verification or repair cycle) and go on only if usage
will stay under the limit (300k and 75%). Otherwise hand off before it. If
usage reaches `HANDOFF_DUE` mid-phase anyway, hand off at the next
settled-jobs boundary; do not finish the phase.

**No second deferral.** A `PREPARE_HANDOFF` names the boundary where the
handoff happens. It may be deferred once to a later boundary, with the reason
recorded. At the deferred boundary, if nothing in the assessment changed (same
evidence, same load, no compaction), hand off: an unchanged `PREPARE_HANDOFF`
is never deferred a second time.

**Reassess after a compaction.** When a compaction happens after a handoff
decision made for context alone, reassess before asking for the launch,
recording relinquishment or launching: the compaction may have reset the
reason. The cycle table still applies, so a count above N stays `HANDOFF_DUE`.

In any cycle, `HANDOFF_DUE` also applies when brief reconciliation after a
compaction finds a gap one reread cannot close.

**Large compaction points.** When a reading shows the auto-compact point above
about 400k tokens, calls near it cost too much, so treat every cycle as the
final cycle.

An unknown compaction count (`?` or `>=N`) means the final cycle.

### Compaction

A compaction is harmful only when it loses state, so:

- **Compaction-safe brief.** Before every evidence-heavy step (verification,
  repair, integration run, commit gate), the brief already holds the gates,
  approvals with their sources, repair counts and the next action. Record each
  handle (`taskId`, child thread id, or subagent id) right after launching it,
  before waiting. Write each verdict or finding block to the evidence folder
  as soon as it arrives, before any other step. A compaction at any moment then
  loses nothing that matters. This is the main safeguard now that roles run up
  to the compaction point.
- **After each compaction:** reread the brief, the role's SKILL.md at its pinned
  path ([adopted skill release](#adopted-skill-release)) and the reference
  sections the next step needs (the [lean startup](context-rollover.md) rule
  applies), reconcile once (reread the decisive source for a gap, not the
  whole history), recount compactions (below) into the CTX line, and continue.
  - Running jobs keep running: their completion notices still arrive. Pick them
    up from the handles in the brief and never start duplicates. Read verdicts
    and findings from their files, never from the compaction summary.
  - A pending commit gate or decision is presented again from the brief. An
    approval that is not in the brief with its source counts as not given: ask
    again. Before a commit that follows a compaction, rerun `git status` and the
    diff inspection.
  - If the brief records your relinquishment, do no further work: report the
    pending launch only.
- **Count** a compaction only where the provider's own context shows one (a
  compaction summary or notice at the head of your context). Add one to the
  brief's count for each you see, and write it into the CTX `compact=` field
  with its source. When you cannot tell whether earlier compactions happened,
  use `>=N since <checkpoint>` from the ones you have seen, else `?` — never an
  assumed zero. Each thread keeps its own count: a successor starts at 0 and
  never inherits the source's counts or usage.

### Planner and owner

They mostly wait and keep their state in files, so compaction is their normal
reset with no limit: they have no `compactions: N` and no final cycle. They
keep a compaction-safe brief and reconcile it once after each compaction; the
planner keeps its CTX line (with `compact=<count>`, no limit) and the human's
`handoffs: automatic` words in its notes. A handoff becomes due only when that
reconciliation finds a gap one reread cannot close, or, when a reading shows
auto-compact off or above about 400k, at 300k tokens or 75% of the window,
whichever comes first. With usage `?`, only the reread-gap trigger applies. The
no-second-deferral and reassess-after-compaction rules above apply to them too.

- **Owner:** hands off at the next settled-jobs boundary (no decision
  half-made, jobs settled).
- **Planner** (the human's own thread): never hands itself off on its own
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

- **CONTINUE:** the thread is before its final cycle, or usage is under the
  thresholds, and the brief is accurate. This is context readiness, not
  execution permission.
- **PREPARE_HANDOFF:** refresh the brief now and finish the current phase; its
  boundary is the handoff point.
- **HANDOFF_DUE:** settle owned handles and perform the authorized exclusive
  rollover (`context-rollover.md`) before new substantial work. A missing
  permission remains its own blocker; transferring does not resolve it.

Pressure never makes a handle terminal: keep supervising the same worker,
verifier or child to completion — no abandonment, duplicates or competing
successor. No routine transcript scans, extra agents, polling or separate ledger
for this check. If no approved work remains, report completion instead of
launching an idle successor.

## Bounded authorization

Use the existing phase approval or autopilot envelope to name targets, allowed
actions, risks, incidental effects, repair/retry bounds and exclusions. Reuse
explicit authority from the thread: ordinary steps, approved verifier use and
repairs within that boundary need no repeated approval. The gated commit
approval and the autopilot envelope remain distinct. New authority, material
scope/risk changes or unexpected partial writes require preservation and the
appropriate stop. T3 and provider permission prompts and sensitive-action gates
still apply; never ask another thread to perform an action this thread was
denied.

**Refusals.** Classify every refused, failed, cancelled or `INCONCLUSIVE`
result first under [refusals and failures](execution-modes.md#refusals-and-failures).

**Platform refusals.** When T3 or a provider refuses an action the human
authorized, keep the human's grant and its scope beside the refusal in the
same authority entry of the brief: the exact action, the refusal text, the
route, and the recovery it needs. Human authority and platform acceptance are
separate facts; neither replaces the other. A later request to the human names
only the missing scope or the refusal and its recovery, not the whole grant
again. Never work around a refusal through another thread or route. When the
recovery succeeds, update the entry and keep the earlier evidence link.

## External provider consent

Sending code, diffs or plans to a provider other than the one the role thread
runs on (for example from a Claude thread to Codex/OpenAI, or from a Codex
thread to Claude/Anthropic) shares that content with that provider. Before the
first such call, confirm that the human approved that provider, content and
purpose — approval of a profile that names the provider for a role covers that
role's calls. Reuse valid coverage for planning, review and repair rounds; ask
only for missing or expanded scope. Exclude secrets, credentials, `.env` files
and unrelated private data from prompts, excerpts and delegated file access.
Record the consent source, covered provider/content/purpose and exclusions in
the current brief and carry the reference through handoffs. Consent for one
provider does not cover another.

## Routes and roles

A **role** is one of: `orchestrator`, `planner`, `implementer`, `ui_reviewer`,
`verifier`, `researcher`. A **route** is how its model runs: a native subagent
of the role thread's own provider (Claude: the Agent tool with
`subagent_type: "delivery-workflow-t3:pl-<role>"`, or the built-in `Explore` agent
for research; Codex: its own subagent tool), or a T3 `delegate_task` child on
any provider `orchestrator_capabilities` lists. See [routes](backends.md) for
when to use which and for the read-only guards.

The mapping is a **profile** JSON in the plugin's `profiles/` folder (beside
`skills/`, found from the SKILL.md path you read). See `profiles/README.md` for
the schema. Restate the resolved mapping at startup, resolved against
`orchestrator_capabilities`, and never change it silently.

The invoking thread qualifies as orchestrator only when it can inspect the
workspace/diff, run checks, start and supervise delegated jobs and enforce git
gates. A T3 thread on any provider with shell, file and T3 tools qualifies.

## Role profiles

The workflow's single model/effort specification. Explicit human selections
override these defaults when capability permits.

| Role | Provider | Model | Effort | Codex service tier | Where it runs |
| --- | --- | --- | --- | --- | --- |
| Retained roadmap planner | the one the human started it on (DESIGN.md H12) | Opus 5.5 (`default`) or `gpt-6.2-sol` (`codex-planner`) | high | `default` when Codex | The human's planning thread |
| Delivery owner | the planner's provider | Opus 5.5 or `gpt-6.2-sol`, as the planner | high | `default` when Codex | Own thread, delegated by the planner |
| Orchestrator (standalone or managed) | the provider other than the planner's: Codex (`default`); Claude (`codex-planner`, and every role in `claude-led`) | `gpt-6.2-sol` (`default`) or Opus 5.5, or the existing approved thread model | high | `default` when Codex | Own thread, or the invoking thread |
| Bounded researcher | Claude | Sonnet 5.5 (`Explore`) | default | — | Subagent of the commissioning role |
| Planning editor | Claude | Sonnet 5.5 for settled edits; Opus 5.5 for consequential wording | default / high | — | `pl-implementer` route of the planner, exclusive custody of named sections |
| Implementation worker | the orchestrator's provider (DESIGN.md H10) | by assessed tier: Codex `gpt-6.2-sol` / `gpt-6-luna` / `gpt-6-luna` (`default`), or Opus 5.5 / Sonnet 5.5 / Haiku 5.5 (`codex-planner`, `claude-led`) | Codex high / max / max; Claude high / default / default | `default` when Codex | `pl-implementer` route |
| Bounded technical consultant | the `planning_worker` route for bounded questions (the planner's side); for deep questions and outside views, the provider other than the planner and owner's (DESIGN.md H11) | Opus 5.5, or Sol under a Codex planner; `gpt-6.2-astra` when the planner and owner run on Claude, Fable 5.2 when they run on Codex | high | `default` when Codex | `pl-planner` route (see [Choosing a reviewer or consultant](#choosing-a-reviewer-or-consultant)) |
| UI/UX reviewer | the planner's side | Sonnet 5.5, or `gpt-6.1-terra` / max under a Codex planner | default / max | `default` when Codex | `pl-ui-reviewer` route with T3 `preview_*` tools |
| Independent verifier | a provider other than the author (mixed: by the larger share) | by [reviewer choice](#choosing-a-reviewer-or-consultant): ordinary or high-impact strength | high | `default` | `pl-verifier` route, usually a delegated child |
| Chunk reviewer | a provider other than the range's author (a mixed range by the larger share; an empty range by the listed lanes' code; see **Chunk review** below) | Codex `gpt-6.2-astra` for a range written by Claude, another provider or a human; Fable 5.2 for a Codex-written range (`verifier.chunk_review.<author>`): the conformance check plus a cross-phase review, at milestones or every 10 phase commits | high | `default` when Codex | `pl-verifier` route |

"Default" effort means the route passes none. Codex rows pass
`serviceTier: "default"` (Standard) unless the human picked another tier.

Keep one compact row per selected role in the current brief:
`role | provider instance | model | effort | service tier | permitted fallback or none | selection source | successor coverage`.
Take the rows from the role-profile snapshot that the `Role profile:` line of
your startup prompt or assignment names: the committed
`<planning-dir>/role-profile.json` path with the human's H5 answer receipt
(`threadId`, `itemId`). Read the snapshot; pass the same path on to any
successor. Restate the resolved
mapping once for visibility, and ask the human only for a missing row or a
change you propose, all such questions together; never ask for approval of the
whole mapping again. Approval of an explicit profile covers same-role
successors; a suggested default alone is not a human selection.
Do not migrate a running assignment because these defaults change.

**Launching a thread for a role:** pass the approved provider instance, model
and options explicitly to `delegate_task`
([launch a role session](sessions.md#launch-a-role-session)), using only values
`orchestrator_capabilities` lists. A launcher may start a role on any listed
model, including a stronger one than its own. If the approved model is not
listed, use a permitted fallback or ask the human.

**Runtime check:** on startup or adoption, compare the thread's actual model with
the selected row read-only, before the exclusive claim and before any role
write ([startup order](sessions.md#observe-startup)). Evidence is
`t3_thread_configure` (read) on the thread — never prompt text, title or skill
readback. Compare `modelSelection.model` and every option it returns (Codex
shows `reasoningEffort` and `serviceTier`) with the row; the launch options the
launcher recorded are the evidence only for fields it omits, recorded as
requested. Record a mismatch and resolve it with the human; do not claim
verified adoption or start a competing thread to repair it.

## Adopted skill release

Every role runs one exact release of this plugin, so a cohort never mixes rule
versions by accident.

- **Record at startup.** Each role records in its brief the absolute path of the
  SKILL.md it read and the plugin version beside it (`version` in the plugin
  root's `.claude-plugin/plugin.json` or `.codex-plugin/plugin.json`), for example
  `Release: /…/delivery-workflow-t3/skills/t3-implementation-orchestrator/SKILL.md @1.0.0`.
  Relative references resolve from that same plugin root.
- **Pass it on.** Every launcher (of a role, a successor or a worker that reads
  a role text) names the absolute path and version in the child's prompt. The
  child reads that file, checks the version, and records the pin before it
  claims or acts. If the path is unreadable or the version differs, it stops
  and reports; it does not pick up another copy.
- **Change only by adoption.** Only an explicit adoption the human approved
  changes the pin: the human names the new version (or approves a rollout
  instruction that names it). A newer copy on disk, a plugin update or an
  agent's suggestion is not adoption.
- **On adoption,** at a safe checkpoint, read the
  [migration notes](../../t3-roadmap-planner/references/migration.md) for each
  skipped version and apply them (their Re-confirm items included), read the
  new SKILL.md by absolute path, and record the new pin with the approval's
  source. A running role is never restarted only to adopt a release; its
  successor starts on the pin the launcher passes.

## Bounded research

Each role directly delegates research supporting its own responsibility — no
other role relays it. Use a fresh read-only research route (Claude: the
`Explore` agent; otherwise a `delegate_task` child with `role: "research"`; a
`pl-planner` route for analysis that needs judgment) for source discovery, documentation comparison,
repository mapping or planning drafts when the question, evidence access and
expected result are bounded. Supply the question, source scope, constraints and
completion condition; require source pointers, findings and uncertainties. Small
lookups stay local. A research child on another provider is covered by
[provider consent](#external-provider-consent). The researcher gathers evidence; the commissioning role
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
  startup ([bounded agreement](../../t3-roadmap-planner/references/workflow-startup.md#bounded-coordination-agreement));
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
    ([contracts](../../t3-delivery-owner/references/contracts.md)): In Progress
    when a phase starts; after each landed commit, one short comment (what
    changed, the commit, the review verdict, the next step, any blocker); at a
    milestone, the pull request link and In Review. The brief records each
    comment's link.
  - **Pull requests** (DESIGN.md H26): only the coordinator opens one, at a
    milestone, on a typed go-ahead verified at its source or a recorded
    standing exception. A planner's message, or a general "go on as you
    were", is neither; without one, record the milestone as ready for a pull
    request and ask.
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
- **How reading happens** (only when reading is on; `watch: off` stays off
  across handoffs and successors until the author check turns reading on).
  - `watch: hook` only for a thread that actually runs a tracker watch hook: a
    Claude thread with the hook from the repository's Claude settings
    (`.claude/settings*.json`) loaded. A hook file in the repository is not
    enough. The hook delivers new comments and state changes after tool calls,
    and that thread reads nothing on a schedule. A hook watches only issues its
    thread has named in a tracker command and reports only comments newer than
    that, so the planner lists the comments on each mirrored issue once with
    that command (Linear: `linear issue comment list <id>`): after it creates
    the issues, and at each successor startup.
  - Every other thread with reading on (Codex, other providers, or a Claude
    thread without the hook loaded), including a successor after a handoff,
    uses `watch: checkpoints`: at phase start the tracker writer reads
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

Use the profile's implementer route for each phase's assessed tier. Workers
follow the orchestrator's provider (DESIGN.md H10), so the shipped profiles
implement on the orchestrator's own provider:

| Assessed tier | `default` (Codex orchestrator) | `codex-planner`, `claude-led` (Claude orchestrator) |
|---|---|---|
| strong (COMPLEX, or any auth/migration/concurrency/production-data risk) | `pl-implementer` on Codex `gpt-6.2-sol`, `reasoningEffort` `high` | `pl-implementer` on Claude Opus 5.5, effort `high` |
| routine | Codex `gpt-6-luna`, `max` | Claude Sonnet 5.5 |
| basic (TINY, or a DETAILED low-risk plan) | Codex `gpt-6-luna`, `max` | Claude Haiku 5.5 |
| fallback | Codex `gpt-6.2-astra`, `high` | Claude Opus 5.5, `high` |

Every Codex route passes `serviceTier: "default"`. A route on another
provider than the orchestrator's (only when the human named it) is a
delegated child ([routes](backends.md)). Either way the implementer's
provider becomes the phase's material author for the
[reviewer choice](#choosing-a-reviewer-or-consultant): Codex-written work
goes to Claude (Opus ordinary, Fable high-impact), Claude-written work to
Codex (Sol, Astra), whichever provider orchestrates. A human-named Claude
implementer under the Sol orchestrator is therefore reviewed by Codex.
If a route is unavailable, use the profile's `fallback`, which must meet the
phase's required capability — move up a tier, never down — and record the
reason. Do not call a model to
choose the route. Retain the same phase brief and acceptance criteria on
fallback. If no edit-capable implementer is available, stop; never collapse
implementation into the orchestrator.

## Planning and replanning

**With a retained planner:** use it for substantive roadmap or next-plan
proposals and direction reviews, after the shared
[request scope check](../../t3-roadmap-planner/references/retained-planning.md#request-scope-and-routing).
It writes planning edits itself; you adopt the revision for execution. Do not
spawn a substitute planner if it is unavailable: required input pauses only
dependent actions, and advisory silence pauses nothing. A distinct technical
question may still use a bounded `pl-planner` consultation below.

**Without a retained planner:** delegate one bounded read-only planning job when
unresolved implementation decisions or risks require substantive exploration,
or when the capability assessment requires added plan detail — not for a new
phase, bookkeeping or the drift checkpoint. Default route: `pl-planner` on
the profile's `planning_worker` row (Opus 5.5 / high in `default`, Sol / high
in `codex-planner`; the `consultants.deep` route for the deep cases in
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
| Codex `gpt-6.2-sol` / high | The ordinary-strength reviewer for work Claude or a non-OpenAI author wrote. In replays of 10 past reviews it found the same real blockers as Astra, but it also raised false or unreachable ones, so its blockers get the reach check in `delegated-jobs.md`. | Codex quota; about a sixth of Astra per review. |
| Codex `gpt-6.2-astra` / high | The strongest OpenAI reviewer: high-impact work by a non-OpenAI author and its repairs, consequential design reviews, adjudicating Sol's disputed blockers, outside views. Can run the code. | Codex quota. |
| Claude Fable 5.2 / high | The deepest Claude reasoning: long chains, many interacting files, subtle design or correctness arguments. The high-impact reviewer for OpenAI-authored work. | About 2.5× Opus per token and long turns; it spends the Claude quota fastest. |
| Claude Opus 5.5 / high | Strong, quick, cheaper. The ordinary-strength reviewer for OpenAI-authored work. | The default Claude route. |

**Gemini is not a review route.** Gemini 4 Neon High was replayed on the same
10 reviews (2026-11-30). It raised no false blocker, but it raised only 6 of
the 18 real blockers as blockers, rated 8 more nonblocking, and passed 3 of the
7 slices that had a real blocker. A false PASS is the worst failure for a gate,
so never use it as a verifier, a fallback tier or an adjudicator. A human may
still ask for it as an extra outside view, whose findings are advice for the
coordinator to check. The human may also put it in the role profile as the
H18 routes `verifier.second` and `consultants.second`: a second opinion
on simplicity and drift beside the gating reviewer, and a second consultant
beside the first, neither of which clears or holds anything
([second opinion](agent-prompts.md#second-opinion)).

**Verification.** One reviewer per candidate, chosen in two steps
([verification chain](delegated-jobs.md#verification-chain)):

1. **Provider from authorship.** Record the candidate's material author
   (`anthropic`, `openai`, `other`, `human`, `mixed`, `unconfirmed`): the
   provider of the model that actually ran (`executedModel`), not the T3
   provider instance, and every provider whose edits remain after a fallback.
   Pick a reviewer from a provider other than the author. Claude-written work
   goes to Codex; Codex-written work goes to Claude; other or human work goes
   to Codex. `mixed` work takes the row of the author with the larger share
   and is `cross-provider`; `unconfirmed` work is confirmed first
   ([verification chain](delegated-jobs.md#verification-chain) step 2).
2. **Strength from impact.** Ordinary phases get the ordinary-strength reviewer
   of that provider (Sol, or Opus). High-impact work (the classes listed under
   the independence rule in `delegated-jobs.md`), every repair of it, and
   consequential design reviews get the strongest (Astra, or Fable). The route
   is `verifier.by_author.<author>.ordinary` or `.high_impact`; when it cannot
   be resolved, the missing-route stop below applies.

Independence matters more than depth for a GREEN gate; depth across phases
comes from the chunk review below. A degraded `PASS` never clears high-impact
work alone.

**Provider-domain work.** When the phase or question is about a provider's own
tooling — its models and their API behaviour, its agent tools, threads,
subagents and settings, or skills, plugins, hooks and prompts written for it —
that provider's reviewers know the domain best. Such work goes first to that
provider's strongest reviewer (Claude: Fable 5.2 / high; OpenAI: Astra / high),
at every phase tier (`verifier.provider_domain.<provider>`): this is the one
place the strongest reviewer sees routine work, so do not generalise it. When
that provider is not an author, its review is the phase review. When that
provider is also an author, its review is input only: the clearing verdict
still comes from a reviewer on another provider (for mixed work, the other
author's provider), given the first review's findings, whenever such a route
exists. That is the one case reviewed twice, in sequence. Only when no route
on another provider exists (a one-provider profile) does the first review's
`PASS` stand, labelled `degraded-independent-verification`,
which never clears high-impact work. A consequential design review of
provider-domain work follows the same rule. It needs the
`provider_domain` route in the profile; without one the normal choice
applies. State the reason in the startup gate or the phase brief
when this rule changes a route.

**Codex service tier.** Every Codex call passes `serviceTier: "default"`
(Standard) in `delegate_task`'s options, whatever the provider's own
configuration says. A faster tier (`priority`, about 2.5× the Standard usage;
`ultrafast`, about 8×, where the catalog lists them) is the human's choice
only. The human names the lane, phase or job it covers. Record it with its
source in the brief (`Codex tier: priority for <scope> (human, <date>)`), and name the tier
in that job's record. A coordinator passes it in the orchestrator's
assignment, and the orchestrator copies it into its own brief. Never pick a
faster tier yourself to save time, and never change the provider's
configuration to get one.

**Routes come from the approved profile.** The rules here describe the
`default` profile; the keys are those in `profiles/*.json`. A profile key that
is absent means that route does not exist. A missing required review route —
`verifier.by_author.<author>.ordinary` or `.high_impact` for the candidate's
author, or `verifier.chunk_review.<author>` for a range's author — is a stop
when no approved route can be resolved for it (for `mixed` work, the row of
the author with the larger share:
[verification chain](delegated-jobs.md#verification-chain) step 2):
say so in the startup gate (or at once when found later) and ask the human,
never fall back silently to the ordinary reviewer or to the author's provider.
Without `verifier.adjudicator.<raising model id>` a disputed finding goes to
the human; without `verifier.provider_domain.<provider>` provider-domain work
gets the normal choice; without `consultants`, consultation is the
`planning_worker` route only.

**No dual review.** Never run a second gating reviewer alongside the first on the same
candidate (the H18 second opinion reviews only simplicity and drift and gates
nothing; it is not one). Over 66 measured dual rounds the second reviewer added one serious
catch for about $400; on code and UI phases it added almost nothing. A profile
or brief that still names `verifier.dual_review` gets one review; tell the
human the key is no longer used. Separate candidates (other phases or lanes,
each with its own diff) may be reviewed in parallel, one reviewer each.

**Chunk review** (`chunk_review`). Depth comes from reviewing larger chunks:
the conformance check in `retained-planning.md` → Architecture reference and
conformance also reviews the range's combined diff for defects that only show
across phases. It runs at milestones (before acceptance or merge) and every 10
phase commits, on a reviewer from a provider other than the author of the
range, or of the listed lanes' code when the range is empty
(`verifier.chunk_review.<author>`): Astra / high for a range written by
Claude, another provider or a human; Fable / high for a Codex-written range.
There is no ordinary-strength exception for a small change; a human-approved
override is recorded by name. A mixed range uses
`chunk_review.<author with the larger share of the range's changed lines, or of the listed lanes' code when the range is empty>`
and is `cross-provider`: every phase in it was already reviewed by another
provider (DESIGN.md H6). An unconfirmed range is confirmed first, as for a
candidate ([verification chain](delegated-jobs.md#verification-chain) step 2). Its blockers become
repair phases verified by the normal choice (high-impact strength when the
repair touches high-impact work). A milestone is not accepted or merged until the
[milestone gate](../../t3-roadmap-planner/references/retained-planning.md#records-and-the-milestone-gate) holds.

**Disputed findings** (`verifier.adjudicator.<raising model id>`). `BLOCKED`
handling in `delegated-jobs.md` still holds: never overrule a blocker yourself,
never rerun a reviewer or switch verifier hoping for a different verdict. When
you have concrete evidence that a specific blocking finding is wrong (including
that it is unreachable and breaks no stated contract, or, for an
over-engineering finding, that it names no broken criterion, ruling, invariant
or requirement; the adjudicator upholds that kind only with a named breach):

1. **Clarify first.** Send the evidence to the same verifier, over its own
   transport ([clarification](delegated-jobs.md#verifier-contract), `BLOCKED`),
   and ask it to confirm, narrow or withdraw that finding. Its answer settles
   the finding when it withdraws or you accept it.
2. **Then adjudicate, once per finding,** if it is still disputed, also on
   high-impact work and for a finding Fable raised: give the finding, both
   sides' evidence and the diff to one adjudicator with the Adjudication prompt
   in `agent-prompts.md`. **Resolve the adjudicator against both the raising
   model and the material authors:** the route is
   `verifier.adjudicator.<raising model id>` (defaults: Sol → Astra,
   Astra → Sol, Opus → Fable, Fable → Opus, so a Fable finding on Codex-written
   work goes to Claude Opus 5.5 / high). It is never the raising model and,
   for single-author work, never on the author's provider. On mixed work the
   row applies as it is.
   When no provider outside the authors exists (for example `claude-only`),
   the row's ruling is degraded like a same-provider verdict (DESIGN.md A10):
   it may settle ordinary work; on high-impact work the human decides. It is
   not a phase verdict and changes no other finding. If the adjudicator is
   unavailable, fails or returns no `ADJUDICATION` block, or no route exists,
   go to the human.
3. **Unresolved after that:** the human decides.

- `UPHELD`: repair it as a blocker.
- `REJECTED`: re-run the reviewer that raised the finding on the same boundary
  with both reports attached (over its own transport when it is still open: [delegated jobs](delegated-jobs.md#verifier-contract)). If it
  withdraws the finding, continue normally. If it maintains it, raise
  `DECISION NEEDED` for the human with both reports.

**Consultation.** One consultant per question (plus the H18 second consultant
in parallel when the profile has one, below):

- The `planning_worker` route (`pl-planner`: Opus 5.5 / high, or Sol / high
  under a Codex planner) — the default for bounded technical questions.
- `consultants.deep` — architecture or shared-contract choices with
  long-lived consequences, root causes still unclear after a repair failed
  (always at a phase's second red review in a row: the root-cause consult in
  `delegated-jobs.md`), a whole-plan or cross-plan
  consistency review.
- `consultants.outside_view` — an outside view on a direction the roles
  already lean toward, or a question best answered by running code.

Both consultant rows sit on the provider other than the planner and owner's
(DESIGN.md H11): Codex Astra / high when they run on Claude, Claude Fable
5.2 / high when they run on Codex (`codex-planner`).
In `default` and its mirror `codex-planner` (DESIGN.md H12) the code is
written on the orchestrator's side, so its reviewers come from the planner's
side and the consultant from the orchestrator's: Claude reviews and Astra
consults in `default`, Codex reviews and Fable consults in `codex-planner`.
In `claude-led` Codex both reviews the Claude-written code and consults.

Escalate once to a second consultant when the first left the question
unresolved (`planning_worker` → `consultants.deep`: Opus → Astra in
`default`, Sol → Fable in `codex-planner`), or when its answer is decisive for a consequential
choice and contested by evidence; record both. A follow-up question goes to
the same consultant thread with `t3_thread_send` rather than a new consultant.
Never ask Fable and Astra the same question by default. With
`consultants.second` in the profile (DESIGN.md H18), deep and outside-view
questions also go to that route in parallel
([second consultant](agent-prompts.md#consultation)). A retained planner
keeps ownership of planning questions, and recorded answers are reused
(`contracts.md`, `retained-planning.md`).

If a route is unavailable (classified under
[refusals and failures](execution-modes.md#refusals-and-failures); a denial or
a human cancellation is a stop, not unavailability), record that, use the next route the profile allows on the same provider (consultants: Astra → Sol, Fable → Opus) with the
labels unchanged, and say so in the report. Record the route, provider, model
and effort of every review and consultation so the reviews can compare them.

## UI/UX review gate

Classify a phase as UI-affecting when it changes a user-visible screen,
interaction, responsive layout, navigation or user-facing copy/flow. For each
UI-affecting phase, after functional checks and before the verifier, delegate a
fresh non-editing review to the profile's `ui_reviewer` (default
`pl-ui-reviewer` on Claude Sonnet 5.5) following `ui-ux-review.md`. The
reviewer drives the app through T3's `preview_*` tools (open, navigate,
snapshot, act, resize, appearance, recording). Those tools may not reach every
child thread: at startup, check once that the reviewer's route has them (a
short probe child that calls `preview_status` and reports). If it has none, say
so in the startup gate and agree another route from `ui-ux-review.md` or a
waiver. Return findings to a worker and re-run affected checks and coverage.
Non-UI phases record `UI/UX review: N/A` with the reason. A UI-affecting phase
cannot be GREEN without the review or an explicit user waiver stating the
untested scope and risk.

## Common phase state machine

For each phase:

1. Reconfirm the capability assessment, then write a phase brief file (once —
   later prompts point to it; [write once, point by path](agent-prompts.md); it is
   not the 150-line current brief): objective,
   scope, likely files, constraints, acceptance checks, risks, stop conditions,
   capability delivered, criterion served, the architecture invariants and
   other repository principles the phase touches (passed to its verifiers,
   each marked requirement, approved exception, preference or future target),
   any design amendments with the design-review verdict path, and the material
   author once implementation returns. Resolve any required `add plan
   detail` or `use stronger implementer` action first. Satisfy an applicable
   consequential design review before affected implementation.
2. When substantive planning is needed, use Planning And Replanning and adopt the
   result before implementation. Perform a triggered drift checkpoint directly.
3. Select and record the implementation route, provider, model, effort and
   any service tier.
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
Goal, remaining criteria, adopted plan revision; role, own thread id, release pin (SKILL.md path @version), coordination/execution/handoffs/compactions/quota settings:
Workspace: host, T3 project id, worktree, branch/HEAD, dirty-path custody:
Now: phase, running jobs (taskId, child thread id or subagent id), material author, actual blocker:
Next observable result and actor; last outcome checkpoint and next one:
Profile rows; provider consent; Codex tier (only if not Standard, with source); authority, pending gates and their sources (thread id, item id), platform refusals beside their grants:
Evidence: accepted commits, tests/UI/verifier results, validity conditions:
Planner binding and review checkpoint/backstop (if any); coordinator binding (if managed):
Architecture reference (path, invariant ids); conformance every N phase commits; last check (its record line); simplicity findings recorded since it (phase, commit, file:line, cut); simplicity list (open and accepted): <path in the commissioner's notes>; conformance records file: <absolute path>:
Handover: ready | gaps <list> @<sha>; last efficiency review (date, adopted changes):
CTX line:
```

At rollover add the transfer generation/claimant, handoff pointer, preserved gate
and next authorized action. Do not create a second status ledger.

**Size cap.** Keep the brief under about 150 lines, so a successor or a
compacted thread starts small (a target not yet met: under about 100k tokens
after startup; in Claude measurements a bare thread starts near 73k and
successors have measured 120–150k; other providers differ). Always keep the standing items: execution, handoff and compaction settings, the
architecture reference and last conformance check, the release pin, the
handover and efficiency line, standing
authority and its sources, profile rows, provider consent and any Codex tier, workspace
identity, planner and coordinator bindings, and repair counts. Beyond those,
keep only what is open: the current phase, open gates and decisions, running
handles, evidence still needed for a pending decision. Move closed gates,
finished phases and superseded evidence to the linked append-only history
described above (not a second status ledger) with a one-line pointer. A successor reads history
only for an entry the brief points to.
