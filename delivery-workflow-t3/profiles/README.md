# Profiles: who runs each role, on which provider and model

A profile is a JSON file that maps each role and worker to a **route**: the T3
provider, model and options a thread is started with, and the template it
works from.

Profiles are **recommended options, not silent defaults** (DESIGN.md H5). When
the planner skill is read in, the planner asks the human which models the
owner, orchestrator, implementers and reviewers use, offering only models
`orchestrator_capabilities` lists, with a profile as the recommendation:
`default.json` when the planner runs on Claude, `codex-planner.json` when it
runs on Codex (DESIGN.md H12), unless the human names another. The planner writes the human's
answers as a complete resolved profile, in this file's shape with every key
`default.json` uses, to a snapshot file in its planning state (for example
`<planning-dir>/role-profile.json`), committed with its planning documents.
That snapshot is the role profile: it overrides these files, every launch
passes its path, and the launch agreement reuses it without asking again
([roadmap planner, establish](../skills/t3-roadmap-planner/SKILL.md#establish-or-resume)).

## Route

```jsonc
{
  "provider": "claudeAgent",        // T3 providerInstanceId: claudeAgent | codex | cursor | opencode | antigravity
  "model": "claude-opus-5-6",       // T3 model id, as orchestrator_capabilities lists it
  "options": { "effort": "high" },  // T3 option ids and values for that model (see below)
  "template": "pl-verifier",        // what the thread works from (see below)
  "readOnly": true,                 // the worker must not edit the workspace
  "note": "optional, shown at startup"
}
```

- **provider / model / options** for persistent roles map to `t3_thread_launch`
  under `modelSelection` as `instanceId`, `model` and `options`.
  Delegated workers use `delegate_task`
  (`target.providerInstanceId`, `target.model`, `target.options`). Option ids
  differ by provider: Claude uses `effort`; Codex uses `reasoningEffort` and
  `serviceTier` (`default` is Codex's Standard tier, the default unless the
  human picks `priority` or `ultrafast`); Cursor, OpenCode and Antigravity have
  their own (`reasoning_effort`, `variant`, `thought_level`). Use only values
  `orchestrator_capabilities` lists. An empty `options` uses the model's
  default.
- **template** is a role skill (`t3-roadmap-planner`, `t3-delivery-owner`,
  `t3-implementation-orchestrator`: the child reads `skills/<template>/SKILL.md`)
  or a worker template (`pl-implementer`, `pl-planner`, `pl-verifier`,
  `pl-ui-reviewer`: `agents/<template>.md`). When the calling thread is Claude
  and the route is `claudeAgent`, the worker may run as the native Claude
  subagent of that name; otherwise the template's body is the prompt contract
  sent with `delegate_task`.
- **readOnly** marks a worker that must not edit. T3 has no tool allow-list for
  delegated threads, so the launcher enforces it three ways: `interactionMode:
  plan` where the provider honours it, the template's prohibitions, and a
  `git status` check before and after the worker runs.

## Profile shape

```jsonc
{
  "name": "...", "summary": "one line shown at startup",
  "roles":        { "planner": ROUTE, "owner": ROUTE, "orchestrator": ROUTE },
  "planning_worker": ROUTE,                                  // pl-planner
  "implementer":  { "strong": ROUTE, "routine": ROUTE, "basic": ROUTE, "fallback": ROUTE },
  "ui_reviewer":  ROUTE,
  "consultants":  { "deep": ROUTE, "outside_view": ROUTE,    // optional
                    "second": ROUTE },                       // optional, H18: parallel consultant
  "verifier": {
    "by_author":       { "<author>": { "ordinary": ROUTE, "high_impact": ROUTE } },
    "provider_domain": { "<provider>": ROUTE },              // work about that provider's own tooling
    "confirm":         ROUTE,                                // optional: human-approved `Confirms: sol`
    "adjudicator":     { "<model id of the disputed reviewer>": ROUTE },
    "chunk_review":    { "<author>": ROUTE },                // conformance check + cross-phase review
    "second":          ROUTE                                 // optional, H18: simplicity and drift second opinion
  },
  "rollover": "automatic" | "manual",
  "notes": "..."
}
```

`<author>` is the material author of the candidate: `anthropic`, `openai` or
`other` (`other` also covers human-authored work).

## Choosing the reviewer

The verifier routes encode the binding rule in `DESIGN.md` (verifier
selection):

1. Record the candidate's material author.
2. Take `verifier.by_author.<author>`: `high_impact` for high-impact phases,
   their repairs and design reviews, `ordinary` otherwise. In `default` that
   gives Claude-written work to Codex (Astra 6.3 High / XHigh) and
   Codex-written work to Claude (Opus 5.6 / Fable 5.2), both Claude routes at high effort.
   Ordinary Codex review can fall back to Sol High from Astra High
   (reverse in cost-tiered) only when approved for that row and after a
   classified failure. Preserve the fallback note in the snapshot.
   The author is the provider of the model that actually ran (Cursor serving a
   Claude model is `anthropic`). A missing row for the needed strength is a
   stop, never a fall back to the `ordinary` row.
3. **Mixed** authorship has no row of its own: it uses the row of the author
   with the larger share of the changed lines, so the other provider reviews,
   and counts as `cross-provider` (DESIGN.md H6: two providers took part).
   **Unconfirmed** authorship is confirmed first; otherwise it uses the
   `other` row, labelled `degraded-independent-verification`; a degraded PASS
   never clears high-impact work.
4. Work about a provider's own tooling goes to `provider_domain.<provider>`
   first.
5. A disputed finding: ask the same reviewer to clarify in its thread; if still
   disputed, one bounded ruling from `adjudicator.<raising model id>`, also for
   high-impact work. Each adjudicator row must pass two checks against every
   author whose work that raising model reviews in the profile: it is not the
   raising model, and its provider is outside that author's provider. In
   `default` and `cost-tiered`: a Sol or Astra finding (Claude- or
   other-written work) goes to the other Codex model (Astra or Sol); an Opus
   or Fable finding (Codex-written work) goes to the other Claude model (Fable
   or Opus), so a Fable finding on Codex-written work goes to Claude Opus, never
   to Astra. In `claude-only` every route shares the Claude author's provider,
   so the ruling is degraded like its verdicts. `tests/check-profiles.py`
   enforces both checks.
6. Chunk and conformance reviews use `chunk_review.<author>`: on a provider
   other than the range's author (a mixed range by the larger share; an empty
   range by the listed lanes' code), with no
   cheaper route for small changes.
7. `confirm` re-checks named fixes only, and only with the human's approval; it
   never alone clears a high-impact phase. The `confirm` row (Sol) serves
   Claude-, other- or human-written work; Codex-written work is confirmed on
   its own ordinary reviewer, `verifier.by_author.openai.ordinary` (Opus), so
   the confirmation never shares the author's provider.

One candidate has one gating reviewer at a time; separate candidates may be
reviewed in parallel. No dual review.

**Second opinion and second consultant** (DESIGN.md H18, H25).
`verifier.second` runs beside each phase review and conformance check (a
repair re-check or a test-, doc- or comment-only diff may skip it), for
simplicity and architecture drift only; it returns no verdict, and a breach
only it reports acts only once the gating reviewer or the commissioner's spot-check
confirms it. `consultants.second` gets every deep or outside-view question in
parallel with the first consultant; its answer is advice. Both must be
read-only (`pl-verifier` and `pl-planner` templates; `tests/check-profiles.py`
checks that). `default`, `codex-planner` and `claude-led` recommend Antigravity
`gemini-4-neon` / `thought_level` high for both; the human keeps or removes
them in the H5 question, and a profile without them runs as before.

## Recommended role models

**The setup follows the planner** (DESIGN.md H12): the planner recommends
`default` when it runs on Claude Opus 5.6 and `codex-planner` when it runs on
Codex Astra 6.3 / high. In both the owner shares the planner's provider and the
orchestrator takes the other one; `tests/check-profiles.py` checks that for
these two. Every Codex route uses the Standard service tier (`default`).
**Workers follow
their orchestrator's provider** (DESIGN.md H10): every implementer row,
fallback included, is on the orchestrator's provider, and
`tests/check-profiles.py` enforces that for the shipped profiles. In
`default` the orchestrator is Codex `gpt-6.3-astra` / medium; `strong` maps to
`gpt-6.3-astra` / high, `routine` to `gpt-6.2-sol` / high and `basic` to
`gpt-6-luna` / max. Sol can cover basic work when Luna is unavailable.
Routine Sol outages use the approved strong Astra High row.
Never downgrade strong work or retry an unavailable model as its own fallback.
In `codex-planner`, `claude-led` and
`claude-only` the tiers map to Opus 5.6 High, Sonnet 5.6 High and Haiku 5.5; `cost-tiered` uses
Sonnet, Haiku and Haiku. Consultants sit opposite the planner and owner
(DESIGN.md H11): Astra 6.3 / xhigh where they run on Claude, Fable 5.2 / high in
`codex-planner`. The human picks every row in
the H5 question, and may name implementers on another provider. The phase
capability assessment (`phase-capability.md`) maps each phase's complexity
and plan detail to a tier.

## Shipped profiles

- **default** — Opus 5.6 plans and owns, Codex Astra 6.3 / medium orchestrates,
  Codex workers implement, Claude reviews: Opus 5.6 / high for ordinary phases, Fable 5.2 /
  high for high-impact phases, their repairs, design reviews and chunk
  reviews. Sonnet 5.6 High reviews UI with the T3 preview tools. Codex Astra is the
  consultant for deep questions and outside views: it comes from the
  provider other than the planner and owner (DESIGN.md H11).
- **codex-planner** — the mirror of `default`, for a planner started on
  Codex: Astra 6.3 / high plans, Astra 6.3 / medium owns, Opus 5.6 / high
  orchestrates, Claude
  implements (Opus 5.6 High / Sonnet 5.6 High / Haiku 5.5), Codex reviews (Astra 6.3 High ordinary, XHigh
  high-impact, repairs, design and chunk reviews), Terra (`gpt-6.1-terra`) / max reviews UI and handles
  the browser, and
  Fable 5.2 / high consults. Bounded planning runs on Astra 6.3 / high.
- **claude-led** — the 1.5 default: Opus 5.6 runs every role thread, Claude
  implements (Opus 5.6 High / Sonnet 5.6 High / Haiku 5.5), Codex reviews (Astra 6.3 High ordinary, XHigh
  high-impact and chunk reviews). Astra consults, as in `default`.
- **claude-only** — no Codex. The same Claude roles and implementers; a fresh
  Claude verifier (Opus ordinary, Fable high-impact) reviews Claude-written
  work, labelled `degraded-independent-verification`, so high-impact phases
  stop for the human at the verifier gate.
- **cost-tiered** — Sonnet 5.6 High plans and implements strong-tier work, Haiku 5.5
  does the rest and reviews UI; role threads stay on Opus 5.6. Sol 6.2 High reviews ordinary
  Claude work. High-impact and chunk reviews retain Astra 6.3 XHigh for
  Claude work and Fable 5.2 High for Codex work.

All shipped profiles set `"rollover": "automatic"`: approving the profile also
approves automatic successor launches when a role is due a handoff (see
`context-rollover.md`). Say "manual handoff" at startup to opt out.

## Overriding per run

Answer the H5 question, or later give a new answer, in plain language: "use
default but implement strong-tier work on Fable" (then that work is
Claude-written and Codex reviews it: the reviewer follows the author, never
the orchestrator), "review Claude-written work with Astra for every phase", "Codex at the
priority tier for this job". The planner rewrites the snapshot file and
commits it; every launcher passes the snapshot's path and the H5 source
receipt (thread id, item id) in the child's `Role profile:` startup line. The owner and orchestrator restate that mapping for visibility
before Phase 1 and ask only for a row that is missing or a change they
propose; they never ask the human to re-approve rows already answered.

## Creating your own

Copy a shipped profile, rename it, edit the routes. Any provider T3 offers can
fill any row, including Cursor, OpenCode or Antigravity implementers; keep the
reviewer outside the implementer's provider. Check it with
`python3 tests/check-profiles.py <folder>` and confirm each model and option
in `orchestrator_capabilities`. The H10 and H11 checks (workers on the
orchestrator's provider, Astra or Fable consultants opposite the planner and
owner) apply only to the shipped profile names, so a custom profile may carry
a human-named override.
