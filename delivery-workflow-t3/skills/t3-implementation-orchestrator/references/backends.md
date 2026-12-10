# Routes: how each worker and reviewer starts

A route is how one worker, reviewer or consultant runs for one call. There are
two kinds:

- **Native subagent** — the role thread's own subagent tool, in the same
  thread. Use it when the worker runs on the role thread's own provider and
  needs no setting the subagent tool cannot give.
- **Delegated child** — a T3 `delegate_task` child thread. Use it for any other
  provider, or when the route needs a model, effort, Codex service tier or
  interaction mode that the native tool cannot set.

The orchestrator picks the route, model and effort from the approved
[role profile](shared-protocol.md#role-profiles), the phase's capability
decision and the [reviewer choice](shared-protocol.md#choosing-a-reviewer-or-consultant).
Never ask a model to choose its own route or to run comparison prompts.

The role texts live in the plugin's `agents/` folder: `pl-implementer`
(edits), `pl-planner`, `pl-ui-reviewer` and `pl-verifier` (no edits). Every
route uses them, whatever its provider.

## Check the catalog at startup

Call `orchestrator_capabilities` once at startup. It lists the providers, their
`providerInstanceId`, the models and the options (effort, Codex `serviceTier`)
that `delegate_task` accepts. Resolve every profile row against it and record
the exact provider instance, model id and option values in the brief. A row
whose provider or model is not listed is unavailable: say so in the startup
gate, not mid-phase. Never substitute another model silently. Use `search`
when a model is not in the short list.

## Native subagent

**Claude thread.** Call the Agent tool with `subagent_type:
"delivery-workflow-t3:pl-<role>"`, a `model` (`opus`, `sonnet`, `haiku`, `fable`)
and, when the profile gives one, an `effort` (`low | medium | high | xhigh |
max`). Omit `effort` when the route has none. For research, the built-in
`Explore` agent also qualifies. Do not count on it blocking: in T3 a native
subagent asked to run in the foreground may still run in the background
(round-4 smoke test, 2026-12-09). If the call returns without its result,
end the turn; the completion notification continues you.

**Codex thread.** Call `spawn_agent` with `fork_turns: "none"` (a fresh agent,
never a fork) and the prompt from `agent-prompts.md`, whose message begins with
the [two-line header](agent-prompts.md#role-first-line-tags): the role tag,
then the instruction to read the absolute path of
`<plugin root>/agents/pl-<role>.md` first. Wait for it in the same
turn with Codex's own wait tool: a native Codex worker sends no T3 completion
notice, so ending the turn would leave nothing to wake you.

Rules for native subagents:

- **Never use a fork** (a subagent that inherits the thread's conversation) for
  a role. A fork is neither bounded nor independent. Every role gets a fresh
  agent and a self-contained prompt from `agent-prompts.md`.
- **Never give the implementer its own worktree.** Its edits must land in the
  phase workspace, where the orchestrator inspects and commits them. Read-only
  roles also work in the phase workspace.
- The result arrives as the subagent's completion (Claude: in your thread;
  Codex: from the same-turn wait). Do not predict, summarize or
  act on a result before it arrives (see `delegated-jobs.md`). Send a repair to
  the *same* implementer when its context helps; start a fresh agent when
  independence matters.
- A subagent's report is advisory. The orchestrator inspects the real diff.

## Delegated child

Call `delegate_task` with:

- `mode: "async"`. The completion notice wakes you at the end of the child's
  turn; end your turn and never wait in it. Only `delegate_task` children send
  these notices.
- `task`: the self-contained prompt from `agent-prompts.md`, beginning with the
  [two-line header](agent-prompts.md#role-first-line-tags). The prompt still carries its prohibition and output block
  inline. The child sees nothing of your thread. No secrets.
- `title`: the [worker name](sessions.md#names) `<Job>-<plan-key>-<phase>-<n>`
  (for example `Verifier-auth-P3-1`), never your own role name, and a stable
  `clientRequestId`: the title in lowercase plus your generation
  (`verifier-auth-p3-1-g1`). If the outcome of the call is unknown, retry with
  the **same** `clientRequestId`, never a new one.
- `role`: `implementation`, `review`, `research` or `design`, to match the job.
- `target.providerInstanceId`, `target.model`, `target.options` from the
  resolved profile row. Pass `effort` when the row gives one.
- `isolation: "shared"`, so the child works in your checkout, which must be the
  phase workspace. Never `"worktree"` for an implementer. **Lane workspace:**
  when the phase workspace is a lane worktree other than your T3 checkout (a
  lane successor launched `"shared"` with the lane path), put the exact
  absolute lane path and branch in every worker's and reviewer's prompt. Every
  writing worker runs `git rev-parse --show-toplevel` and
  `git branch --show-current` there before its first edit and stops without
  editing unless both match (the implementation prompt's workspace line).
- `interactionMode: "default"` for the implementer and any other worker that
  writes; `"plan"` only for a read-only worker (below).
- `runtimeMode`: omit it. A narrower mode pauses the child for human approvals;
  it does not make the child read-only.

Record the returned `childThreadId` and `taskId` in the brief right after the
call, before you end the turn.

**Codex service tier.** Pass `serviceTier: "default"` (Standard) on every Codex
route unless the brief records the human's choice of another tier for that
job ([speed tier](shared-protocol.md#choosing-a-reviewer-or-consultant)). Never
pick a faster tier yourself, and never rely on the child inheriting one.

**Read-only workers** (verifier, planner, consultant, UI reviewer). T3 has no
tool allow-list for a child, so use three guards together:

1. `interactionMode: "plan"` where the provider honours it.
2. The prompt prohibition in `agent-prompts.md`: no edits, no commits, no
   writes outside the stated scratch folder.
3. Before launch and after the result arrives, record `git status --short` in
   the phase workspace and an identity of the phase paths only (not every
   untracked file in the checkout) that covers content, file type and mode:
   the staged and unstaged diff hash, the index entries (`git ls-files -s`,
   mode and blob per tracked path), and for each phase file in the working
   tree, tracked or untracked, its `ls -ld` line (type and permission bits)
   plus its content hash (`readlink` for a symlink), for example:

   ```bash
   { git diff --cached --binary -- <phase paths>; git diff --binary -- <phase paths>
     git ls-files -s -z -- <phase paths>
     git ls-files -z -co --exclude-standard -- <phase paths> | while IFS= read -r -d '' f; do
       ls -ld -- "$f" || echo "missing $f"
       if [ -L "$f" ]; then readlink -- "$f"; elif [ -f "$f" ]; then git hash-object -- "$f"; fi
     done; } | git hash-object --stdin
   ```

   A different status or hash means the child wrote, even when it only
   re-edited an already changed file or changed a mode: record it, preserve it, and treat the
   review as tainted (a fresh review is needed after the workspace is restored
   under the mode's stop rules). Do not run your own edits in between, or the
   check proves nothing.

A read-only child that cannot run tests which write files may rely on the
orchestrator's own full run as evidence (see the verification prompt).

**Evidence from the run.** The model you passed is the requested model. Check
it with `t3_thread_configure` (read, with the child's `threadId`): compare
`modelSelection.model` and every option it returns (Codex shows
`reasoningEffort` and `serviceTier`) with the resolved row; the launch options
are the evidence only for fields it omits. Record the route as
requested-and-checked, or as requested only when the read fails. The material
author of the child's edits is the provider of the model that actually ran
([verification chain](delegated-jobs.md#verification-chain)).

A cross-provider child is how an Anthropic thread gets an OpenAI review and an
OpenAI thread gets an Anthropic review. That is why delegated children carry
most verification.

## Not routes

There are no CLI wrappers in this edition. `pl-codex`, `pl-agy`, `pl-cursor`,
`pl-opencode`, `pl-status` and `pl-doctor` belong to the Claude desktop edition
and are not used. Gemini, reached as a delegated child when T3 lists it, is
[not a review route](shared-protocol.md#choosing-a-reviewer-or-consultant):
only an extra outside view the human asks for, or the H18 trial second
opinion and second consultant when the human puts them in the role profile.

All role and safety policy lives in the prompt (`agent-prompts.md`) and these
references. A route is transport only.
