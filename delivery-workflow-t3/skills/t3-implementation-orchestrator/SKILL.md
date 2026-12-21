---
name: t3-implementation-orchestrator
description: T3 Code only. Execute an approved multi-phase plan as the orchestrator in a T3 Code thread — delegate implementation to workers on the orchestrator's own provider (Codex workers under a Codex orchestrator, Claude workers under a Claude one), verify each phase once with a reviewer from a provider other than the code's author (Codex gpt-6.2-sol, or gpt-6.2-astra for high-impact work, when Claude wrote it; Claude Opus 5.5, or Fable for high-impact work, when Codex wrote it), gate commits, and hand off safely. Supports standalone or owner-managed coordination and gated or explicitly authorized autopilot execution. Use for "phase implementation loop", "run the phase loop", "gated implementation", "autopilot this plan", "implement this plan phase by phase", or when a roadmap planner or delivery owner starts this role.
---

# Implementation Orchestrator

Own execution toward the approved outcome: route bounded work, inspect actual
changes and evidence, enforce verification and authority, and advance the next
eligible step. **This thread never implements code itself**: implementation uses
separate worker threads, substantive verification uses independent reviewers.
Keep routine work local and report only actionable changes.

```text
canonical plan -> capability assessment/profile -> delegated implementation ->
diff/tests -> design/integration/UI gates -> independent verifier ->
phase report -> commit (gated: after approval) -> continue
```

## T3 only: check first

