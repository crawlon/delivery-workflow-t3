# Delivery Workflow for T3 Code

Planner-led delivery with three role skills, each running as its own T3 Code
thread on any provider T3 offers. The binding design decisions are in
`DESIGN.md` at the repository root.

| Skill | Responsibility |
| --- | --- |
| `t3-roadmap-planner` | Runs in the thread where you planned. Owns the plan and its edits, asks which models each role uses, starts approved delivery, and reviews whether the work still converges on the goal. |
| `t3-delivery-owner` | Optional. Coordinates several interacting plans: launches orchestrator threads, adopts plan revisions, decides the next delivery step, accepts milestones. |
| `t3-implementation-orchestrator` | Executes one plan: workers implement, a reviewer from another provider verifies each phase, commits are gated. Settings: `coordination: standalone \| owner-managed`, `execution: gated \| autopilot`. |

## Coordination trial

[Working briefs, routing, health checks and rollback](skills/t3-implementation-orchestrator/references/working-brief.md)
use the installed `bin/pl-brief` helper and Python 3.9+. Only the current
writer changes a brief. Keep its adjacent history with it.

## Install

The plugin loads in Claude and Codex threads inside T3. Install it for each
provider whose threads should run a role; both manifests point at the same
`skills/` folder. Workers on other providers (Cursor, OpenCode, Antigravity)
need no install: they receive their contract in the prompt.

**Claude threads** (from a clone of this repository):

```bash
claude plugin marketplace add /path/to/delivery-workflow-t3
claude plugin install delivery-workflow-t3@delivery-workflow-t3
```

**Codex threads:**

```bash
codex plugin marketplace add /path/to/delivery-workflow-t3
codex plugin add delivery-workflow-t3@delivery-workflow-t3
```

Start new threads after installing so they discover the skills. Codex skills
never trigger implicitly; name them (`$t3-roadmap-planner`).

Requirements:

- **T3 Code**, with the delivery workspace **registered as a T3 project**. Roles
  start each other with `delegate_task`, which needs a project id; a folder
  that is not a project gets a one-line request to add it.
- **Git** in the workspace.
- Codex and Claude both. Start the planner on Opus 5.5 and Codex
  orchestrates and implements while Claude reviews; start it on Astra 6.3 / high and it is
  the other way round. Without Codex, use the
  `claude-only` profile: its verdicts are labelled
  `degraded-independent-verification` and high-impact phases stop for you.

## Use

From the planning thread:

```text
Use the roadmap planner to start delivery of this approved plan.
Create an orchestrator; add an owner only if the roadmap needs one.
```

To execute a ready plan directly in the current thread:

```text
Run the implementation orchestrator on this plan (standalone, gated).
```

When the planner skill is read in, it asks you which models the owner,
orchestrator, implementers and reviewers use, offering only models T3 lists.
The [profiles](profiles/README.md) are the recommended answers, not silent
defaults; your answers win. The planner writes them as a complete role-profile
snapshot file in its planning state, committed with the plan; each launch
passes that file's path and your answer's receipt in a `Role profile:` line,
and the owner and orchestrator restate the mapping and ask you only about a
missing row or a change they propose.

New work is gated unless you explicitly authorize autopilot; the word
"autopilot", an owner request or a handoff never enables it.

## How the roles coordinate in T3

```text
you ── planning thread (t3-roadmap-planner)
         ├─ standalone: delegates one orchestrator thread
         └─ managed:    delegates one owner thread ── delegates orchestrator threads
```

- A role starts another with `delegate_task` (async, titled with its canonical
  name such as `Orchestrator-auth-g1`, a stable `clientRequestId`, the
  provider, model and options from the role profile). The child is a T3 thread
  you can open and talk to.
- Each time a child ends a turn, T3 wakes its launcher with a completion
  notice. That is the whole event system: no polling, heartbeats or relay
  messages. The first line of each turn's final message carries what the
  launcher needs (`DECISION NEEDED`, `BLOCKED`, `HANDOFF_DUE`, `NO ACTION`).
