# delivery-workflow-t3

The T3 Code edition of the delivery workflow: a roadmap planner, an optional
delivery owner and an implementation orchestrator run as T3 threads on any
provider T3 offers, and every phase is reviewed by a provider other than the
one that wrote it.

- Plugin: [delivery-workflow-t3/](delivery-workflow-t3/README.md) (skills,
  worker contracts, profiles, tests)
- Binding design decisions: [DESIGN.md](DESIGN.md)
- Changes: [CHANGELOG](delivery-workflow-t3/CHANGELOG.md)

## Install

The repository is both a Claude and a Codex plugin marketplace. Install for
each provider whose threads should run a role:

```bash
# Claude threads
claude plugin marketplace add /path/to/delivery-workflow-t3
claude plugin install delivery-workflow-t3@delivery-workflow-t3

# Codex threads
codex plugin marketplace add /path/to/delivery-workflow-t3
codex plugin add delivery-workflow-t3@delivery-workflow-t3
```

Register the delivery workspace as a T3 project before starting delivery:
roles launch each other with `delegate_task`, which needs the project id.

## Lineage

Based on the Claude delivery-workflow 1.8.5 (`crawlon/claude-skills`); ideas
from the Codex edition 1.8.4 (`crawlon/delivery-owner`) are restated, never
copied. See the plugin README for how this edition differs from both.

## Maintenance

See [AGENTS.md](AGENTS.md).
