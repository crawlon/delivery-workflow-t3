# Backends: transports for each role's LLM

A role runs on exactly one backend per call:

- **Inside Claude** — the Agent tool (`claude-subagent`). This is how planning,
  implementation, UI review, consultation, and the fallback verifier run.
- **Outside Claude** — Bash wrappers in the plugin's `bin/` (on the Bash PATH)
  that call an external CLI non-interactively. The shipped profiles use only `pl-codex`,
  for the primary verifier and outside-view consultation. `pl-agy` (Gemini via
  Antigravity), `pl-cursor` and `pl-opencode` remain available for custom profiles.

The orchestrator picks the backend, model, and effort from the active profile and
the phase's capability decision. Never ask a model to choose its own route or to
run comparison prompts.

## claude-subagent (Agent tool)

Call the Agent tool with `subagent_type: "delivery-workflow:<name>"`, a `model`, and —
when the profile gives one — an `effort`:

| subagent | role | edits? |
|---|---|---|
| `delivery-workflow:pl-implementer` | implementer | yes |
| `delivery-workflow:pl-planner` | planner | no |
| `delivery-workflow:pl-ui-reviewer` | UI/UX reviewer (Browser pane) | no |
| `delivery-workflow:pl-verifier` | verifier | no |

Models available through the Agent `model` parameter:

| alias | model | use in the shipped profiles |
|---|---|---|
| `opus` | Claude Opus 5.5 | planner, strong-tier implementer, fallback verifier for routine and basic phases |
| `sonnet` | Claude Sonnet 5.5 | routine-tier implementer, UI reviewer |
| `haiku` | Claude Haiku 5.5 | basic-tier implementer |
| `fable` | Claude Fable (currently 5.2) | deep consultant, chunk reviewer, fallback verifier for strong-tier and high-impact phases, adjudicator for disputed findings (see `shared-protocol.md` → Choosing a reviewer or consultant) |

`effort` is `low | medium | high | xhigh | max`. The profile is the explicit
instruction that allows setting it; when a route has no `effort`, omit the
parameter. Record the alias, the model it resolved to, and the effort in durable
state.

Rules specific to this harness:

- **Never use a fork** (`subagent_type: "fork"`) for a role. A fork inherits the
  orchestrator's whole conversation, so it is neither bounded nor independent.
  Every role gets a fresh agent and a self-contained prompt from
  `agent-prompts.md`.
- **Never pass `isolation: "worktree"` to the implementer.** Its edits must land in
  the phase worktree, where the orchestrator inspects and commits them. Read-only
  roles also work in the phase worktree.
- Subagents run in the background; the result arrives as a task notification.
  Do not predict, summarize, or act on a result before it arrives (see
  `delegated-jobs.md`). Use `SendMessage` to give the *same* implementer a repair
  when its context helps; start a fresh agent when independence matters.
- A subagent's report is advisory. The orchestrator inspects the real diff.

## codex → `pl-codex` (+ `pl-status`)

The plugin's `bin/` is on the Bash PATH: call `pl-codex`, `pl-status`, and
`pl-doctor` by name. (`${CLAUDE_PLUGIN_ROOT}` is not set in Bash; do not use it.)

```text
pl-codex <plan|ask|impl> --model <id> [--effort LEVEL] [--tier standard|fast|ultrafast] [--run-dir DIR] [--cd DIR] [--prompt-file F] "<prompt>"
pl-codex ask --model gpt-6.2-sol --effort high --run-dir <dir> --cd <worktree> --prompt-file <brief>
pl-codex ask --model gpt-6.2-astra --effort high --run-dir <dir> --cd <worktree> --prompt-file <brief>   # high-impact
pl-status <run-dir|latest>
pl-status --watch <run-dir>
```

What `pl-codex` does for you:

- **Clean output.** Codex runs with `--json --ephemeral -o`. Stdout carries only
  the final message (the verdict block); the event stream goes to
  `<run>/events.jsonl` and Codex's stderr to `<run>/stderr.log`. Read those only
  to diagnose a failure, never as routine output.
- **A run directory per call** (`--run-dir`, else a new dir under
  `${TMPDIR}/pl-runs`), with a `status` file (`state`, pids, model, effort,
  tier, start/end, `rc`). Choose `--run-dir` yourself (for example
  `<scratchpad>/pl-runs/p3-verify-1`) so you know where to look before the job
  ends, and record it in durable state.
- Start every command with `pl-codex` / `pl-status` — no `VAR=value` prefix and
  no `cd … &&` — so the user's allow rules (`Bash(pl-codex *)`) match and no
  approval prompt interrupts the loop. Use flags instead of env vars.
- **Deadline:** `PL_MAX_SECONDS` (default 1800 for plan/ask, 3600 for impl) →
  exit `124`, state `timed_out`.
- **Stall watchdog:** no new Codex event for `PL_STALL_SECONDS` (default 600) →
  the Codex process group is stopped, exit `125`, state `stalled`. A hung call
  therefore ends on its own within about ten minutes of going silent.
- **Empty final message** → exit `65`, state `failed`.
- `plan`/`ask` run `-s read-only`, so a verifier may be unable to run tests
  that create files; the orchestrator's own full run is the evidence for them
  (see the verification prompt). `impl` runs `-s workspace-write
  --approve-for-me`. Never pass `--dangerously-bypass-approvals-and-sandbox`.
  `--effort` sets `model_reasoning_effort`. `PL_CODEX_SKIP_GIT=1` adds
  `--skip-git-repo-check`.