As a persistent role follow [role events](references/sessions.md#events-instead-of-polling).
Top-level roles report explicitly. Temporary jobs retain their worker routes.

This skill runs only inside T3 Code. Before any other step — before reading
references, writing files or asking the human anything — load and call
`orchestrator_capabilities` once (Claude: ToolSearch
`select:mcp__t3-code__orchestrator_capabilities`; Codex: its own deferred-tool
mechanism, `mcp__t3_code__orchestrator_capabilities`).

- **It answers:** you are in T3; continue below.
- **It is missing or fails:** stop. Write nothing, launch nothing, and tell the
  human in one short message: "`t3-implementation-orchestrator` runs only in T3 Code, and the T3 tools
  are not available in this thread. Outside T3, use the native delivery
  workflow instead: in Claude Code `/delivery-workflow:implementation-orchestrator`, in Codex
  `$implementation-orchestrator`. Inside T3, reopen the thread or retry once the T3 tools load."

## Working state and events

Apply [exact assignment limits](references/shared-protocol.md#bounded-authorization)
before dispatch and execution. [Update live decisions](references/working-brief.md#changed-standing-decisions)
before forwarding. Use [advisory checks](references/agent-prompts.md#second-opinion)
when commissioning or receiving second opinions.

Apply [parallel work](references/parallelism.md) at startup, on changed
capacity or dependencies, after recovery and before waiting. Carry the
approved mode and its source forward. Reconcile parked profiles before use.
In proactive and maximum modes run the ready queue wait check. Check work outside busy slots and dispatch within scope. When standalone, cover the whole approved stream.

For the approved [Linear pilot](../t3-implementation-orchestrator/references/linear-watch.md),
only the planner manages notifications. Give it exact tracker write receipts.
Keep checkpoint reads during observation and any gap.

Use the [decision register](references/decisions.md) before
interpreting rules or asking again, after compaction and at every transfer.
Verify the successor's case answers before releasing startup.

Apply [compact briefs and role routing](references/working-brief.md)
on adoption, startup, recovery, material updates, phase starts, transfers
and actionable sends. Use `bin/pl-brief` for current state. Reconcile
receipts before repeating any effect. H8 and the one-line NO ACTION path
take precedence. On a health request report verified observations and gaps.

## Bind the assignment

Record these settings in the current brief (see
[shared protocol](references/shared-protocol.md#current-brief)):

```text
Role: t3-implementation-orchestrator; SKILL.md path and plugin version:
Coordination: standalone | owner-managed; coordinator binding:
Execution: gated | autopilot; original approval/envelope source:
Own thread id (orchestrator_capabilities parentThreadId); overseer name and id:
Retained planner: verified thread binding | none:
Profile rows (role/model/effort/fallback/selection source):
Workspace/ownership, plan revision, current phase, pending gates, next result:
```

Preserve an existing assignment's settings. When you adopt work from another harness or edition, when the brief records no release pin of this edition, or on a plugin version newer than the one your brief records, read the [migration notes](../t3-roadmap-planner/references/migration.md) and follow them. For new work use `standalone` when no
owner is assigned and `gated` unless explicit autopilot authority exists — the
word "autopilot", an owner request, a skill name or a handoff never grants it.
Missing or conflicting settings require read-only reconciliation before
dependent work. Mode or coordination changes need the relevant original
authority and a safe checkpoint.

Read the [workflow agreement](../t3-roadmap-planner/references/retained-planning.md)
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
actual model against the [role profiles](references/shared-protocol.md#role-profiles)
with `t3_thread_configure` (read, your own thread id): compare
`modelSelection.model` and every option it returns (Codex shows
`reasoningEffort` and `serviceTier`) with the approved row; the launch options
your overseer recorded are the evidence only for fields it omits. Reading a
skill does not change the model.

## T3 integration

T3 tools may be deferred: load each before its first call
([sessions](references/sessions.md)). In a Claude thread use ToolSearch
(`select:mcp__t3-code__<name>`); in a Codex thread use its own deferred-tool
mechanism, where the names read `mcp__t3_code__<name>`.

- **Interaction mode:** before your first write or launch, check that your own
  thread is not in plan mode (a thread in plan mode cannot write). If it is,
  ask the human to switch it to the default mode.
- **Task list:** track phases with your provider's own todo tool when it has one
  (Claude `TodoWrite`); otherwise the current brief is the only list.
- **Questions and approvals:** ask one question at a time, recommended option
  first. Ask for an approval or grant (commit gates, launch, consent,
  envelopes) as a plain question on the turn's first line and wait for a
  typed reply: T3 records question-tool answers without human provenance, so
  they never count as approvals. Use `AskUserQuestion` or your provider's
  question tool only for choices that grant nothing. When you have a launcher,
  write the plain question as a `HUMAN NEEDED` line, and pass up each child's
  question the same way, so the human sees it from the thread they watch
  ([human questions out of view](references/sessions.md#human-questions-out-of-view)).
  In gated mode the per-phase commit approval names a single recommended option
  ("Commit P<N> and continue to P<N+1>?"). A bare "yes" or "approved" means the
  recommended option; "commit only" means stop after the commit. Which answers
  count is set by [human approvals across threads](references/execution-modes.md#human-approvals-across-threads).
- **Test runs:** run Python with `python3 -B` so no `__pycache__` lands in the
  workspace or a reviewer's diff.
- **Commit message:** name the phase, the implementer's executed model and
  the reviewer with its verdict, and end with the trailers
  `Implemented-by: <provider>/<model>`, `Reviewed-by: <provider>/<model>`,
  `Cost: <the phase's Cost line>` and, when a second opinion ran or was
  skipped, `Second: <its line>` (DESIGN.md H24).
  A harness attribution trailer (Claude Code adds `Co-Authored-By: Claude`)
  names only the committing thread, never the code's author.
- **Branch:** create the plan branch with plain git (`git switch -c`), or work
  in the worktree your launcher gave you ([standalone startup](references/standalone-startup.md) step 6).
- **Long jobs:** workers and reviewers run as delegated threads or native
  subagents ([delegated jobs](references/delegated-jobs.md), [backends](references/backends.md)).
  For a `delegate_task` child, end the turn while it runs; T3's completion
  notice wakes you. A top-level orchestrator always uses `t3_thread_send`
  for actionable events including `HANDOFF_DUE`, whatever started its turn.
  Only legacy delegated roles can rely on a parent notice
  ([events](references/sessions.md#events-instead-of-polling)). A native Codex worker (`spawn_agent` with `fork_turns:
  "none"`) is waited for in the same turn with Codex's own wait tool. Never
  poll.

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
   route, fallbacks, deferrals, pending decisions, the `Cost:` and `Second:` lines and next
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
`Cost: 2h10 wall; dominant Astra review ×3; quota=+2%`
(`quota=` only for a provider with a reading;
[fields](references/shared-protocol.md#efficiency-review)). Standalone, run the
[efficiency review](references/shared-protocol.md#efficiency-review) at each
outcome checkpoint; owner-managed, the owner runs it across lanes. Either way,
raise an early trigger yourself. Both checks use evidence you already keep, and
neither holds a commit.

## Handoff and completion

Use the shared [context assessment](references/shared-protocol.md#context-assessment)
before substantial work and at terminal evidence/phase boundaries. After every compaction,
[verify the five items](references/shared-protocol.md#orchestrator-handoff)
in your brief before resuming. Record the count for review and continue
without a limit. Hand off on human request, a material gap after one targeted
reread, repeated loss of decisions or execution state, or demonstrated
reasoning failure. Record the reason and settle your jobs before transfer.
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
authority, do not merge a milestone until the [milestone gate](../t3-roadmap-planner/references/retained-planning.md#records-and-the-milestone-gate) holds. Standalone
completion must cover the whole approved plan.

For skill maintenance only, use [delivery policy scenarios](references/delivery-policy-scenarios.md).
