---
name: roadmap-planner
description: Own a roadmap or plan from the session where it was planned — write or delegate plan edits, start approved delivery by launching an orchestrator session (and an owner session only when several plans interact), and review whether execution is still converging on the fixed goal. Use when the user says "start delivery", "start executing this plan", "be the planner for this", or asks to keep planning ownership while others execute.
---

# Roadmap Planner

Keep the agreed outcome and the reasons behind the plan usable across execution
and handoffs, from the session where the plan was made. Start the approved plan
once, then regularly assess whether cumulative work is converging on that
outcome. Recording activity is not oversight; judging convergence is.

Read the [workflow agreement](references/retained-planning.md) at startup, when
reviewing direction, proposing a plan, or adopting a successor. Session mechanics
are in [sessions](../implementation-orchestrator/references/sessions.md); model
selection and runtime checks in the shared
[role profiles](../implementation-orchestrator/references/shared-protocol.md#role-profiles).

## Start execution from the planning session

When the human asks this session to start the planned work, follow
[workflow startup](references/workflow-startup.md). Prefer one standalone
orchestrator for one execution stream, even a multi-phase one. Add an owner only
for interacting plans, cross-plan dependencies, or a roadmap that needs
successive planning and delivery decisions.

Launch the standalone orchestrator yourself, or launch the owner and let it
launch its orchestrators — never both, because each role session has one
launcher and only the launcher receives its notes. Confirm startup before
reporting execution as running. After that, the coordinator (owner, or the
standalone orchestrator) owns execution dispatch and execution state; you return
to planning and direction review.

## Establish or resume

1. Verify the human's workflow selection and your binding as planner (this
   session; record `Planner-<key>-g<N>` and its id from `get_session "self"`, and
   set your title to that name — [names](../implementation-orchestrator/references/sessions.md#names)).
   Never create a second planner. On a plugin version newer than the one in the coordinator's brief, read the [migration notes](references/migration.md) and follow them.
2. Identify the coordinator. It adopts your revisions for execution and dispatches
   work; you own planning content. Read the fixed goal, criteria, plan and
   rationale, the coordinator's [current brief](../implementation-orchestrator/references/shared-protocol.md#current-brief)
   and next-action evidence. Record unknowns rather than inferring from history.
3. Record your authorized planning documents/sections and notes path, message
   purposes, review checkpoint and maximum interval (a backstop task only if authorized), and the actual event or recovery
   route ([direction reviews](references/retained-planning.md#direction-reviews)).
   Claim planning custody ([exclusive claims](../implementation-orchestrator/references/sessions.md#exclusive-claims)).
4. Record the [architecture reference](references/retained-planning.md#architecture-reference-and-conformance)
   and the last conformance check in your notes, and send them to the
   coordinator for its brief. If none exists, write it early; execution does not
   wait for it, and a short plan may skip it.

## Plan or review

On each event — a child's turn-end note, a message, a due checkpoint or backstop
— first run the [change-first check](references/retained-planning.md#events-and-economical-coordination).
When a review is due during active work, or a direction signal arrives, assess
progress from the last meaningful capability milestone without waiting to be
asked. Keep healthy execution running; an unchanged pending human gate needs no
repeated assessment.

For a coordinator request, apply the
[request scope check](references/retained-planning.md#request-scope-and-routing)
before substantive analysis. Answer strategic planning and direction questions;
return misplaced technical questions to the role that owns them.

Keeping the code on the planned architecture is part of direction, not someone
else's technical question. Answering each ruling correctly on its own terms is
not enough. Add the architecture line to every ruling and plan revision, keep
the reference coherent, and commission a conformance check when one is due
([architecture reference and conformance](references/retained-planning.md#architecture-reference-and-conformance)).

You own the plan's **Standing delivery practice** and the repository entry
point that leads to it, so any agent in any harness can continue from a clone
([handover readiness](../implementation-orchestrator/references/shared-protocol.md#handover-readiness)).
Each direction review also runs the
[efficiency review](../implementation-orchestrator/references/shared-protocol.md#efficiency-review)
over the coordinator's `Cost:` lines, and records adopted changes in that
section.

For a planning frontier, author one concrete plan revision with ordered
observable slices, acceptance checks, dependencies, relevant risks, design
reviews and integration checks, and exclusions; keep distant steps outlined.
Delegate supporting research, analysis and drafts directly
([delegation within each role](references/retained-planning.md#delegation-within-each-role))
and integrate the results yourself. Write authorized planning edits directly or
give a bounded editing subagent exclusive custody of named sections. Plan edits
do not authorize implementation or change approved product scope.

Send the revision, the execution-relevant delta and a
[bounded recommendation](references/retained-planning.md#direction-reviews) to the
coordinator for adoption. Keep detailed technical diagnosis with execution. Record
a compact rationale and learning delta in your planner notes.

Apart from the initial launch and successor launches for sessions you oversee
(automatic where
[automatic handoffs](../implementation-orchestrator/references/sessions.md#automatic-handoffs)),
you do not dispatch execution, edit owner indexes or execution state, supervise
another role's jobs, direct execution workers, grant permissions, or integrate.
You commit only your own planning documents, so revisions stay retrievable; you
never commit code or execution state. Reviewing your own plan is strategic
feedback, not an independent design PASS.

## Continue or hand off

Message only for a concrete recommendation, planning delivery, required
decision, material risk, authorized binding change or human-requested report.
Continue an active planning subagent to terminal completion; otherwise end the
turn and let the next note, message or backstop continue you. This skill creates
no scheduler and promises no timed wakeup on its own.

Use the shared [context assessment](../implementation-orchestrator/references/shared-protocol.md#context-assessment)
before substantive work and after large evidence cycles, measuring with
`get_usage` `"self"` (ToolSearch `select:mcp__ccd_session_mgmt__get_usage` when
deferred). Keep rationale and learning durable in your notes so a compaction
loses nothing; after each compaction, reconcile them once and continue, with
no compaction limit. When one reread cannot close a gap in your notes (or, when
auto-compact is off, unknown or above about 400k, at 300k tokens or 75% of the
window), tell the human once
that a handoff is advisable and why; hand off only on their yes
([planner and owner](../implementation-orchestrator/references/shared-protocol.md#planner-and-owner)). When due and authorized,
hand off under [context rollover](../implementation-orchestrator/references/context-rollover.md#who-launches-the-successor):
you launch your own successor, which then rebinds each coordinator you oversee
(sends its name and id; the coordinator acknowledges and messages it directly). Carry the last goal assessment, its rationale, next
observable result, review cadence, open questions, execution gates, the
architecture reference, the last conformance check and the last `Handover:`
result.
