# Context Rollover

Read only when context rollover is due or a successor resumes. This transfers
primary orchestration, not implementation. Monitoring and factual handoff
preparation need no planner, verifier, separate phase, or routine approval.

## Safe transfer

1. Use an existing checkpoint before the next substantial step. Drive every
   delegated handle to terminal completion under `delegated-jobs.md`; preserve
   services and workspace changes. Do not launch a successor while a worker,
   verifier, or operational write is still in flight. If safe quiescence is
   impossible, save known state/handles and report the limitation without
   launching a competing orchestrator.
2. Update the existing current-status summary with phase and exact gate, next
   authorized action, repository/host/worktree, branch/HEAD, dirty-path
   ownership, accepted evidence/conditions, relevant service targets, approvals
   and exclusions, unresolved decisions, and the active profile. Reference
   existing receipts instead of copying logs, diffs, or full chat history.
   Run the [handover check](shared-protocol.md#handover-readiness) and put its
   `Handover:` result in the brief; a gap is carried, not fixed in a rush.
3. Write a concise handoff packet (under about 60 lines; it points to the
   brief instead of repeating it, and names the few files the next step needs) to a unique file in the OS temporary directory.
   Include absolute pointers to the canonical plan and current status, source
   session/approval references when available, selected phase skill, transfer
   generation, unique transfer token, exclusive-claim location/mechanism,
   preserved gate, and exact next action. Summarize human authorization with its
   evidence; omit secrets, credentials, and unnecessary personal data. The
   existing status summary remains durable authority if the temporary file
   expires.
4. Verify that automatic successor creation is explicitly authorized by the
   user or approved envelope (`handoffs: automatic` in the brief —
   [automatic handoffs](sessions.md#automatic-handoffs)) and supported by the
   active surface. With `manual`, still do this step and signal; the overseer
   asks the human before launching. Record the
   new generation, handoff pointer, transfer token/claim location, and source
   relinquishment before dispatch. After dispatch, the source performs no more
   workspace, tracker, operational, or phase mutations; it may only observe
   startup and report the successor. This prevents simultaneous primary owners.
5. The launcher ([who launches](#who-launches-the-successor)) starts exactly one fresh primary session with the continuation prompt below
   and access to the existing phase workspace. Do not use a `pl-*` subagent, an
   Agent-tool fork, or any history-preserving fork as a context reset. Do not
   create a new checkout or worktree, reset/clean/stash work, or restart services
   to make rollover convenient. Preserve the user-approved profile; do not
   silently force a new orchestrator model.
6. Observe startup through the returned handle and a compact status snapshot.
   Confirm the successor has reconciled workspace identity and claimed the
   recorded generation before reporting successful transfer. Do not wait for the
   whole remaining plan or repeatedly poll unchanged progress. Report the
   successor session and preserved next step, then end source execution.

### Who launches the successor

Links between sessions do not transfer: a session's turn-end notes go to
whoever started it. So a successor is started by the role's **overseer** (see
[overseer and launcher](sessions.md#overseer-and-launcher)), which thereby
becomes its launcher. The source prepares the transfer itself, including its
relinquishment, and only then asks for the launch:

| Source session | Overseer, who launches the successor | Source does |
| --- | --- | --- |
| Managed orchestrator | the current owner | Steps 1–4, then ends its turn (or messages the owner if the owner is not its launcher) with first line `HANDOFF_DUE <name>: packet <path>` |
| Owner started by the planner | the current planner | Same, to the planner |
| Standalone orchestrator started by the planner | the current planner | Same, to the planner |
| Owner or orchestrator the human started directly | itself (the human oversees it) | Steps 1–6 itself |
| Planner (the human's session) | itself | Steps 1–6, then rebinds its children (below) |

Step 4's relinquishment is recorded by the source in its own brief before it
asks; the overseer never writes it on the source's behalf. After asking, the
source makes no further role writes.

The source ends its turn with `HANDOFF_DUE` as the first line, because the app
may allow an automatic start on a turn a child's note began
([automatic handoffs](sessions.md#automatic-handoffs)). After a rebind, that note
reaches the retired overseer, which does not launch. The current overseer gets
the `SendMessage`, and its start is refused, so a rebound child's handoff always
becomes a card. With `handoffs: automatic` the overseer launches without asking
the human where the app allows it; with `manual` it asks the human first.

When an **overseer** is replaced, its existing children stay linked to the
retired session. The new overseer sends each active child its name and session
id by `SendMessage` and waits for each child to acknowledge the rebinding in its
brief. From then until that child itself hands off, the child sends every
actionable event — outcome checkpoints, decisions, stops, `HANDOFF_DUE`,
completion — by `SendMessage` to the overseer recorded in its brief, not only in
its turn-end note. The child's next successor is launched by the new overseer,
which restores the link.

### Claude Code surfaces

- **Claude desktop app (Code tab):** the launcher starts the successor under
  [launch a role session](sessions.md#launch-a-role-session): `context: "fresh"`,
  the continuation prompt as `prompt`, the exact recorded worktree as its folder
  with `use_worktree: false`, the approved model/effort, and the same permission
  mode. Never use `context: "fork"` or `hand_off_to_session` — both carry the
  heavy history forward. Its first turn-end note is the startup handle; a started
  but unreported session is not a confirmed claim. If the app refuses the start
  (for example on a turn a message or an automated event began), offer the same
  brief as an `own_initiative` card, start the turn's first line with
  `HANDOFF_CARD`, and stop — that is a one-click manual handoff. A card opens
  only in the launcher's own folder or a new worktree; when the recorded
  worktree is another folder, ask the human for a typed `Launch <name>` instead
  ([launch a role session](sessions.md#launch-a-role-session)).
- **Terminal CLI or any surface without a session-start tool:** automatic rollover
  is unavailable. Complete steps 1–3, then give the user the continuation prompt
  and a single command to run from the recorded worktree (for example
  `claude "$(cat <packet>)"` from that directory) and stop. That is a manual
  handoff, not a transfer; do not claim success.
- If the surface cannot give the successor access to the recorded worktree, stop
  without workspace mutation.

Initial creation carries continuation instructions; it does not authorize
messaging unrelated sessions.

## Successor contract

Read the packet, current status, the plan sections the next step needs, and applicable instructions.
Before any action beyond read-only reconciliation, verify recorded host,
repository/worktree, branch/HEAD, changed-path ownership, service/evidence
conditions, and inherited human authority. Check that the generation and transfer
token match and the source is relinquished. Claim that generation exclusively
before other mutations with the claim file in the role's durable claims folder
([exclusive claims](sessions.md#exclusive-claims)). Bind the
claim to the actual successor session identity or a fresh per-session identity,
not the shared transfer token alone. Reject a generation already claimed in the
status summary or ownership primitive; a duplicate successor stops without phase
writes. Only the existing claimant may reuse its verified exclusive ownership
when resuming that same session. If exclusivity cannot be established, stop
rather than use read/check/overwrite as a lock. Record the successful claimant in
the existing status summary. Unexpected divergence or insufficient
access/authority requires the mode's stop gate; do not rebind the plan to another
checkout.

**Lean startup.** Read the packet and the brief, and the references the next
step needs. Open plan sections, history, evidence and other references only when
a step needs them, and don't reread what the packet says is settled. Authority
and ownership checks are never skipped as settled. Reconcile the workspace with
short commands (`git status --short`, `git log --oneline -3`, the claim file),
not full diffs. A planner whose practice records `watch: hook` lists the
comments on each mirrored issue once ([tracker mirror](shared-protocol.md#tracker-mirror)). Aim to be under about 100k tokens when you first end a
turn after the claim (a target not yet met: the session itself starts near 73k,
and successors have measured 120–150k); record the figure in the CTX
line's `basis=` field so the next packet can be tuned.

Resume the recorded next step within the original envelope. Gated mode carries
pending commit/continuation approval unchanged; autopilot carries its frozen
scope, commit authority, and stop gates unchanged. Do not restart Phase 1, rerun
valid audits, waive blockers, or infer permission from a handoff summary alone.
Reconcile authorization against available original user approval evidence; if
it cannot be established, ask for the missing decision before dependent work.
Keep the same delegated role separation and monitor context at later checkpoints.

## Failure and recovery

If creation or startup fails, preserve the workspace and packet and report the
exact limitation. An unknown launch outcome must be reconciled using returned
handles, recorded ownership, or the surface's session listing before any retry;
never blindly create another successor. The source may reclaim ownership only
after confirming that no successor is active or can still start. Otherwise stop
and keep ownership unresolved. Do not automatically archive sessions, tear down
the worktree, or remove another actor's claim. If all approved work is complete,
update state and report completion rather than launching an idle successor.
Pending approval for remaining approved work may transfer when rollover is
authorized; the successor retains that gate without advancing past it. If the
only possible next work is outside the approved plan, report that decision
instead of launching a successor merely because context is large.

## Continuation prompt

```text
Continue the approved phase plan as its fresh primary orchestrator.
Read [absolute handoff path] and [absolute current-status/canonical-plan paths].
Source session/approval evidence: [verified references or exact available evidence].
Host and exact phase workspace: [host/path]; branch/HEAD: [recorded identity].
Transfer generation/token and exclusive-claim location: [generation/token/path].
Role and settings: [delivery-workflow:implementation-orchestrator | roadmap-planner | delivery-owner]; coordination/execution/handoffs/compactions/quota; profile.
Architecture reference, invariant ids and last conformance check: [path, ids, verdict/commit | none recorded].
Preserved gate and next authorized action: [gate/action].

Follow the selected role skill and the successor contract in
skills/implementation-orchestrator/references/context-rollover.md of the
delivery-workflow plugin.
First reconcile identity, ownership, evidence conditions, and original authority
read-only; then exclusively claim the generation using your distinct session
identity before other mutations. Stop if already claimed or exclusivity cannot
be established. Report that startup result briefly. Use the exact phase
workspace for every command; do not substitute a default checkout. Preserve
pending approvals and all exclusions, reuse still-valid evidence, and continue
only authorized work.
```
