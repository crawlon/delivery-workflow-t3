# Standalone Startup

Read only for `coordination: standalone`. An existing assignment resumes its
checkpoint rather than repeating Phase 1 startup.

1. Read repository instructions; reconcile host, worktree, branch/HEAD,
   dirty-path custody and commit identity (`git config user.email`; if empty or
   unexpected, include it in the step 4 question). Preserve existing approved settings and any retained
   planner binding (its thread name and id).
2. Have the planning writer (the planner, else a worker you commission) reconcile
   sources into the canonical Markdown plan; prepare the exact tracker mapping
   under [canonical plan](shared-protocol.md#canonical-plan). Start
   implementation only after an authorized update and re-read prove
   synchronization.
3. Run the [capability assessment](phase-capability.md). Take the role
   profile from the snapshot your startup prompt's `Role profile:` line names
   ([role profiles](shared-protocol.md#role-profiles)); a human-started thread
   without one reads the planner's `<planning-dir>/role-profile.json`, else
   asks the human the H5 question once. Restate the
   resolved mapping for visibility and ask only for a missing row or a change
   the assessment needs; never ask the human to re-approve rows already
   answered. From it build one compact execution profile: implementers per phase, permitted fallbacks,
   verifier chain, UI reviewer where needed, models/effort, provider consent,
   useful phase boundaries, design and early-integration checks and outcome
   milestones. Resolve incompatible implementers by adding plan detail or using a
   stronger one. Check every route the profile names (provider instance,
   model, effort and service-tier options) against `orchestrator_capabilities`;
   a route it does not list is unavailable, so use a permitted fallback or ask.
   Check that the UI reviewer's thread can use the T3 `preview_*` tools when a
   phase needs UI review.
4. Establish the [execution mode](execution-modes.md#authority) and original
   action authority: targets, risks, incidental effects, repair limits,
   exclusions, `handoffs: automatic` (the default) or `manual`
   ([automatic handoffs](sessions.md#automatic-handoffs)), `quota: 95%` or the human's pause
   ([quota guard](shared-protocol.md#quota-guard); active only for a provider
   with a quota reading, otherwise `quota=?`), and, without a planner, the
   [tracker mirror](shared-protocol.md#tracker-mirror) line.
   Present missing permissions together in one plain question on the turn's
   first line and act on the typed reply (question-tool answers never count
   as grants). Reuse any grant the human already gave in another workflow
   thread once verified at its source
   ([approvals](execution-modes.md#human-approvals-across-threads)).
5. Name the durable-state location (the canonical plan's status section when it
   can hold the [current brief](shared-protocol.md#current-brief), else an
   adjacent file). With a retained planner, record the
   [planner checkpoint and maximum interval](../../t3-roadmap-planner/references/retained-planning.md#direction-reviews)
   in the brief at startup or adoption. Record the
   [architecture reference](../../t3-roadmap-planner/references/retained-planning.md#architecture-reference-and-conformance)
   too; without a planner, this thread keeps it and runs the conformance checks.
6. Use one dedicated branch for the whole plan. If the launch brief or the
   human named it, create it with git; otherwise pick the repository
   convention, else `delivery/<plan-slug>`, and create it with `git switch -c`.
   For workspaceStrategy.type `worktree` or `existing_worktree`, use the
   assigned checkout and branch. On rollover preserve the existing branch
   and HEAD without creating or switching branches.
   Require a clean start or precisely attributed pre-existing changes; never
   reset, clean or stash to obtain one. In non-git folders disclose that commits
   are unavailable.

Compact startup shape:

```text
Execution profile (profile: default)  coordination: standalone  execution: gated
- Orchestrator: this thread, Orchestrator-<key>-g<N> <threadId>, gpt-6.3-astra / medium | Opus 5.6 / high (model via t3_thread_configure; effort from the launch options)
- Context: continue while state reconciles ([handoff triggers](shared-protocol.md#orchestrator-handoff)), handoffs automatic (the overseer, or this thread when the human started it, launches each successor) | manual
- Planning: retained planner <name> <threadId> | planning worker on the planning_worker row (Opus 5.6 / high, or Astra 6.3 / high under a Codex planner)
- Implementation by tier, on this thread's provider unless the human named another: strong Astra 6.3 High, routine Sol 6.2 High, basic Luna Max, Sol for basic outages and strong Astra for routine outages | strong Opus 5.6 / high, routine Sonnet 5.6 High, basic Haiku 5.5, fallback Opus | none
- UI/UX review: UI reviewer thread on the profile's ui_reviewer route (Sonnet 5.6 High, or Terra / max under a Codex planner) with the T3 preview tools (assisted collection if its thread lacks them)
- Role profile: snapshot <planning-dir>/role-profile.json (H5 receipt threadId <id> itemId <id>, <date>) | asked here: <missing rows>
- Verification, one review per phase, from a provider other than the code's author (the provider of the model that actually ran): Claude-written -> Codex Astra 6.3 High, Astra 6.3 XHigh for high-impact phases, their repairs and design reviews; Codex-written -> Claude Opus 5.6 / high, Fable / high for high-impact; other or human -> as Claude-written; mixed -> the row of the author with the larger share (cross-provider); unconfirmed -> confirm first, else the other row labelled degraded-independent-verification; provider-domain work -> that provider's strongest reviewer first; a missing route stops; Codex service tier default (Standard). Confirm ordinary Codex review fallback Astra High to Sol High (reverse for cost-tiered)
- Consultation: the planning_worker row for bounded questions; deep questions and outside views on the provider other than the planner and owner's (Astra 6.3 / xhigh when they run on Claude, Fable / high when on Codex); follow-ups in the same consultant thread
- Disputed findings: the raising verifier clarifies first; then one ruling from verifier.adjudicator.<raising model> (Sol -> Astra, Astra -> Sol, Opus -> Fable, Fable -> Opus; never the raising model or an author's provider), also for high-impact work; in claude-only a same-provider ruling may settle ordinary work only, and you decide high-impact disputes (DESIGN.md A10); still disputed -> you
- Provider consent: each reviewer provider receives diffs and briefs (or excerpts) for verification and consultation; no secrets
- Quota: quota=? unless a provider gives a reading
- Architecture reference: <tracked path> with invariants I1–In | none yet (the planner, or this thread without one, writes it early; execution does not wait, and short plans may skip it)
- Checkpoints: design review before <contract>; integration check after P<n>; outcome check at P<m>; conformance check with chunk review on a provider other than the range's author (Astra for a Claude-written range, Fable for a Codex-written one; a mixed range by the larger share, an empty range by the listed lanes' code) every 10 phase commits and before each milestone is accepted
- Bounds: [targets, allowed actions, repair/retry bounds, exclusions]
- Continuation: after approval, commit Phase N and start Phase N+1

| Phase | Complexity | Plan detail | Evidence | Recommended implementer | Required action |
```

Then proceed with the common phase state machine in the shared protocol.
Execution approval, adoption receipts and dispatch stay here unless an explicit
coordination change establishes an owner.
