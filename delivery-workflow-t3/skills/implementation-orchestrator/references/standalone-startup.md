# Standalone Startup

Read only for `coordination: standalone`. An existing assignment resumes its
checkpoint rather than repeating Phase 1 startup.

1. Read repository instructions; reconcile host, worktree, branch/HEAD,
   dirty-path custody and commit identity (`git config user.email`; if empty or
   unexpected, include it in the step 4 question). Preserve existing approved settings and any retained
   planner binding (its session name and id).
2. Have the planning writer (the planner, else a worker you commission) reconcile
   sources into the canonical Markdown plan; prepare the exact tracker mapping
   under [canonical plan](shared-protocol.md#canonical-plan). Start
   implementation only after an authorized update and re-read prove
   synchronization.
3. Run the [capability assessment](phase-capability.md). Reuse or propose one
   compact execution profile: implementers per phase, permitted fallbacks,
   verifier chain, UI reviewer where needed, models/effort, provider consent,
   useful phase boundaries, design and early-integration checks and outcome
   milestones. Resolve incompatible implementers by adding plan detail or using a
   stronger one. Run `pl-doctor` when the profile names Codex or another CLI.
4. Establish the [execution mode](execution-modes.md#authority) and original
   action authority: targets, risks, incidental effects, repair limits,
   exclusions, `handoffs: automatic` (the default) or `manual`
   ([automatic handoffs](sessions.md#automatic-handoffs)), `compactions: 2`
   (the default) or 3, `quota: 95%` or the human's pause
   ([quota guard](shared-protocol.md#quota-guard)), and, without a planner, the
   [tracker mirror](shared-protocol.md#tracker-mirror) line.
   Present missing permissions together in one `AskUserQuestion`.
5. Name the durable-state location (the canonical plan's status section when it
   can hold the [current brief](shared-protocol.md#current-brief), else an
   adjacent file). With a retained planner, record the
   [planner checkpoint and maximum interval](../../roadmap-planner/references/retained-planning.md#direction-reviews)
   in the brief at startup or adoption. Record the
   [architecture reference](../../roadmap-planner/references/retained-planning.md#architecture-reference-and-conformance)
   too; without a planner, this session keeps it and runs the conformance checks.
6. Use one dedicated branch for the whole plan. If the launch brief or the
   human named it, create it with git and skip `propose_branch`; otherwise pick
   the repository convention, else `claude/<plan-slug>`, and propose it with
   `propose_branch` when offered.
   Require a clean start or precisely attributed pre-existing changes; never
   reset, clean or stash to obtain one. In non-git folders disclose that commits
   are unavailable.

Compact startup shape:

```text
Execution profile (profile: default)  coordination: standalone  execution: gated
- Orchestrator: this session, Opus 5.5 / high (verified via get_session)
- Context: CTX checks with get_usage; compaction is the normal reset, hand off in the cycle after compaction 2 (or 3 if you choose); handoffs automatic (the overseer, or this session when the human started it, starts each successor; a one-click card when the app refuses, or a typed `Launch <name>` for a child in another folder) | manual
- Planning: retained planner <name> | pl-planner on Opus 5.5 / high
- Implementation by tier: strong Opus 5.5 / high, routine Sonnet 5.5, basic Haiku 5.5
- UI/UX review: pl-ui-reviewer on Sonnet 5.5 in the Browser pane
- Verification, one review per phase (Claude-domain work: Fable first, then Codex): Codex gpt-6.2-sol / high; gpt-6.2-astra / high for high-impact phases, their repairs and design reviews -> fresh pl-verifier on Fable / high (strong, high-impact) or Opus 5.5 / high
- Consultation: pl-planner on Opus 5.5 / high; Fable / high for deep questions; Astra plan for an outside view
- Disputed findings: Astra adjudicates Sol's blockers, Fable Astra's and Opus's; findings on high-impact work, or raised by Fable, go to you; then the tier that raised the finding, or you
- Provider consent: Codex receives diffs and briefs for verification and outside-view consultation; no secrets
- Architecture reference: <tracked path> with invariants I1–In | none yet (the planner, or this session without one, writes it early; execution does not wait, and short plans may skip it)
- Checkpoints: design review before <contract>; integration check after P<n>; outcome check at P<m>; conformance check with Fable chunk review every 10 phase commits and before each milestone is accepted
- Bounds: [targets, allowed actions, repair/retry bounds, exclusions]
- Continuation: after approval, commit Phase N and start Phase N+1

| Phase | Complexity | Plan detail | Evidence | Recommended implementer | Required action |
```

Then proceed with the common phase state machine in the shared protocol.
Execution approval, adoption receipts and dispatch stay here unless an explicit
coordination change establishes an owner.