- Roles write a compact brief to a file; notices and messages point to it.
  `t3_thread_send` carries decisions, changed assignments, stops and handoffs
  between threads, never routine progress.
- A child's question to you appears in that child's thread; its launcher never
  answers it. Each launcher passes a one-line `HUMAN NEEDED: … → <link>`
  pointer up the chain, so the question also shows at the top of the planner's
  reply, even when it comes from several levels down. An approval counts, in any workflow thread, only after the
  acting role reads it at its source and confirms it is your own input
  (`createdBy: "user"`, a human-input source), covers that exact action and
  was not withdrawn later; a question answer it cannot verify that way is
  confirmed by a typed message
  ([approvals](skills/t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads)).
  A refusal (yours, the host's or a provider's) is never worked around through
  another thread or provider; only an outage or failure may use a fallback.
- Exclusive claim files keep one live thread per role. Successors are launched
  by the role's launcher (automatically by default, or after your yes).
- Implementers run on the orchestrator's provider. Workers (implementers,
  reviewers, consultants) on the role thread's own provider may be its native
  subagents (Claude's Agent tool, Codex's `spawn_agent`); otherwise they are
  delegated T3 threads on the route's provider, sent the matching
  `agents/*.md` contract as their prompt.

Details: [threads](skills/t3-implementation-orchestrator/references/sessions.md).

## Independent verification

Each phase gets one review from a provider other than the one whose model
wrote it (Cursor serving a Claude model counts as Claude), stronger for
high-impact work:

| Author | Ordinary phase | High-impact phase, its repairs, design reviews |
| --- | --- | --- |
| Claude | Codex `gpt-6.2-sol` / high | Codex `gpt-6.2-astra` / high |
| Codex | Claude Opus 5.5 / high | Claude Fable 5.2 / high |
| Other or human | Codex `gpt-6.2-sol` / high | Codex `gpt-6.2-astra` / high |
| Mixed | the row of the author with the larger share, so the other provider reviews | same |
| Unconfirmed | confirm the author; otherwise the `other` row, labelled `degraded-independent-verification` | same; a degraded PASS never clears high-impact work |

Work about a provider's own tooling goes to that provider's strongest reviewer
first. A disputed finding goes back to the same reviewer to clarify, then to
one bounded adjudication by a model that is neither the one that raised it nor
on the code author's provider (a Fable finding on Codex-written work goes to
Opus). At milestones or every 10 phase commits the planner
commissions a conformance check and chunk review against the plan's
architecture reference, also from outside the range's authors (Astra for
Claude-written code, Fable for Codex-written). When no approved route can be
resolved, it stops for you instead of falling back to a weaker reviewer. No dual review.
You may keep Gemini 4 Neon (DESIGN.md H18, H25) in the profile as a
second opinion on simplicity and drift beside each review, and as a second
consultant; it never passes or blocks work by itself.

## Recommended models: they follow the planner

Start the planner on Opus 5.5 or on Astra 6.3 / high; the planner recommends the matching
profile, and the setup mirrors (DESIGN.md H12). The planner's side plans,
owns and reviews; the other side orchestrates, implements and consults.

| Role | Planner on Opus 5.5 (`default`) | Planner on Astra 6.3 / high (`codex-planner`) |
| --- | --- | --- |
| Owner | Opus 5.5 / high | `gpt-6.3-astra` / medium |
| Orchestrator | `gpt-6.3-astra` / medium | Opus 5.5 / high |
| Implementation (`pl-implementer`), by assessed tier | Sol / high strong; `gpt-6-luna` / max routine and basic; Astra / high fallback | Opus 5.5 / high strong; Sonnet 5.5 routine; Haiku 5.5 basic; Opus fallback |
| Verification (`pl-verifier`) | Opus 5.5 / high ordinary; Fable 5.2 / high high-impact and chunk reviews | Sol / high ordinary; Astra / high high-impact and chunk reviews |
| Consultant (deep questions, outside views) | Astra / high | Fable 5.2 / high |
| Bounded planning (`pl-planner`) | Opus 5.5 / high | Sol / high |
| UI/UX review (`pl-ui-reviewer`) | Sonnet 5.5, with T3 preview tools | `gpt-6.1-terra` / max, with T3 preview tools |

