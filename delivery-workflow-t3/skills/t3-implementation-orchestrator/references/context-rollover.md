# Context Rollover

Read only when context rollover is due or a successor resumes. This transfers
primary orchestration, not implementation. Monitoring and factual handoff
preparation need no planner, verifier, separate phase, or routine approval.

## Safe transfer

0. If the handoff is due for context alone and a compaction has happened since
   that decision, reassess first ([context assessment](shared-protocol.md#context-assessment)).
   When the reassessment says `CONTINUE`, record it and keep working; do not
   relinquish or ask for a launch.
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
   brief instead of repeating it, and names the few files the next step needs)
   to a unique file in the role's durable state folder, readable by the
   launcher. Include absolute pointers to the canonical plan and current
   status, source thread and approval references (thread id and item id),
   the [adopted skill release](shared-protocol.md#adopted-skill-release)
   (absolute SKILL.md path and plugin version), transfer generation, unique
   transfer token, exclusive-claim location/mechanism, preserved gate, and
   exact next action. Summarize human authorization with its evidence; omit
   secrets, credentials, and unnecessary personal data. The existing status
   summary remains durable authority if the packet is lost.
4. Verify that automatic successor creation is explicitly authorized by the
   user or approved envelope (`handoffs: automatic` in the brief —
   [automatic handoffs](sessions.md#automatic-handoffs)). With `manual`, still
   do this step and signal; the overseer asks the human before launching.
   Record the new generation, handoff pointer, transfer token/claim location,
   and source relinquishment before asking for the launch. After that, the
   source performs no more workspace, tracker, operational, or phase
   mutations; it may only answer the successor's questions about its own
   records. This prevents simultaneous primary owners.
5. The launcher ([who launches](#who-launches-the-successor)) starts exactly one
   fresh role thread with the continuation prompt below, under
   [launch a role session](sessions.md#launch-a-role-session). Do not use a
   `pl-*` subagent, a fork, or any history-preserving continuation as a context
   reset. Do not create a new checkout or worktree, reset/clean/stash work, or
   restart services to make rollover convenient. Preserve the user-approved
   profile; do not silently force a new orchestrator model.
6. The launcher observes startup under
   [observe startup](sessions.md#observe-startup): the successor acknowledges
   (naming its brief's absolute path) and waits. Confirm in that brief that the
   successor has reconciled workspace identity, checked its model and claimed
   the recorded generation, then send it `CONTINUE <name>: startup verified,
   proceed with <next action>`, exactly as at first startup. When the
   acknowledgement names a pending human gate, send no `CONTINUE`: the human's
   verified answer in the successor's thread releases it. Only then report
   successful transfer. Do not wait for the whole remaining plan or poll
   unchanged progress. Report the successor's name and thread id and the
   preserved next step.

### Who launches the successor

A child's completion notices reach only the thread that delegated it, and that
link cannot move. So a successor is started by the role's **overseer** (see
[overseer and launcher](sessions.md#overseer-and-launcher)), which thereby
becomes its launcher. The source prepares the transfer itself, including its
relinquishment, and only then asks for the launch:

| Source thread | Overseer, who launches the successor | Source does |
| --- | --- | --- |
| Managed orchestrator | the current owner | Steps 0–4, then ends its turn (or messages the owner with `t3_thread_send` if the owner is not its launcher) with first line `HANDOFF_DUE <name>: packet <path>` |
| Owner started by the planner | the current planner | Same, to the planner |
| Standalone orchestrator started by the planner | the current planner | Same, to the planner |
| Owner or orchestrator the human started directly | itself (the human oversees it) | Steps 0–6 itself |
| Planner (the human's thread) | itself, on the human's yes | Steps 0–6, then its successor rebinds the planner's children (below) |

Step 4's relinquishment is recorded by the source in its own brief before it
asks; the overseer never writes it on the source's behalf. After asking, the
source makes no further role writes.

The source ends its turn with `HANDOFF_DUE` as the first line and sends it to
the overseer with `t3_thread_send` when no notice will carry it
([send what no notice will carry](sessions.md#events-instead-of-polling)). With `handoffs: automatic` the
overseer launches the successor with `delegate_task` without asking the human;
with `manual` it asks the human first. A role that launches its own successor
(the last two rows) does so with `delegate_task` the same way; the successor is
its child, and the human works with the successor in the successor's own
thread.

**Rebinding.** When an **overseer** is replaced, its existing children stay
children of the retired thread: their notices still go there. The new overseer
sends each active child its canonical name and thread id with `t3_thread_send`
and waits for each child to acknowledge the rebinding in its brief. From then
until that child itself hands off, the child sends every actionable event —
outcome checkpoints, decisions, stops, `HANDOFF_DUE`, completion — with
`t3_thread_send` to the overseer recorded in its brief, not only in its
turn-end message. The retired overseer launches nothing; it points to the
current one. The child's next successor is launched by the new overseer with
`delegate_task`, which restores the notice link.

### In T3 Code

- The successor is a `delegate_task` child (`mode: "async"`, `isolation:
  "shared"`, title = the new canonical name, `clientRequestId` = that name in
  lowercase, `interactionMode: "default"`) whose `task` is the continuation
  prompt. When the source ran in its own worktree (a parallel lane), the
  overseer still launches the successor with `isolation: "shared"` (never a new
  worktree) and puts the exact absolute worktree path in the continuation
  prompt; the successor works only in that path. Its own checkout is then not
  the lane, so it passes that exact lane path to every worker and reviewer it
  launches, and every writing worker checks the lane before its first edit
  ([lane workspace](backends.md#delegated-child)). No human-opened thread is
  needed, and the successor stays the overseer's child.
- A created child that has not yet reported is not a confirmed claim. A launch
  with an unknown outcome is retried only with the same `clientRequestId`.
- When `delegate_task` is unavailable, rollover is manual: complete steps 0–4,
  give the human the packet path and the continuation prompt to paste into a
  new thread in the recorded workspace, and stop. That is a manual handoff, not
  a transfer; do not claim success. No launcher can send that successor
  `CONTINUE`: tell the human it proceeds once they type `continue` in its
  thread ([without session tools](sessions.md#without-session-tools)).
- If no route can give the successor the recorded workspace, stop without
  workspace mutation.

Initial creation carries continuation instructions; it does not authorize
messaging unrelated threads.

## Successor contract

Follow the [startup order](sessions.md#observe-startup): read-only checks,
then the claim, then the brief, then the acknowledgement.
Read the packet, current status, the plan sections the next step needs, and applicable instructions.
Read the role's SKILL.md at the pinned absolute path and check its plugin
version matches the pin; on a mismatch, stop and ask
([adopted skill release](shared-protocol.md#adopted-skill-release)).
Before any action beyond read-only reconciliation, verify recorded host,
repository/worktree, branch/HEAD, changed-path ownership, service/evidence
conditions, inherited human authority, your own model
([runtime check](shared-protocol.md#role-profiles)) and your own interaction
mode (not plan mode). Check that the generation and transfer
token match and the source is relinquished. Claim that generation exclusively
before other mutations with the claim file in the role's durable claims folder
([exclusive claims](sessions.md#exclusive-claims)). Bind the
claim to your own thread id (`orchestrator_capabilities` → `parentThreadId`),
not the shared transfer token alone. Reject a generation already claimed in the
status summary or claim file; a duplicate successor stops without phase
writes. Only the existing claimant may reuse its verified exclusive ownership
when resuming that same thread. If exclusivity cannot be established, stop
rather than use read/check/overwrite as a lock. Record the successful claimant in
the existing status summary. Unexpected divergence or insufficient
access/authority requires the mode's stop gate; do not rebind the plan to another
checkout.

**Own counts.** The successor starts its own compaction count at 0 and its own
CTX line; it never inherits the source's counts or usage.

**Lean startup.** Read the packet and the brief, and the references the next
step needs. Open plan sections, history, evidence and other references only when
a step needs them, and don't reread what the packet says is settled. Authority
and ownership checks are never skipped as settled. Reconcile the workspace with
short commands (`git status --short`, `git log --oneline -3`, the claim file),
not full diffs. Carry the recorded `watch:` value: `watch: off` stays off.
For the [Linear pilot](linear-watch.md#recovery-and-health) pause before
transfer, rebind after claim and verify in observation before notifying.
For other deliveries with reading on the successor chooses between `hook` (its own
thread loaded the hook) and `checkpoints`
([tracker mirror](shared-protocol.md#tracker-mirror), how reading happens).
Keep the first turn after the claim small; when a usage reading exists, record
it in the CTX line's `basis=` field so the next packet can be tuned.

Resume the recorded next step within the original envelope. Gated mode carries
pending commit/continuation approval unchanged; autopilot carries its frozen
scope, commit authority, and stop gates unchanged. Do not restart Phase 1, rerun
valid audits, waive blockers, or infer permission from a handoff summary alone.
Reconcile authorization against the original human approval at its source
([approvals](execution-modes.md#human-approvals-across-threads)); if it cannot
be established, ask for the missing decision before dependent work.
Keep the same delegated role separation and assess context at later checkpoints.

## Failure and recovery

If creation or startup fails, preserve the workspace and packet and report the
exact limitation. An unknown launch outcome must be reconciled using returned
handles, recorded ownership, or `t3_thread_list` before any retry; never
blindly create another successor (a retry reuses the same `clientRequestId`).
The source may reclaim ownership only after confirming that no successor is
active or can still start. Otherwise stop and keep ownership unresolved. Do not
automatically archive threads, tear down the worktree, or remove another
actor's claim. If all approved work is complete, update state and report
completion rather than launching an idle successor. Pending approval for
remaining approved work may transfer when rollover is authorized; the successor
retains that gate without advancing past it. If the only possible next work is
outside the approved plan, report that decision instead of launching a
successor merely because context is large.

## Continuation prompt

Fill the first line and the role line from the successor's recorded role:
`t3-implementation-orchestrator` continues the approved phase plan as its
orchestrator; `t3-delivery-owner` continues delivery ownership of the recorded
plans; `t3-roadmap-planner` continues retained planning of the recorded roadmap.

```text
You are the successor [roadmap planner | delivery owner | implementation orchestrator] for [plan or roadmap key]: continue [its approved phase plan | delivery ownership of the recorded plans | retained planning of the recorded roadmap].
Your canonical name: [name]; overseer: [name, thread id].
First read the role skill at [absolute <plugin root>/skills/<role>/SKILL.md], plugin version [version] (the adopted release pin).
Read [absolute handoff path] and [absolute current-status/canonical-plan paths].
Source thread/approval evidence: [thread ids and item ids; a grant without a verified receipt is not carried — the successor asks the human].
Host and exact workspace (the absolute worktree path for a lane): [host/path]; branch/HEAD: [recorded identity].
Transfer generation/token and exclusive-claim location: [generation/token/path].
Role and settings: [the recorded role: delivery-workflow-t3:t3-implementation-orchestrator | t3-roadmap-planner | t3-delivery-owner]; coordination/execution/handoffs/quota; Role profile: snapshot [absolute path of <planning-dir>/role-profile.json]; source: [H5 answer receipt: thread id + item id].
Architecture reference, invariant ids and last conformance check: [path, ids, its record line | none recorded]; simplicity list (open and accepted): [path | none yet]; conformance records file: [absolute path | none yet].
Preserved gate and next authorized action: [gate/action].

Follow the role skill and the successor contract in
[absolute <plugin root>/skills/t3-implementation-orchestrator/references/context-rollover.md].
First reconcile identity, ownership, evidence conditions, original authority,
your model and your interaction mode read-only; then exclusively claim the
generation using your own thread id before other mutations; then write your
brief. Stop if already claimed or exclusivity cannot be established. Start your
own compaction count and CTX line. End your first turn with the
acknowledgement as its first line (role, thread id, brief's absolute path) and
wait for `CONTINUE` from your launcher before the next action (in a manual
handoff with no launcher: until the human types `continue` in this thread).
If your acknowledgement named a pending human gate, no `CONTINUE` comes: the
human's verified answer in this thread releases you.
Use the exact workspace path above for every command; do not substitute a
default checkout or the launcher's checkout. Pass that path to every worker
and reviewer you launch; each writing worker confirms
`git rev-parse --show-toplevel` and the branch (in a non-Git lane, `pwd -P`)
match it before its first edit. Preserve pending approvals
and all exclusions, reuse still-valid evidence, and continue only authorized
work.
```