- **Standard tier.** Every call runs at Codex's Standard tier, even when fast
  mode is on in `~/.codex/config.toml`. Pass `--tier fast` or
  `--tier ultrafast` only when the brief records the human's choice for that
  job ([speed tier](shared-protocol.md#choosing-a-reviewer-or-consultant)).
  The run's `status` file records the tier.

How to run and watch it:

1. Write the brief to a file in the scratchpad and launch `pl-codex` with Bash
   `run_in_background: true`. The exit notification is the terminal result.
2. Right after launching (it waits up to 60 s for the run to appear), arm one
   **Monitor** with
   `pl-status --watch --interval 15 <run-dir>` (`timeout_ms` 1800000). It stays
   silent while the run is healthy and emits a line only when health turns
   `quiet` or `unknown`, and when the run ends or dies, then exits. Every line
   wakes you, so a healthy run costs no extra turn. Your overseer receives a note at
   every turn end, so when a line wakes you and nothing needs deciding, end the
   turn with one line starting `NO ACTION:` (see [events](sessions.md#events-instead-of-polling)). A `quiet` line is information, not failure:
   high-effort reasoning can go silent for minutes. The watchdog decides when
   silence is a stall. If the Monitor expires while the run is still alive,
   re-arm it once.
3. Whenever you need to know — the user asks, a `quiet` line arrived, or you are
   about to decide something that depends on the result — run
   `pl-status <run-dir>` once. It reads only metadata (elapsed, idle seconds
   since the last event, event count, last event type), never the prompt or
   output. Exit codes: `0` running, `1` finished, `2` dead, `3` unknown state
   (report it; do not treat it as finished).
4. `health=dead` means the wrapper vanished without a terminal state (for example
   the session was killed). Treat it as a terminal transport failure: record it,
   then follow the verifier chain. Never start a second call for the same role
   while one is `ok` or `quiet`.
5. Do not loop `sleep` + `pl-status` yourself, and do not read `events.jsonl` to
   follow progress.

A Codex verdict is cross-provider relative to the Claude orchestrator and Claude
implementers — that is why it is the primary verifier.

## Optional: Antigravity → `pl-agy`

Wraps the Antigravity CLI (`agy -p`) for a Gemini outside view the human asks
for. It is [not a review route](shared-protocol.md#choosing-a-reviewer-or-consultant):
never a profile's verifier, fallback or adjudicator. Same
run directory, `status` file, deadline, stall watchdog and exit codes
as `pl-codex`, so `pl-status` and the Monitor steps above apply unchanged.
Roles: `plan` and `ask` only; there is no `impl`.

```text
pl-agy ask --model gemini-4-neon-high --run-dir <dir> --cd <worktree> [--add-dir <folder>]... --prompt-file <brief>
```

- **Read-only by construction.** It runs agy's Default mode with `--sandbox`
  and a session-only rule that allows commands. The OS sandbox makes the
  workspace and home read-only and blocks the network; only `/tmp` is
  writable, so a reviewer can run tests that write only there. File edit and
  write tools still need approval, which headless mode refuses. Plan mode is
  not used: it writes a plan and waits instead of answering.
- **A refusal ends the run.** Headless agy stops with no output at the first
  refused tool. The wrapper puts a short operating note before the prompt and
  reports any refusal as `failed` with `reason=denied:<actions>`, and an answer
  cut off early (`finished_reason` set) as `reason=finished:<why>`. Treat it like a
  transport failure: retry once with the brief made more explicit, then drop
  the outside view and tell the human. Name every folder the brief reads outside `--cd` with `--add-dir`;
  reads outside the workspace are refused too.
- **Sandbox guard.** agy's log (`<run>/agy.log`) must say the terminal sandbox
  was enabled, and no warning may say it is unavailable; otherwise the run
  fails with `rc 70` and its output is discarded.
- **Auth.** A key file (`~/.config/pl-agy/gemini-api-key`, mode 600, written
  by the human) selects the Gemini API key for that run only (an inherited
  `GOOGLE_API_KEY` is dropped); without it agy uses its saved sign-in. The
  reviewer's commands can see the key in their environment: the operating note
  forbids printing it, and the wrapper redacts the key value from the run
  folder afterwards. Which account pays, and whether the project's code
  may go to it, is provider consent the human gives per project.
- **Models.** Ids carry the effort (`gemini-4-neon-high`); list them with
  `agy models`. Never substitute another model silently.
- The final message comes from agy's last `result` event; token usage goes to
  `<run>/usage`.

## Optional: cursor → `bin/pl-cursor`, opencode → `bin/pl-opencode`

Same contract as `pl-codex`. `pl-cursor` wraps `cursor-agent` (`plan`/`ask` are
read-only; `impl` adds `--force` only when `PL_CURSOR_FORCE=1` and the profile
authorized the workspace). `pl-opencode` wraps `opencode run` with
`provider/model[#variant]` ids. Check model ids before use
(`cursor-agent --list-models`); never silently substitute another model. On macOS,
`SecItemCopyMatching -50` or `EPERM` before any model request is a Keychain
permission failure, not a model failure: retry once, then stop with a
platform-permission gate.

## Common wrapper contract

- First positional arg is the role verb: `plan`, `ask`, or `impl`.
- `--model <id>` is required. `--cd <dir>` sets the working root (default `$PWD`).
- The prompt is the final argument, `-` for stdin, or `--prompt-file <path>`.
- Exit `0` with non-empty stdout = terminal success. Non-zero = terminal
  failure; `124` = deadline (`PL_MAX_SECONDS`), `125` = stalled (`pl-codex`
  only). Lifecycle events go to
  stderr as `PL_EVENT backend=<b> state=started|succeeded|failed|timed_out`.
- Wrappers are transport only. All role/safety policy lives in the prompt
  (`agent-prompts.md`) and these references.