Codex runs at the Standard service tier (`default`) unless you pick
`priority` or `ultrafast`. Workers always follow the orchestrator's provider
and reviewers the code's author. Profiles in `profiles/`: `default`,
`codex-planner`, `claude-led` (every role on Opus, Claude workers, Codex
reviews), `claude-only`, `cost-tiered`.

## Differences from the Claude and Codex editions

From Claude delivery-workflow 1.8.5 (the base text):

- Roles are T3 threads started with `delegate_task`, not Claude desktop
  sessions; completion notices replace session notes, `t3_thread_send`
  replaces cross-session messages, and any provider can run a role.
- No CLI bridges: `pl-codex`, `pl-agy`, `pl-cursor`, `pl-opencode`,
  `pl-status` and `pl-doctor` are gone. `orchestrator_capabilities` is the
  provider catalog; delegated threads replace wrapper runs.
- The reviewer is chosen by who wrote the code, so Codex-written work is
  reviewed by Claude, and there is no Claude fallback for Claude-written work;
  Claude reviewing Claude (the `claude-only` profile) is labelled degraded.
- The planner asks which models each role uses at read-in.
- UI review uses T3 preview tools instead of the Browser pane.
- Orchestrators continue after compaction when they can verify their state.
  [Handoff triggers](skills/t3-implementation-orchestrator/references/shared-protocol.md#orchestrator-handoff)
  apply equally across providers. Counts are for review.

From Codex delivery-workflow 1.8.4 (ideas restated, not copied): limited
confirmations never clear high-impact work alone; ask the same reviewer to
clarify before adjudication; the `unconfirmed` authorship label; reconcile
before repeating an uncertain tracker write; parallel reviews of separate
candidates; every launcher passes the adopted release pin. Unlike the Codex
edition, roles run on any provider and implementers run on the
orchestrator's provider (Codex in `default`, Claude in `claude-led`).

## Ponytail

`pl-planner` invokes the ponytail-plan skill (lock the goal, simplify only the
route) and `pl-implementer` the ponytail skill (smallest working change) when
the provider has them, and follow the same principles otherwise. Reviews
check the result (DESIGN.md H17): `pl-verifier` reads each phase diff with the
ponytail-review lens and reports over-engineering as nonblocking `simplicity:`
findings, and the conformance check looks for it across the range, so the
planner can schedule a cleanup slice or accept it at the milestone.

## Tools and tests

`bin/pl-handover-check <entry> [docs…]` checks, with git only, that a clone of
the pushed branch is enough to continue; it reports T3 thread ids in durable
text as information. `bin/pl-conformance between | milestone | gate` reads the
conformance record lines from a plain records file and prints which lanes a check lists, at which
commits and over which ranges, or whether the milestone gate's conformance
condition holds (DESIGN.md H19, a trial); read-only, needs git and python3. Tests:
`bash tests/run.sh` (handover check, conformance script, manifests, profiles) and `python3 tests/check-links.py` (cross-references).

## Layout

```text
delivery-workflow-t3/
  .claude-plugin/plugin.json      Claude manifest
  .codex-plugin/plugin.json       Codex manifest
  skills/t3-roadmap-planner/         SKILL.md, references/, agents/openai.yaml
  skills/t3-delivery-owner/          SKILL.md, references/, agents/openai.yaml
  skills/t3-implementation-orchestrator/
                                  SKILL.md, references/, agents/openai.yaml
  agents/{pl-implementer,pl-planner,pl-ui-reviewer,pl-verifier}.md
  bin/{pl-handover-check,pl-conformance}
  profiles/{default,claude-only,cost-tiered}.json
  tests/{run.sh,check-links.py,check-profiles.py,check-profile-keys.py}
```
