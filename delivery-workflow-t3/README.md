# Delivery Workflow (Claude Code)

Planner-led delivery with three role skills, each running as its own Claude Code
session. The Claude counterpart of the Codex
[Delivery Workflow](https://github.com/crawlon/phase-implementation-loop/tree/codex/managed-delivery-skills),
checked against it at each release (see the maintenance sync log), rebuilt around what the roles are for rather than Codex's thread mechanics. It
replaces the earlier `phase-loop` plugin.

| Skill | Responsibility |
| --- | --- |
| `roadmap-planner` | Runs in the session where you planned. Owns the plan and its edits, starts approved delivery, and reviews whether the work still converges on the goal. |
| `delivery-owner` | Optional. Coordinates several interacting plans: launches orchestrator sessions, adopts plan revisions, decides the next delivery step, accepts milestones. |
| `implementation-orchestrator` | Executes one plan: Claude subagents implement, Codex verifies independently, commits are gated. Settings: `coordination: standalone \| owner-managed`, `execution: gated \| autopilot`. |

## Use

From the planning session:

```text
Use the roadmap planner to start delivery of this approved plan.
Create an orchestrator; add an owner only if the roadmap needs one.
```

To execute a ready plan directly in the current session:

```text
Run the implementation orchestrator on this plan (standalone, gated).
```

New work is gated unless you explicitly authorize autopilot; the word
"autopilot", an owner request or a handoff never enables it.

## How the roles coordinate

```text
you ── planning session (roadmap-planner)
         ├─ standalone: one orchestrator session
         └─ managed:    one owner session ── orchestrator sessions
```

Each role session has exactly one launcher, and the Claude desktop app sends the
launcher a short note every time the session ends a turn. That is the whole
event system: no polling, heartbeats or relay messages. Sessions write a compact
current brief to a file; notes point to it. Cross-role messages (`SendMessage`)
are only for decisions, changed assignments, stops and handoffs. Exclusive claim
files keep one live session per role. See
[sessions](skills/implementation-orchestrator/references/sessions.md).

Requirements and limits:

- **Desktop app.** Starting and linking sessions needs the Claude desktop app
  (Code tab). In the terminal CLI the roles fall back to manual handoffs.
- **One permission mode** for all role sessions; otherwise cross-session messages
  are held for your approval.
- **Local sessions only** — cloud sessions send no notes back.
- **A note is a claim.** Roles check the files, diff and commits before trusting it.
- **Automatic handoffs.** Chosen once at startup (the default). Where you chose
  it in words, the overseer starts each successor without asking. The app
  refuses some starts (after a message or a scheduled turn, or in an owner you
  never spoke to); then you get a one-click card, or, for a lane in another
  folder, a request to type `Launch <name>`.

## Staying on the architecture

Each plan names one **architecture reference**: a tracked file with the module
map, contracts and a numbered list of invariants. The planner writes it if none
exists and keeps it coherent; plan changes that alter a contract update it in
the same commit. Every ruling states which invariants it touches, every verifier
checks the phase's invariants, and at milestones or every 10 phase commits the planner
commissions a read-only **conformance check** (Fable): where did the code grow,
does each invariant still hold, and does the combined diff hide defects that
only show across phases (the chunk review)? See
[architecture reference and conformance](skills/roadmap-planner/references/retained-planning.md#architecture-reference-and-conformance).

## Roles and models (default profile)

| Role | Runs on |
| --- | --- |
| Planner, owner, orchestrator sessions | Opus 5.5 / high (a session can only start equal or cheaper models) |
| Planning / consultation subagent | `pl-planner`, Opus 5.5 / high; Fable / high for deep questions; Codex Astra for an outside view |
| Implementation | `pl-implementer` by assessed tier: Opus 5.5 / high, Sonnet 5.5, Haiku 5.5 |
| UI/UX review | `pl-ui-reviewer`, Sonnet 5.5, in the Browser pane |
| Research | built-in `Explore` agent, Sonnet 5.5 |
| Verification | One review per phase: Codex `gpt-6.2-sol` / high via `pl-codex` (`gpt-6.2-astra` / high for high-impact phases, their repairs and design reviews), then a fresh `pl-verifier` on Fable (strong-tier, high-impact) or Opus 5.5. Fable reviews each chunk of work with the conformance check. No dual review. |

Profiles in `profiles/`: `default`, `claude-only` (no Codex), `cost-tiered`.
Claude fallback verdicts (Fable or Opus) are `same-provider-verification` and cannot alone clear
auth, migration or production-data phases.

## What the orchestrator enforces

- **Capability assessment** per phase (TINY / ROUTINE / COMPLEX × THIN / ADEQUATE /
  DETAILED): add plan detail or use a stronger implementer, never silently a weak
  one on a thin plan.
- **Design review** before work relies on a new shared contract or an
  irreversible migration; **early integration checks** for interacting phases;
  **outcome checkpoints** on long plans.
- **Delivery discipline:** every prerequisite tied to a criterion, evidence reused
  until invalidated, findings classified (blocker / follow-up / wording), a drift
  check after preparation-only phases.
- **Context:** a one-line `CTX` assessment at checkpoints, and a fresh-session
  handoff (never a fork) launched by the role's launcher.
- **Provider consent** before code goes to Codex; no secrets in prompts.

## Ponytail

The `pl-planner` subagent invokes `ponytail-plan:ponytail-plan` (lock the goal,
simplify only the route) and `pl-implementer` invokes `ponytail:ponytail`
(smallest working change). Both fall back to the same principles when those
plugins are not installed.

## Codex calls

`pl-codex` gives every call a run directory, a deadline (30 min for
verification), a stall watchdog (stops a run after 10 min with no Codex event),
and clean stdout (only the final message). Calls run at Codex's Standard tier
unless the human chooses `--tier fast` or `ultrafast` for a job. `pl-status <run-dir>` reports
`health=ok|quiet|dead|done|unknown` from metadata; `pl-status --watch` is the
Monitor command the orchestrator arms. `bin/pl-handover-check <entry> [docs…]`
checks that a clone of the pushed branch is enough to continue.
`bin/pl-doctor` checks the CLIs and Codex login. Tests: `tests/run.sh` (wrappers) and `tests/check-links.py` (cross-references).

So Codex calls don't stop for approval prompts, add to `permissions.allow` in
`~/.claude/settings.json`:

```json
"Bash(pl-codex *)", "Bash(pl-status *)", "Bash(pl-doctor)", "Bash(pl-doctor *)", "Bash(pl-handover-check *)"
```

## Layout

```text
delivery-workflow/
  skills/roadmap-planner/        SKILL.md, references/{retained-planning,workflow-startup}.md
  skills/delivery-owner/         SKILL.md, references/{contracts,coordination,review-policy,progressive-planning}.md
  skills/implementation-orchestrator/
    SKILL.md
    references/{shared-protocol,execution-modes,standalone-startup,managed-execution,
                sessions,context-rollover,phase-capability,delegated-jobs,backends,
                agent-prompts,ui-ux-review,delivery-policy-scenarios}.md
  agents/{pl-implementer,pl-planner,pl-ui-reviewer,pl-verifier}.md
  bin/{pl-codex,pl-status,pl-doctor,pl-handover-check,pl-agy,pl-cursor,pl-opencode}
  profiles/{default,claude-only,cost-tiered}.json
  tests/
```
