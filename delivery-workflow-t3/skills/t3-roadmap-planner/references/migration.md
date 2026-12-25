# Migration notes

Read this when a role adopts work from another harness or edition, or from
a brief with no release pin of this edition (start with
[any adoption](#any-adoption-from-another-harness-or-edition)), or a
plugin version newer than the one its own brief records (the coordinator's
brief for a planner), at startup or from a rollout instruction. Read only the
versions you skip. Adopt at a safe checkpoint by reading the new version's SKILL.md by
absolute path and recording the new
[release pin](../../t3-implementation-orchestrator/references/shared-protocol.md#adopted-skill-release);
a running role is never restarted to adopt a release.

A new default never overrides a standing ruling or an approved route by
itself. When a note says **Re-confirm**, the coordinator asks the human once at
its next checkpoint (through the planner when one is bound), records the answer
with its source in the brief, and keeps the old route until then. One question
per release, not one per lane.

## Any adoption: from another harness or edition

Before the first new action after adopting work into this edition from
another harness or edition, or
from a brief with no release pin of this edition, whatever the notes below
cover (DESIGN.md H27, A14). An upgrade within this edition reads only the
version notes:

1. **Typed consent.** List every consent and approval the old brief or
   handover carries (provider consent, autopilot envelope, standing
   exceptions, push, deploy or pull-request approvals). Ask the human once, in
   one message, for a typed reply covering them, and verify it at its
   source. A form answer grants none of them.
2. **Role profile.** Write a full H5 role-profile snapshot for the planner's
   current provider; when that provider changed, or the old profile is not a
   complete snapshot in this edition's shape, ask the H5 questions again.
3. **Release pin.** Record it
   ([adopted skill release](../../t3-implementation-orchestrator/references/shared-protocol.md#adopted-skill-release)).

Then read the version notes below for the versions you skip. An edition's
"carried over" or "if the delivery has none" in those notes never stands in
for the typed reply of step 1.

## 1.19.2

Before the next commit or draft publication, reconcile scope changes with
the [review disposition](../../t3-implementation-orchestrator/references/execution-modes.md).
Before resuming a stopped phase, verify both verdicts and any required
[consult answer](../../t3-implementation-orchestrator/references/delegated-jobs.md).
Keep existing deferrals, counts and permission limits.

## 1.19.1

Apply the [last dependency check](../../t3-implementation-orchestrator/references/sessions.md#a-failed-child)
at the next eligible wait. Check scheduler markers on all new or reused
[approvals](../../t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads).
Keep live routes, assignments, tracker exclusions and pilot scope unchanged.

## 1.19.0

Preserve existing H5 snapshots, team overrides and in-flight assignments.
Pin Sonnet 5.6 High explicitly in new profiles to preserve effort.
For new selections resolve model IDs, efforts and adjudicator keys together.
Reassess repair complexity before reusing a worker. Escalate beyond its
capability only on an authorized route.

## 1.18.0

Adopt in place at a safe checkpoint. Seed the [register](../../t3-implementation-orchestrator/references/decisions.md)
from current decisions and earlier rulings affecting active work. Planner and
owner independently apply two cases to current work and compare with each
other against sources (standalone coordinator with planner). A lone coordinator without a planner
checks both cases directly against the original sources. Correct drift
before affected work. Record revision and receipts. No new claim or startup
exchange for existing roles. Reconstruct the conformance count from the last
checked commit. Verify coverage before follow-up landings. An already verified
1.17.1 Linear timer stays pinned separately with its existing prompt and gate.

## 1.17.1

Only the Planner of the existing approved Linear pilot should perform this step. Upgrade the existing [Linear watch](../../t3-implementation-orchestrator/references/linear-watch.md#setup)
in observation. Keep the same journal. Check saved destination, gate,
claim, independent Linear coverage and two real timer scans before notify.
Future handovers rebind with the successor claim and change the task
destination. No new task or other role migration required.

## 1.17.0

Adopt the new pin in place. Record actual parentage and the logical overseer
separately. Do not move an existing thread. Read the [transition plan](../../t3-implementation-orchestrator/references/role-transition.md)
before the next authorized start. New roles use `t3_thread_launch`. This
supersedes historical role launch and notice instructions below. Temporary
workers retain their routes. Keep all existing settings, gates and jobs.

## 1.16.0

At the next safe checkpoint preserve the chosen mode and limits. In proactive
or maximum populate [candidate decisions](../../t3-implementation-orchestrator/references/parallelism.md#candidate-decisions-from-116)
from actual jobs and upcoming work with the pin update. Run the mode check
before waiting. Exchange decisions via existing routes during mixed rollout.
Parked roles adopt before resuming. Roll back by normal update to the prior
pin and five-field summary. Leave schedules unchanged pending separate upgrade.

## 1.15.1

At a safe checkpoint reconcile [standing decisions](../../t3-implementation-orchestrator/references/working-brief.md#changed-standing-decisions)
against human receipts before forwarding. Keep proactive mode and existing
grants. Apply the [authorization block](../../t3-implementation-orchestrator/references/shared-protocol.md#bounded-authorization)
and [advisory checks](../../t3-implementation-orchestrator/references/agent-prompts.md#second-opinion)
on the next dispatch and intake, including active returns. No restart.
For the existing approved pilot task follow [watch recovery](../../t3-implementation-orchestrator/references/linear-watch.md#recovery-and-health).
No new subscription, issue, permission or timer.

## 1.15.0

At the next safe checkpoint read [parallel work](../../t3-implementation-orchestrator/references/parallelism.md).
Keep existing scheduling until the human chooses. For the two H32 trials
verify the rollout receipt for proactive mode. Reconcile parked settings,
delegated exclusions, advisory roles and live stops before new work.
Update the existing brief with the new pin and Parallelism line in one
write. Verify the previous hash, routes and mode. Never re-import. For
rollback restore the earlier skill pin and scheduling by a normal update
preserving current jobs and decisions. No restart or watcher reconfiguration.

## 1.14.0

Only the delivery explicitly approved for the pilot starts [Linear observation](../../t3-implementation-orchestrator/references/linear-watch.md).
Carry all decisions and active jobs. Keep other tracker modes unchanged.

## 1.13.1

Check current standing decisions with the coordinator. Keep the existing
managed brief and its history. Never re-import over a damaged snapshot.

## 1.13.0

At the authorized checkpoint follow [working brief migration](../../t3-implementation-orchestrator/references/working-brief.md).
The current writer imports the old file once, checks recovery and the five
live items, and publishes the new binding to its coordinator. Preserve source
hashes, effective exceptions, consumed grants, active jobs and launch settings.
Use existing verified thread ids during transition. A parked lane stays parked.
An unanswered human question stays pending. No new profile selection or restart.

## 1.12.0

- Codex role recommendations now use Astra 6.3 at high for the retained
  planner and medium for owner and orchestrator. Keep approved routes until
  a new H5 answer. Bounded planning remains a separate worker row.
- On adoption, retire the former two/three-compaction setting in briefs,
  profiles and launch prompts. Keep the observed count. Reassess any pending
  count-only handoff before relinquishment using the
  [five checks](../../t3-implementation-orchestrator/references/shared-protocol.md#orchestrator-handoff).
  Complete a transfer already relinquished. Preserve explicit human handoff
  orders, separate standing limits and automatic/manual launch permissions.

## 1.11.0

- **H20–H26 apply from the next turn**
  ([messages](../../t3-implementation-orchestrator/references/sessions.md#messages),
  [human questions out of view](../../t3-implementation-orchestrator/references/sessions.md#human-questions-out-of-view),
  [refusals](../../t3-implementation-orchestrator/references/execution-modes.md#refusals-and-failures),
  [second opinion](../../t3-implementation-orchestrator/references/agent-prompts.md#second-opinion)).
  Nothing to convert. A pull request already open stays; the next one needs
  the go-ahead (H26). The next phase commit adds `Cost:` and, when a second
  opinion ran or was skipped, `Second:` trailers (H24).

## 1.10.0

- **Conformance records and `pl-conformance` (H19 trial).** Before the next
  conformance listing or milestone gate, the commissioner creates its
  records file (`conformance-records.txt` beside its notes, path named in the
  notes) and writes every check its notes record, in their original order
  and numbered `C1`, `C2`…, as `conformance-check:` lines with each check's
  blockers still open, and every accepted milestone as a
  `milestone-accepted:` line ([records and the milestone gate](retained-planning.md#records-and-the-milestone-gate)),
  then uses `pl-conformance` from that check on. A coordinator without a
  planner keeps that file beside its brief and names it there. The role that
  accepts or merges gets the records file's path in its brief
  and runs `pl-conformance gate` over it at the next milestone. A check already in flight is recorded the same way when it
  returns; nothing is checked again for this.

## 1.9.0

- **Simplicity checks.** From the next phase review on, verifiers report
  `simplicity:` findings. The orchestrator records them in its brief's
  architecture line. Whoever commissions the conformance check (the planner,
  or the coordinator without one) starts an empty simplicity list (open and
  accepted items) in its notes and sends its path to the coordinator, which
  records it in its brief. Phases already green are not
  reviewed again for this.
- **Neon second opinion and second consultant (H18, then a trial).** Optional rows
  `verifier.second` and `consultants.second`. Re-confirm: at the next
  checkpoint the coordinator (through the planner when one is bound) asks the
  human once, as a plain question that needs a typed reply, whether to add
  them to the role-profile snapshot and, if yes, for consent to send
  repository content to Antigravity for those jobs. Record the receipt and
  pass it to every coordinator. Until then the delivery runs without them.

## 1.8.0

- **Root-cause consult by count.** On adoption, rebuild `Reds in a row: <n>`
  for each open phase from its verdict files since its last clearing `PASS`,
  and write it in the phase brief. A phase at two or more with no consult
  recorded is held at once (no repair, revision or dependent work) until its
  consult's answer is recorded. A phase whose consult already ran counts the
  reds after that answer: two or more go to the human with the answer and the
  review evidence.
- **One role per thread.** At your next handover check, look for an entry or
  start prompt that names two roles for one thread and correct it.
- **Exceptions beside restrictions.** At the same check, put each standing
  exception beside the reserved action it relaxes, with its receipt.
- `Cost:` lines drop the `review:` tally from the next phase on.
- Re-confirm: nothing.

## 1.7.0

- **The recommendation follows the planner's provider.** A planner on Codex
  now recommends `codex-planner` (Opus orchestrator, Claude workers, Codex
  reviewers, Fable consultant). Existing snapshots keep their rows; nothing
  to re-confirm.

## 1.6.0

- **New recommended setup.** `default` now runs the orchestrator on Codex
  `gpt-6.2-sol` / high with Codex implementers; the 1.5 default is kept as
  `claude-led`. A role-profile snapshot already written keeps its rows: a
  running delivery changes nothing. Only a new H5 question (a new plan) offers
  the new recommendation.
- **Workers follow the orchestrator's provider.** When a human answer moves
  the orchestrator to another provider, the planner moves the implementer
  rows with it in the same snapshot change.
- **Consultants from the other side.** New snapshots get Astra for deep
  consults and outside views when the planner and owner run on Claude (Fable
  when they run on Codex). An existing snapshot keeps its Fable rows.
- **`Confirms: sol` on Codex-written work** runs on Opus, not Sol. Nothing to
  re-confirm.

## 1.5.1

- **Send only what no notice carries.** From the next turn, send a launcher
  line with `t3_thread_send` only when a child's notice started the turn (or
  the launcher was replaced). Nothing to re-confirm.
- **Startup question** may combine the models and the agreement.

## 1.5.0

- **Failed children.** From your next turn, check for failed child threads
  before ending a turn that waits on one, and react as sessions.md "A failed
  child" says. Nothing to re-confirm: a `go on` message to your own child is
  already granted, and anything more goes to the human.
- **No `Upgrade:` line.** Stop writing it; owners stop sending phases back
  for a missing one. Nothing to re-confirm.

## 1.4.1

- **Recovery rebinding** added to re-establishment after a stop. Nothing to
  re-confirm.

## 1.4.0

- **Send launcher lines.** From the next turn, a role sends every line its
  launcher acts on with `t3_thread_send` as well as ending its turn with it.
  Nothing to re-confirm: messaging between a role and its launcher is already
  granted.
- **Commit trailers.** New commits add `Implemented-by:` and `Reviewed-by:`.

## 1.3.1

- **Worker names.** New worker and reviewer threads take job names
  (`Verifier-auth-P3-1`); threads already started keep their titles. Nothing
  to re-confirm.

## 1.3.0

- **`HUMAN NEEDED` lines (DESIGN.md H7).** From your next turn on, pass each
  question for the human up the chain as one `HUMAN NEEDED` line, and the
  planner shows it first in its reply (sessions.md, "Human questions out of
  view"). A question already pending when you adopt the release is passed up
  once at that checkpoint. Nothing to re-confirm: the human made this decision.

## 1.2.0

- **Review labels (DESIGN.md H6).** Mixed work is `cross-provider` and takes
  the row of the author with the larger share; nothing in a profile changes.
  An existing `degraded-independent-verification` result on mixed work may be
  relabelled at the next checkpoint; a high-impact gate it held back is then
  decided by the normal rules. Nothing to re-confirm: the human made this
  decision.
- **Typed approvals.** From the next question on, ask for approvals and
  grants as a plain question. Recorded approvals stay valid.
- **Stop recovery** is now documented in retained-planning.md.

## 1.1.0

- **Skill names.** The role skills are now `t3-roadmap-planner`,
  `t3-delivery-owner` and `t3-implementation-orchestrator`
  (Claude: `/delivery-workflow-t3:t3-roadmap-planner`; Codex:
  `$t3-roadmap-planner`). A running role adopts at its next checkpoint by
  reading the renamed SKILL.md by absolute path and recording the new release
  pin; a brief or launch prompt that names an old path is updated at that
  checkpoint. Nothing to re-confirm.
- **T3 only.** Each role skill first calls `orchestrator_capabilities` and
  stops outside T3, pointing to the native skill. The manual-handoff fallback
  in sessions.md now applies only to a running role that loses
  `delegate_task`.

## 1.0.0 (T3 edition)

Every role, worker
and reviewer runs as a T3 thread on whichever provider its route names.

- **How to adopt.** A delivery from another harness moves
  at a handoff, not mid-run: the outgoing role writes its packet as before,
  and its successor starts as a T3 thread whose launch prompt names this
  plugin's SKILL.md by absolute path. The planner moves first, because it
  launches the others. The workspace must be a registered T3 project.
- **T3 coordination.** Roles start with `delegate_task`,
  hear from children through completion notices, and message with
  `t3_thread_send` ([sessions](../../t3-implementation-orchestrator/references/sessions.md)).
  Cards, typed `Launch <name>`, the standing line, held notes, the send limit
  and the shared permission mode are gone: T3 lets a launch happen on any turn.
  T3 gives no context or quota reading, so a context handoff rests on
  the current context assessment, and the quota guard acts only for a
  provider that has a reading (`quota=?` otherwise). Codex reviews run as
  delegated Codex threads. A scheduled backstop
  is offered only when a role runs unattended for more than a day with no
  other thread watching.
- **Delivery practices.** Events replace heartbeats and the
  per-direction route states; a planner commits its own planning documents;
  the architecture reference, conformance checks, the chunk-review milestone
  gate, the Standing delivery practice and the tracker mirror (on by default
  when the repository names a tracker) apply. These per-release notes replace
  the legacy skill-name adoption guide.
- **Carried over.** Standing rulings stay in force: `Tracker:`, `Confirms: sol`,
  repair bounds, a `quota:` figure (now read per provider), and approved
  execution modes.
- Re-confirm, in one question:
  1. **Provider routes:** the role profile of
     [any adoption](#any-adoption-from-another-harness-or-edition), step 2.
  2. **Approvals.** A human approval now counts in whichever workflow thread
     the human gave it, once the acting role has read it at its source and
     recorded the thread id and item id
     ([approvals](../../t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads)).
     Ask whether to keep a narrower
     standing rule if the delivery has one.
  3. **Verifier selection.** The reviewer comes from a provider outside every
     material author of the candidate, at ordinary or high-impact strength
     ([choosing a reviewer](../../t3-implementation-orchestrator/references/shared-protocol.md#choosing-a-reviewer-or-consultant)).
     Code a Codex thread wrote is now reviewed by Claude, which needs
     provider consent for Claude if the delivery has none.
