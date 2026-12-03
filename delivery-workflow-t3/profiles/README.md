# Profiles: role → backend → model

A profile is a JSON file that maps each **role** to a **backend**, **model**, and
optional **effort**. The skill reads the profile the user names (e.g. "use the
cost-tiered profile"), else `default.json`, and restates the resolved mapping in
its startup gate.

## Schema

```jsonc
{
  "name": "string",
  "summary": "one line shown in the startup gate",
  "orchestrator": { "backend": "claude-session" },   // always this session
  "planner":      ROUTE,
  "implementer": {
    "strong":   ROUTE,                                // strong tier
    "routine":  ROUTE,                                // routine tier
    "basic":    ROUTE,                                // basic tier
    "fallback": ROUTE                                 // if the tier route is unavailable
  },
  "ui_reviewer": ROUTE,
  "consultants": {                                    // optional
    "deep":         ROUTE_OBJECT,                     // hard, long-lived questions
    "outside_view": ROUTE_OBJECT                      // other-provider view
  },
  "verifier": {
    "chain": [ ROUTE_OBJECT, ... ],                   // tried in order
    "strong_fallback": ROUTE_OBJECT,                  // optional: replaces the Claude chain
                                                      // tier for strong-tier/high-impact phases
    "high_impact": ROUTE_OBJECT,                      // optional: replaces chain[0] for high-impact
                                                      // phases, their repairs, design reviews
    "adjudicator": ROUTE_OBJECT,                      // optional: rules on disputed findings
    "standard_adjudicator": ROUTE_OBJECT,             // optional: rules on disputed chain[0] blockers
                                                      // (never the model that raised them)
    "chunk_review": ROUTE_OBJECT                      // optional: conformance check + cross-phase
                                                      // review at milestones / every 10 commits
  },
  "rollover": "automatic" | "manual"                  // context-rollover authority
}

// ROUTE is one ROUTE_OBJECT or { "chain": [ROUTE_OBJECT, ...] }.
// ROUTE_OBJECT = { "backend": "...", "model": "...", "effort"?: "...",
//                  "subagent"?: "...", "note"?: "..." }
```

### backend values

- `claude-session` — the orchestrator (only valid for `orchestrator`).
- `claude-subagent` — the Agent tool. `"subagent"` is `pl-implementer` |
  `pl-verifier` | `pl-ui-reviewer` | `pl-planner` (passed as
  `subagent_type: "delivery-workflow:<subagent>"`). `"model"` is `opus` (Opus 5.5),
  `sonnet` (Sonnet 5.5), `haiku` (Haiku 5.5), `fable` (Claude Fable, currently 5.2), or `inherit`.
  `"effort"` is passed as the Agent `effort` (`low`|`medium`|`high`|`xhigh`|`max`);
  omit it to use the agent's usual effort.
- `codex` — `bin/pl-codex`; `model` is a Codex model id, `effort` becomes
  `--effort` (`model_reasoning_effort`).
- `cursor`, `opencode` — optional external wrappers (`bin/pl-cursor`,
  `bin/pl-opencode`). No shipped profile uses them; name them in your own
  profile or per run if you want them.
- `agy` — `bin/pl-agy` (Gemini via Antigravity), for an outside view the
  human asks for. Never a profile's verifier, fallback or adjudicator: see
  the review routes in `shared-protocol.md`.

## Shipped profiles

- **default** — Opus 5.5 plans; implementation by assessed tier (Opus 5.5 high
  for strong, Sonnet 5.5 for routine, Haiku 5.5 for basic); Sonnet 5.5 reviews UI
  in the Browser pane; each phase gets one review: Codex `gpt-6.2-sol`/high, or
  `gpt-6.2-astra`/high for high-impact phases, their repairs and design
  reviews, then a fresh Claude subagent as fallback (Fable 5.2 for strong-tier
  and high-impact phases, Opus 5.5 otherwise). Fable reviews each chunk of work
  with the conformance check, is the deep consultant and adjudicates disputed
  findings (Astra adjudicates Sol's); Astra is the outside-view consultant. Work about Claude itself
  (models, Claude Code, skills, plugins) is reviewed by Fable first.
- **claude-only** — same Claude routes, no external CLI. A fresh Claude
  subagent is the only verifier (Fable for strong-tier and high-impact phases,
  Opus 5.5 otherwise), so high-impact phases stop at the verifier gate.
- **cost-tiered** — Sonnet plans and implements strong-tier work, Haiku does the
  rest; verified like `default` (Sol, Astra for high-impact work). No Fable
  routes except the adjudicator; Opus does the chunk review.

All shipped profiles set `"rollover": "automatic"`: approving the profile also
approves an automatic fresh-orchestrator handoff when context degrades (see
`context-rollover.md`). Say "manual handoff" at startup to opt out.

Tier keys match the skill's implementer tiers: `strong`, `routine`, `basic`.
The phase capability assessment maps each phase's complexity (TINY, ROUTINE,
COMPLEX) and plan detail to one of these tiers (`phase-capability.md`).

## Overriding per run

Tell the skill in plain language — "use default but implement strong-tier phases on
fable", "verify with Opus only", or "Astra for every phase" (sets `chain[0]`
to `gpt-6.2-astra`). The orchestrator restates the resolved
mapping before Phase 1 and asks you to approve it. The **phase capability
assessment** (`phase-capability.md`) then decides, per phase, whether the chosen
implementer needs a more detailed plan or a stronger model.

## Creating your own

Copy a shipped profile, rename it, edit the mappings. Validate JSON with
`jq . profiles/yours.json`. Run `bin/pl-doctor` to confirm the CLIs it names are
installed.
