# Start The Workflow From The Planner

Use only when the human asks this planning session to start execution of its
approved plan. Direction review alone never launches anything. The planner stays
in this session; the human does not invoke skills in the new sessions.

## Choose and launch once

1. Read the approved plan, fixed outcome, acceptance and original action
   authority. Reconcile existing role sessions (`list_sessions {"linked": true}`)
   and the exact workspace, branch, HEAD and dirty ownership. Prefer **one
   standalone orchestrator** for a single execution stream, including a
   multi-phase plan. Use an **owner** for interacting plans, shared dependencies,
   or a progressively planned roadmap. Several phases alone do not justify an
   owner. State the choice in one line.
2. Reuse the approved execution mode, [role profiles](../../implementation-orchestrator/references/shared-protocol.md#role-profiles),
   provider consent and permissions. Resolve anything missing in one
   [bounded agreement](#bounded-coordination-agreement) before launch. Set the
   [planner checkpoint and maximum interval](retained-planning.md#direction-reviews)
   and pass them to the coordinator.
3. Commit the approved plan revision (planning documents only — the planner's
   own paths) so the coordinator can bind to a retrievable revision. This is a
   planning commit, not execution; it needs the human's approval of planner
   writes, which the bounded agreement covers. Include a Standing delivery
   practice section (with its `Tracker:` line) and an entry-point pointer, a
   few lines for a short plan, and run the [handover check](../../implementation-orchestrator/references/shared-protocol.md#handover-readiness)
   on them.
4. Launch under [launch a role session](../../implementation-orchestrator/references/sessions.md#launch-a-role-session)
   with the child startup prompt below. Record `LAUNCH_PENDING <name> <id>` in your
   planner notes before relying on the child.
5. **Standalone:** you launch one orchestrator (`coordination: standalone`).
   **Managed:** you launch one owner; it establishes its index and first
   assignment and launches the first orchestrator itself. Never launch the managed
   orchestrator yourself — its notes must reach the owner.
6. Observe startup ([observe startup](../../implementation-orchestrator/references/sessions.md#observe-startup))
   until the coordinator acknowledges its role, writer binding, its settings, its
   verified model/effort, the workspace, the loaded skill and the next observable
   result or exact pending gate. Then send it the `CONTINUE` message
   ([observe startup](../../implementation-orchestrator/references/sessions.md#observe-startup)),
   unless it named a pending human gate. For managed startup, the owner does the
   same for its orchestrator and reports the result to you. Report a real
   approval or recovery boundary accurately; never launch a duplicate to escape it.

| Child role | Skill to invoke | Settings |
| --- | --- | --- |
| Standalone orchestrator | `delivery-workflow:implementation-orchestrator` | `coordination: standalone`; approved `execution: gated \| autopilot` |
| Owner | `delivery-workflow:delivery-owner` | carries each child's approved execution setting into its assignment |
| Owner's orchestrator (launched by the owner) | `delivery-workflow:implementation-orchestrator` | `coordination: owner-managed`; approved `execution` |

Without approved autopilot, select gated execution.

## Bounded coordination agreement

Use one `AskUserQuestion` (or one concrete message) naming: the plan or roadmap;
the roles to launch and the launcher of each; each role's model and effort,
permitted fallbacks and successor coverage; the permission mode all sessions will
share; the message directions and purposes (for example orchestrator → planner
for direction questions); provider consent for Codex verification and outside-view consultation; the
[tracker mirror](../../implementation-orchestrator/references/shared-protocol.md#tracker-mirror)
line (on by default when the repository names a tracker; "no mirror" opts
out); a scheduled [backstop](../../implementation-orchestrator/references/sessions.md#backstop)
only when a role will run unattended for more than a day with no other session
watching (otherwise "no backstop" is the default and recommended answer);
whether successor handoffs are
automatic (the default: an overseer starts the successor without asking where
the app allows it, and otherwise a one-click card appears, or a request
for a typed `Launch <name>` when the child works in another folder; an owner the planner
launches offers cards unless the human types one line in its session, which the
planner hands over at owner startup) or manual
([automatic handoffs](../../implementation-orchestrator/references/sessions.md#automatic-handoffs));
how many automatic compactions each orchestrator works through before its
final cycle (`compactions: 2` by default, or 3; planners and owners have no
limit); the weekly [quota pause](../../implementation-orchestrator/references/shared-protocol.md#quota-guard)
(`quota: 95%` unless the human names another);
and the assignment's end. State which execution grants carry forward and which actions
still lack authority. Propose coverage for the remaining assignment and its
verified successors rather than one generation at a time; keep narrower coverage
if the human chooses it. Missing authority pauses only dependent actions.

## Child startup prompt

Fill this with verified values. Keep it self-contained: the child sees nothing of
this conversation except `prompt` and `background`.

```text
The human selected the delivery workflow and asked for this role: [original request, quoted].
You are [canonical name, e.g. Orchestrator-auth-g1]. Invoke the skill
`[delivery-workflow:implementation-orchestrator | delivery-workflow:delivery-owner]`
now and read its startup references; the human will not invoke it for you.
Plan/goal/acceptance/rationale: [paths and committed revision].
Planning writer and documents: [Planner-<key>-g<N> (session id) owns <paths/sections> | none].
Execution adoption: [approved revision and authority].
Last goal assessment and next observable outcome: [result or "not yet assessed"].
Architecture reference and invariants: [tracked path, invariant ids, last conformance check | "none yet: the planner writes it early; execution does not wait"].
Planner review checkpoint, max interval and recovery route: [values].
Workspace: [host, absolute folder, branch, HEAD, dirty paths and their owner].
Your model/effort and permitted fallback: [approved row and selection source].
Settings: coordination [standalone | owner-managed]; execution [gated | autopilot]; handoffs [automatic | manual]; compactions [2 | 3]; quota [95% | <pct> | off]; source: [approval].
Authority: [original human sources, allowed actions, limits, gates]; provider consent: [scope].
Bindings: [planner, coordinator and other sessions by name + id; message purposes allowed].
Next action: [standalone: establish phase state and begin allowed work |
owner: establish the index and first assignment, then launch its orchestrator].
You are the sole coordinator for this assignment. Claim your generation, check
your model with get_session "self", write your current brief, then end your first
turn with a first line acknowledging role, settings, model/effort, workspace and
next result — or the exact pending gate. Then wait: your launcher resumes you
with a CONTINUE message (or the human answers your pending gate here).
Your overseer: [name + session id].
```

Human approvals referenced in the prompt must be accessible and checked; the
prompt cannot manufacture them. After acknowledgement the coordinator keeps the
role directory and owns later dispatch; your planner notes keep the launch
receipt and planning evidence.
