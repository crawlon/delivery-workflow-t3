# Agent instructions for delivery-workflow-t3

The plugin lives in `delivery-workflow-t3/`; the repository root holds the
marketplaces (`.claude-plugin/marketplace.json`,
`.agents/plugins/marketplace.json`) and `DESIGN.md`.

Before changing `delivery-workflow-t3/`, read
[maintenance/delivery-workflow-t3.md](maintenance/delivery-workflow-t3.md):
the twice-weekly review, the release checklist and both sibling sync logs.

## Rules

- **DESIGN.md is binding.** Every rule file must agree with it. If a change
  needs a different decision, change DESIGN.md first (a human decision gets an
  `H` row; an author default gets an `A` row with its reason), then the rule
  files. Where they disagree, DESIGN.md wins until the rule file is fixed.
- **Restate, never copy.** The Claude edition (`crawlon/claude-skills`) and
  the Codex edition (`crawlon/delivery-owner`) are sources of ideas. Write each
  idea in this repository's own words; do not paste their text. Before a
  release, check both for changes in the areas you touched and record the
  check in the CHANGELOG entry's closing `Claude sibling:` and `Codex sibling:`
  lines and in the ledger's sync logs.
- **One regression scenario per behaviour change.** Every change to what a role
  does adds or updates a scenario in
  `skills/t3-implementation-orchestrator/references/delivery-policy-scenarios.md`,
  and a script change adds a case to `tests/run.sh`.
- **T3 only.** Coordination uses T3 tools (`delegate_task`, `t3_thread_*`,
  `orchestrator_capabilities`, `preview_*`). Do not reintroduce CLI bridges or
  Claude desktop session tools.
- **Both hosts.** Keep `.claude-plugin/plugin.json` and
  `.codex-plugin/plugin.json` on the same name and version; bump both, and add
  a CHANGELOG entry, for every release. Each role skill keeps an
  `agents/openai.yaml` with `allow_implicit_invocation: false`.
- **Profiles** use T3 provider instance ids, model ids and option ids that
  `orchestrator_capabilities` lists; they are recommendations the planner
  offers, not silent defaults.

## Tests

Run both before any commit:

```bash
bash delivery-workflow-t3/tests/run.sh
python3 delivery-workflow-t3/tests/check-links.py
```
