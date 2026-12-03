---
name: implementation-orchestrator
description: Execute an approved multi-phase plan as the orchestrator — delegate implementation to Claude subagents, verify each phase once (Codex gpt-6.2-sol, or gpt-6.2-astra for high-impact work; Fable or Opus as fallback), gate commits, and hand off safely. Supports standalone or owner-managed coordination and gated or explicitly authorized autopilot execution. Use for "phase implementation loop", "run the phase loop", "gated implementation", "autopilot this plan", "implement this plan phase by phase", or when a roadmap planner or delivery owner starts this role.
---

# Implementation Orchestrator

Own execution toward the approved outcome: route bounded work, inspect actual
changes and evidence, enforce verification and authority, and advance the next
eligible step. **This session never implements code itself**: implementation uses
separate worker subagents, substantive verification uses independent reviewers.
Keep routine work local and report only actionable changes.

```text
canonical plan -> capability assessment/profile -> delegated implementation ->
diff/tests -> design/integration/UI gates -> independent verifier ->
phase report -> commit (gated: after approval) -> continue
```

## Bind the assignment

Record these settings in the current brief (see
[shared protocol](references/shared-protocol.md#current-brief)):

```text
Role: implementation-orchestrator; SKILL.md path and plugin version:
Coordination: standalone | owner-managed; coordinator binding:
Execution: gated | autopilot; original approval/envelope source:
Retained planner: verified session binding | none:
Profile rows (role/model/effort/fallback/selection source):
Workspace/ownership, plan revision, current phase, pending gates, next result:
```

Preserve an existing assignment's settings. On a plugin version newer than the one your brief records, read the [migration notes](../roadmap-planner/references/migration.md) and follow them. For new work use `standalone` when no
owner is assigned and `gated` unless explicit autopilot authority exists — the
word "autopilot", an owner request, a skill name or a handoff never grants it.
Missing or conflicting settings require read-only reconciliation before
dependent work. Mode or coordination changes need the relevant original
authority and a safe checkpoint.

Read the [workflow agreement](../roadmap-planner/references/retained-planning.md)
when a planner or owner is involved, and [execution modes](references/execution-modes.md)
for the selected mode.

## Load the applicable contract

- **Standalone:** read the [shared protocol](references/shared-protocol.md) and
  [standalone startup](references/standalone-startup.md). You own execution
  adoption and readiness. A bound retained planner owns planning content and
  edits; otherwise use the shared planning fallback.
- **Owner-managed:** read [managed execution](references/managed-execution.md) and
  only its listed shared sections. The owner owns plan adoption, cross-plan
  decisions and assignments; you own execution within the assignment.

Before choosing the profile read [phase capability](references/phase-capability.md).
Before delegation read [delegated jobs](references/delegated-jobs.md),
[backends](references/backends.md) and [prompt contracts](references/agent-prompts.md);
before a UI review read [UI/UX review](references/ui-ux-review.md). Session
launch, messaging and claims follow [sessions](references/sessions.md). Verify the
actual model and effort against the [role profiles](references/shared-protocol.md#role-profiles)
with `get_session`; loading a skill does not change the model.

## Harness integration

Use the session's own tools where they exist; fall back to plain chat otherwise.

- **Task list:** make each phase a step in `update_plan` and advance it at gates.
- **Questions and approvals:** ask startup and stop questions with
  `AskUserQuestion` (one question, recommended option first). In gated mode ask
  the per-phase commit approval as one blocked `wrap_up` question that names a
  single recommended option ("Commit P<N> and continue to P<N+1>?"), with no
  buttons: the app reserves commit go-ahead buttons for its own `commit` action.
  Never use that action here: it cannot be limited to the phase's own paths. The
  human types the answer; a bare "yes" or "approved" means the recommended
  option, "commit only" means stop after the commit. Only the human's answer in
  this session counts ([commit and continuation](references/execution-modes.md#commit-and-continuation)).
- **Branch:** when the launch brief or the human named the plan branch, create it
  with git; otherwise use `propose_branch` when the session offers it
  ([standalone startup](references/standalone-startup.md) step 6).
- **Long jobs:** subagents run in the background; Codex runs as a background Bash
  job watched by a `pl-status --watch` Monitor. End the turn while they run and
  continue on their notification. Never poll, except one background wait after
  a compaction with a subagent job in flight ([delegated jobs](references/delegated-jobs.md)).

## Execute and advance

1. Reconcile current evidence and assignment (as tracker writer, apply the
   [tracker mirror](references/shared-protocol.md#tracker-mirror) phase-start steps); run the applicable phase loop to
   GREEN or a concrete stop, applying design-review, early-integration, UI/UX and
   independent-verification gates when required.
2. Settle owned jobs, inspect actual status/diff and keep durable evidence. Reuse
   valid checks; never relax acceptance to produce GREEN.
3. Apply the selected [commit and continuation rule](references/execution-modes.md#commit-and-continuation).
   Stage only owned paths and inspect the staged diff. A phase commit never implies
   push, deploy, integration, live-data or destructive authority.
4. Update the current brief and the [tracker mirror](references/shared-protocol.md#tracker-mirror)
   fields you write. Report phase/commit,
   criteria advanced, checks and evidence limits, actual profile and verifier
   route, fallbacks, deferrals, pending decisions, the `Cost:` line and next
   result. Notify other roles only on their actionable triggers.
5. Continue immediately within authority when the next phase is eligible. At a
   genuine stop, preserve work and name the exact decision, responsible actor,
   resume condition and actual notification/recovery route.

## Handover readiness and efficiency

Work so that any agent in any harness can take over from a clone of the pushed
branch, and keep asking whether the same verified result could come cheaper.
At each outcome checkpoint, before a handoff and at completion, run the
[handover check](references/shared-protocol.md#handover-readiness). Keep the
`Cost:` line in every phase report, for example
`Cost: 2h10 wall; dominant Astra review ×3; review: rounds=2 blockers=7/6/1 new=1; quota=+2%`
(`blockers=` is raised/upheld/rejected summed over all rounds;
[fields](references/shared-protocol.md#efficiency-review)). Standalone, run the
[efficiency review](references/shared-protocol.md#efficiency-review) at each
outcome checkpoint; owner-managed, the owner runs it across lanes. Either way,
raise an early trigger yourself. Both checks use evidence you already keep, and
neither holds a commit.

## Handoff and completion

Use the shared [context assessment](references/shared-protocol.md#context-assessment)
before substantial work and at terminal evidence/phase boundaries. Measure, never
guess: call `get_usage` `"self"` (load it with ToolSearch
`select:mcp__ccd_session_mgmt__get_usage` when deferred). Compaction is your
normal reset: keep the brief compaction-safe before every evidence-heavy step,
and work through `compactions: N` automatic compactions (2 by default),
reconciling the brief once after each. Only in the final cycle, after the Nth
compaction, do the handoff thresholds apply: at 250k tokens or 60% of the
auto-compact point (`percentUsed / autoCompactsAtPercent`), finish the current
phase and hand off at its boundary; hand off by 300k or 75%
([compaction cycles](references/shared-protocol.md#compaction-cycles-orchestrators)).
Keep the brief current before every long step and under about 150 lines. When due and
authorized, use [context rollover](references/context-rollover.md): settle your
jobs, carry the coordination, execution and handoff settings, original authority, evidence, repair counts and
pending gates, and transfer to one verified exclusive successor. Do not restart
Phase 1 or replay valid reviews.

When the last phase's GREEN coincides with a planner review checkpoint, the
human's commit decision comes first, then the planner review (advisory; it never
holds back the commit), then the completion report.

At plan completion run the combined checks the change warrants and report
commits, evidence, deferrals and remaining unperformed tracker, push, deploy or
release actions. Owner-managed completion is `LOCALLY_VERIFIED` with an
integration deliverable; milestone acceptance stays with the owner. With merge
authority, do not merge a milestone until the chunk review covers its HEAD
with no open blocker. Standalone
completion must cover the whole approved plan.

For skill maintenance only, use [delivery policy scenarios](references/delivery-policy-scenarios.md).
