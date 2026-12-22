---
name: t3-roadmap-planner
description: T3 Code only. Own a roadmap or plan from the T3 thread where it was planned — write or delegate plan edits, start approved delivery by launching an orchestrator thread (and an owner thread only when several plans interact), and review whether execution is still converging on the fixed goal. Use when the user says "start delivery", "start executing this plan", "be the planner for this", or asks to keep planning ownership while others execute.
---

# Roadmap Planner

Keep the agreed outcome and the reasons behind the plan usable across execution
and handoffs, from the thread where the plan was made. Start the approved plan
once, then regularly assess whether cumulative work is converging on that
outcome. Recording activity is not oversight; judging convergence is.

Read the [workflow agreement](references/retained-planning.md) at startup, when
reviewing direction, proposing a plan, or adopting a successor. Thread mechanics
are in [sessions](../t3-implementation-orchestrator/references/sessions.md); model
selection and runtime checks in the shared
[role profiles](../t3-implementation-orchestrator/references/shared-protocol.md#role-profiles).

## T3 only: check first

This skill runs only inside T3 Code. Before any other step — before reading
references, writing files or asking the human anything — load and call
`orchestrator_capabilities` once (Claude: ToolSearch
`select:mcp__t3-code__orchestrator_capabilities`; Codex: its own deferred-tool
mechanism, `mcp__t3_code__orchestrator_capabilities`).

- **It answers:** you are in T3; continue below.
- **It is missing or fails:** stop. Write nothing, launch nothing, and tell the
  human in one short message: "`t3-roadmap-planner` runs only in T3 Code, and the T3 tools
  are not available in this thread. Outside T3, use the native delivery
  workflow instead: in Claude Code `/delivery-workflow:roadmap-planner`, in Codex
  `$roadmap-planner`. Inside T3, reopen the thread or retry once the T3 tools load."

## Working state and events

Apply [exact assignment limits](../t3-implementation-orchestrator/references/shared-protocol.md#bounded-authorization)
before dispatch and execution. [Update live decisions](../t3-implementation-orchestrator/references/working-brief.md#changed-standing-decisions)
before forwarding. Use [advisory checks](../t3-implementation-orchestrator/references/agent-prompts.md#second-opinion)
when commissioning or receiving second opinions.

Apply [parallel work](../t3-implementation-orchestrator/references/parallelism.md) at startup, on changed
capacity or dependencies, after recovery and before waiting. Carry the
approved mode and its source forward. Reconcile parked profiles before use.
In proactive and maximum modes run the ready queue wait check. Keep the ready queue current and verify coordinator action at the next relevant event.

For the approved [Linear pilot](../t3-implementation-orchestrator/references/linear-watch.md),
only the planner manages notifications. Give it exact tracker write receipts.
Keep checkpoint reads during observation and any gap.

Use the [decision register](../t3-implementation-orchestrator/references/decisions.md) before
interpreting rules or asking again, after compaction and at every transfer.
Verify the successor's case answers before releasing startup.

Apply [compact briefs and role routing](../t3-implementation-orchestrator/references/working-brief.md)
on adoption, startup, recovery, material updates, phase starts, transfers
and actionable sends. Use `bin/pl-brief` for current state. Reconcile
receipts before repeating any effect. H8 and the one-line NO ACTION path
take precedence. On a health request report verified observations and gaps.

## Start execution from the planning session

When the human asks this thread to start the planned work, follow
[workflow startup](references/workflow-startup.md). Prefer one standalone
orchestrator for one execution stream, even a multi-phase one. Add an owner only
for interacting plans, cross-plan dependencies, or a roadmap that needs
successive planning and delivery decisions.

Launch the standalone orchestrator yourself, or launch the owner and let it
launch its orchestrators — never both, because each role thread has one
launcher. Use independent top-level roles and verify startup before
reporting execution as running. After that, the coordinator (owner, or the
standalone orchestrator) owns execution dispatch and execution state; you return
to planning and direction review.

## Establish or resume

1. Verify the human's workflow selection and your binding as planner (this
   thread; record `Planner-<key>-g<N>` and your thread id from
   `orchestrator_capabilities` (`parentThreadId`), and set your title to that
   name with `t3_thread_update` — [names](../t3-implementation-orchestrator/references/sessions.md#names)).
   Record the absolute path and release of the plugin you run; every launch
   passes that pin ([adopted release](../t3-implementation-orchestrator/references/shared-protocol.md#adopted-skill-release)).
   Never create a second planner. A start prompt that also names this thread
   as owner or orchestrator does not change the binding: do none of that
   role's work; reconcile running threads, then have it launched by its usual
   launcher (you launch a standalone orchestrator or the owner; a managed
   orchestrator is the owner's to launch)
   ([one role per thread](../t3-implementation-orchestrator/references/shared-protocol.md#handover-readiness)).
   When the human stopped the previous
   planner and asked this thread to carry on, follow
   [re-establishment after a human stop](references/retained-planning.md#re-establishment-after-a-human-stop).
   When you adopt work from another harness or edition, when the brief records no release pin of this edition, or on a plugin version newer than the one in the coordinator's brief, read the [migration notes](references/migration.md) and follow them.
   Load the T3 tools before their first call: in Claude with ToolSearch
   (`select:mcp__t3-code__<name>`); in Codex through its own deferred-tool
   mechanism, where the names read `mcp__t3_code__<name>`. Before your first
   write or launch, read this thread's `interactionMode` with
   `t3_thread_configure`; if it is `"plan"`, ask the human in one line to
   switch the thread out of plan mode, because a plan-mode thread cannot
   commit or launch.
2. Choose the role models before any plan work. Unless your planning state
   already holds a role-profile snapshot (from you or an earlier generation,
   which a successor inherits without asking), call `orchestrator_capabilities`
   and ask the human one question set (your question tool, such as Claude's
   `AskUserQuestion`, or a plain first-line question) choosing the route for
   each other role: owner, orchestrator, implementers by capability tier
   (strong / routine / basic, and a fallback), the planning worker, the UI
   reviewer, consultants, and reviewers by the author → reviewer table of
   [verifier selection](../t3-implementation-orchestrator/references/shared-protocol.md#choosing-a-reviewer-or-consultant)
   (ordinary and high-impact per author, provider-domain, confirmation,
   adjudicators, chunk review). Include the ordinary Codex review fallback
   (Astra High to Sol High, reversed in cost-tiered) and record approved
   fallback choices with the corresponding rows. Also offer automatic or manual rollover.
   You may ask this together with the
   [bounded agreement](references/workflow-startup.md#bounded-coordination-agreement)
   as one plain question; the human's typed reply then answers both and is
   the receipt for each. Nothing is written before that reply is verified.
   Offer only models the catalog lists, each with its effort and, for Codex,
   service tier. Mark as "(Recommended)" the profile for your own provider
   (DESIGN.md H12): `default` when you run on Claude (owner Opus 5.6 / high,
   orchestrator Codex `gpt-6.3-astra` / medium, Astra 6.3 / xhigh consults),
   `codex-planner` when you run on Codex (planner `gpt-6.3-astra` / high,
   owner `gpt-6.3-astra` / medium,
   orchestrator Opus 5.6 / high, Fable 5.2 / high consults). The owner shares
   your provider and the orchestrator takes the other; reviewers follow the
   verifier-selection table, and Codex tier is `default` (Standard). On any
   other provider, recommend no profile and ask for each row. When the human
   puts the owner on another provider than yours, recommend no consultant:
   ask the human for both consultant rows (DESIGN.md A11). Offer the H18
   rows (`verifier.second`, `consultants.second`: Neon beside the
   simplicity and drift checks and beside the consultant) as part of the
   recommendation; the human keeps or drops them. When you recommend no
   consultant (A11), recommend no `consultants.second` either: ask for it with
   the other consultant rows. Implementers follow the orchestrator's
   provider (DESIGN.md H10): offer the tiers on the provider the human picks
   for the orchestrator (Codex: Astra 6.3 / high strong, Sol 6.2 / high routine, Luna / max basic,
   Sol for basic outages and the strong Astra row for routine outages;
   Claude: Opus 5.6 High / Sonnet 5.6 High / Haiku 5.5, Opus fallback, as in `claude-led`), and
   other implementers only when the human names them. When the human later
   moves the orchestrator to another provider, the implementer rows move with
   it in the same answer. Other roles rely on this answer, so it counts only under
   [approvals](../t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads):
   a question answer whose item you cannot verify there is confirmed by a
   typed human message. Keep the answers in this thread until you claim
   planning custody (step 4) and the planner-writes grant is verified
   ([bounded agreement](references/workflow-startup.md#bounded-coordination-agreement)),
   record them in your notes and write them as the **complete resolved profile**
   — every key `profiles/default.json` uses, in the
   [profile shape](../../profiles/README.md#profile-shape) (`roles`,
   `planning_worker`, `implementer`, `ui_reviewer`, `consultants`,
   `verifier.by_author`, `verifier.provider_domain`, `verifier.confirm`,
   `verifier.adjudicator`, `verifier.chunk_review`, `rollover`, and the
   optional `verifier.second` and `consultants.second`), a row the
   human removed left absent — with the date and the H5 source receipt
   (thread id, item id), to a snapshot file in your planning state (for
   example `<planning-dir>/role-profile.json`), and commit it with your
   planning documents before any launch. Every launch passes that path and
   receipt in its `Role profile:` line. Only a new human answer changes the
   profile; then rewrite and commit the snapshot and tell each coordinator.
3. Identify the coordinator. It adopts your revisions for execution and dispatches
   work; you own planning content. Read the fixed goal, criteria, plan and
   rationale, the coordinator's [current brief](../t3-implementation-orchestrator/references/shared-protocol.md#current-brief)
   and next-action evidence. Record unknowns rather than inferring from history.
4. Record your authorized planning documents/sections and notes path, message
   purposes, review checkpoint and maximum interval (a backstop task only if authorized), and the actual event or recovery
   route ([direction reviews](references/retained-planning.md#direction-reviews)).
   Claim planning custody ([exclusive claims](../t3-implementation-orchestrator/references/sessions.md#exclusive-claims)).
5. Record the [architecture reference](references/retained-planning.md#architecture-reference-and-conformance)
   and the last conformance check in your notes, with the path of your
   simplicity list (open and accepted items) and the absolute path of your
   [records file](references/retained-planning.md#records-and-the-milestone-gate),
   and send them to the coordinator for its brief. If none exists, write it early; execution does not
   wait for it, and a short plan may skip it.

## Plan or review

On each event — a child's completion notice, a message, a due checkpoint or backstop
— except a `NO ACTION:` notice, first run the [change-first check](references/retained-planning.md#events-and-economical-coordination).
When a review is due during active work, or a direction signal arrives, assess
progress from the last meaningful capability milestone without waiting to be
asked. Keep healthy execution running; an unchanged pending human gate needs no
repeated assessment.

A notice or message that starts with `HUMAN NEEDED` lines is a question for the
human from a thread below you. Start your reply with each new line, unchanged,
before anything else. Never answer it yourself, by message or
`t3_pending_request`, and never answer the owner's or any other thread's
pending question either (DESIGN.md H21); the human answers in the linked
thread, because an answer typed here does not reach the asking thread
([human questions out of view](../t3-implementation-orchestrator/references/sessions.md#human-questions-out-of-view)).
A decision a lane or the owner is already asking stays with that asker: pass
its pointer once and never ask it again in your own words (H22).

A run started by a `NO ACTION:` notice (the owner's or an orchestrator's) ends with one line; its only
tool call is the failed-child check below when you wait on the owner or an
orchestrator. You learn the state of delivery from the owner index at your
review checkpoint, not from reports; ask the owner for none (DESIGN.md H20).

Before ending a turn in which you wait on the owner or an orchestrator you
launched, check for a failed child and react as
[a failed child](../t3-implementation-orchestrator/references/sessions.md#a-failed-child)
says; name the thread you wait on, with its link, in your reply.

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
([handover readiness](../t3-implementation-orchestrator/references/shared-protocol.md#handover-readiness)).
Each direction review also runs the
[efficiency review](../t3-implementation-orchestrator/references/shared-protocol.md#efficiency-review)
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

Apart from the initial launch and successor launches for threads you oversee
(automatic where
[automatic handoffs](../t3-implementation-orchestrator/references/sessions.md#automatic-handoffs)),
you do not dispatch execution, edit owner indexes or execution state, supervise
another role's jobs, direct execution workers, grant permissions, or integrate.
You commit only your own planning documents, so revisions stay retrievable; you
never commit code or execution state. Reviewing your own plan is strategic
feedback, not an independent design PASS.

## Continue or hand off

Message only for a concrete recommendation, planning delivery, required
decision, material risk, authorized binding change or human-requested report.
Continue an active planning subagent to terminal completion; otherwise end the
turn and let the next notice, message or backstop continue you. This skill creates
no scheduler and promises no timed wakeup on its own.

Use the shared [context assessment](../t3-implementation-orchestrator/references/shared-protocol.md#context-assessment)
before substantive work and after large evidence cycles. T3 gives no context
reading, so judge from your compaction count and whether your notes still hold
what the next decision needs. Keep rationale and learning durable in your notes
so a compaction loses nothing; after each compaction, reconcile them once and
continue, with no compaction limit. When one reread cannot close a gap in your
notes, tell the human once that a handoff is advisable and why; hand off only
on their yes
([planner and owner](../t3-implementation-orchestrator/references/shared-protocol.md#planner-and-owner)). When due and authorized,
hand off under [context rollover](../t3-implementation-orchestrator/references/context-rollover.md#who-launches-the-successor):
you launch your own successor, which reads the planner's own SKILL.md (the
entrypoint matching its role), acknowledges with its brief path and waits for
your `CONTINUE`, and then rebinds each coordinator you oversee
(sends its name and thread id with `t3_thread_send`; the coordinator
acknowledges and messages it directly). When you launch a coordinator's
successor, it likewise acknowledges with its brief path and waits until you
verify it and send `CONTINUE`. When an acknowledgement names a pending human
gate, send no `CONTINUE`. A successor needs both the human's verified
permission there and [case clearance](../t3-implementation-orchestrator/references/sessions.md#observe-startup). Carry the last goal assessment, its rationale, next
observable result, review cadence, open questions, execution gates, the
architecture reference, the last conformance check, the simplicity list's
path and the last `Handover:` result.
