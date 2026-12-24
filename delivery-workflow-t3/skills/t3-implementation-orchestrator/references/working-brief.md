# Compact working briefs and routing · 1.13 trial

Use the [wait check](parallelism.md#wait-check) on 1.15+ briefs.
Before a parked role resumes, the coordinator and role compare its recorded
profile hash, mode and decisions with the current authoritative snapshot
and human changes. Resolve stale or withdrawn routes against receipts,
update and read back the pin before dispatch. If unresolved hold the
affected work. Never wake a parked role just to synchronize it.

## Changed standing decisions

The role receiving a verified change first replaces superseded settings
in its own active brief, including Model, Now, expiry, counts, exceptions
and Next where affected. Record the source, effective scope and replacement
in standing practice under its writer. Read back the live fields before
forwarding the change once. Retain the old ruling only as history. An
urgent stop is immediate even if a write fails. Hold conflicting work until
the correction is verified. Active recipients update their own snapshots
before acting. Parked roles reconcile on resume without a sync wake.

## One writer and one active snapshot

Use the installed plugin's `bin/pl-brief` (below, `B`) from the verified release
root. Each retained role alone updates its own current file `P`. Keep the old
path where permitted. If pinned by other records, shared with plan text,
or subject to byte-preservation rules, freeze it and use an adjacent
`CURRENT.md` (role-qualified if necessary). Name the new absolute path in the
existing coordinator directory, launch and handoff pointers. Confirm the
overseer can read it before depending on it. Historical files and their
links stay evidence. A caller holding an old hash reads that exact version.
Keep the same checkout, publication and file access rules. In a mixed rollout
use verified existing bindings for peers still on the previous release.

## Write and verify

Include Search and repeated Ready rows only for proactive or maximum on
1.16+ per [candidate decisions](parallelism.md#candidate-decisions-from-116).

Before migration the coordinator sends the current standing decisions,
limits, exceptions and source references with the request. The writer
checks those sources and reconciles stale local limits. The coordinator
reads back the new brief against the current decisions before accepting
it. Resolve differences with the writer. A structural pass cannot
establish that a decision is still current.

Start with `"$B" health "$P"` to get its SHA-256. For first adjacent import,
use the **source** hash. Reconcile from the actual current receipts, jobs,
source and gates, including earlier standing exceptions. A previous brief may
contain many snapshots. Only its owning role decides what remains live.
Draft the following UTF-8 body off to the side. One exact heading, one
nonempty line per field. Add concise details on following lines as needed.
Use explicit "none" for an empty set and "unknown" for missing observations.

```text
# Current brief
Delivery: <stable delivery key without spaces>
Role: @orchestrator/sample | g7 | <actual T3 thread id> | active
Route: @owner | g2 | <owner thread id> | active
Release: <absolute SKILL.md> @1.19.1 <hash and adoption receipt>
Model: <approved route / configured route / observed execution, effort and tier>
Workspace: <project, checkout, branch, HEAD, dirty ownership>
Now: <goal, revision, phase, blocker and responsible actor>
Authority: <modes, approval scope and exceptions, receipts, exclusions, profile and consent>
Decisions: <absolute register path, revision, relevant IDs and successor receipt if any>
Gates: <pending, consumed and refused actions, decision sources and repair counts>
Parallelism: <mode> | <active work> | <available capacity> | <reason> | <next event>
Search: <scope> | <independent alternatives checked>
Ready: <candidate> | <resource> | <outcome> | <evidence> | <next event>
Jobs: <active task and thread handles, live operations and ownership>
Evidence: <accepted results, open findings, validity, conformance and evidence pointers>
Next: <next authorized action, actor and checkpoint>
CTX: <existing CTX assessment including compactions and handover readiness>
Progress: <last meaningful change, time and evidence>
```

Include the role-specific [standing fields](shared-protocol.md#current-brief),
including the owner's directory and plan rows where applicable. Keep
effective limits, decisions and their sources visible. Link detailed records.
Use separate `Route:` lines for direct peers, and a `Binding:` line per peer
with brief path and claim evidence. Use `Event: <key>` for last handled
events by active subject. Optional `Metrics:` for already known counts.
Replace fields on material change. Never stack snapshots or rewrite for a no-op.

- First import in place or later update: `"$B" update "$P" --expect "$sha" < "$draft"`.
  For a new role use `--expect new`. For first import beside a frozen file
  add `--source "$old"`. Use the exact pre-edit digest. The helper adds
  `History:` itself. Exclude that footer from drafts. On stale state reconcile
  the new facts before retrying. Never overwrite another writer.
- After writing, before a new substantial phase and before transfer run
  `"$B" check "$P"`. On startup or recovery use `"$B" read "$P"` (includes
  validation), then check [the five items](shared-protocol.md#orchestrator-handoff).
  Reuse one successful check at coincident boundaries. Keep H8 failure
  handling, urgent stops, settlement and the one-line no-action path first.
- Aim for 100 lines and 12,000 bytes including both footer lines. Above either 150 lines or 20,000
  bytes, condense before new substantial work. If live facts cannot safely
  fit, add `Exception: <specific reason and next consolidation checkpoint>`
  and recheck there. Keep supervising jobs and recording gates. Never
  truncate, drop a receipt, invent approval or roll over for size alone.
  On validation failure preserve the draft and authoritative state, reconcile
  at the next safe point and surface any unresolved gap.
- The hashed objects in adjacent `P.history/` are append-only. Every
  validation walks the chain locally. Recovery needs an intact current file.
  Never re-import a damaged or missing P over history.
  Retry an interrupted first import only with its identical source.
  New imports keep a `previous` copy of the initial snapshot. After
  updates this holds the preceding snapshot and can lack the latest
  changes. Earlier 1.13.0 imports may have no backup until updated.
  If absent, find a verified copy or escalate the gap. Copy it beside its history under a separate
  recovery path with matching history directory, verify and reconcile later
  changes from receipts. Only cooperating writers share the lock. Preserve it together with P
  under the same evidence and publication policy. The first legacy object
  is byte-exact. Later immutable reverse edits retain changed lines and
  parent hashes. Read `"$B" recover "$P" original` or substitute an earlier
  file SHA-256, redirect to a **different** file and inspect only relevant
  sections. Resolve old relative links from the original directory. At migration
  compare the recovered original to the source hash. History grants no authority.

## Addresses and events

Scope addresses to Delivery. Use `@planner`, `@owner` and
`@orchestrator/<plan-key>` (one key per lane). The verified directory belongs
to the owner, or the planner for standalone work. Each coordinator maintains
its immediate bindings in its existing snapshot. A directly human-led lane
needs no synthetic parent. At succession keep the old address unavailable
after relinquishment until the exclusive claim, acknowledgement and binding
are verified. Mark the outgoing Role retired. Replace the Route, preserve the
previous generation in history and rebind children through the existing
[transfer procedure](context-rollover.md). Use the exact launch handle for
startup and rebind messages until both endpoints are registered.

For the startup ACK and CONTINUE exchange only, verify the launch packet,
pending launch key, verifier ID and returned successor ID directly against
T3 launch evidence. A relinquished self-launcher can verify this startup
only. Never route delivery decisions to it. When a continuing role still
points to a retired overseer, verify the new claim and transfer directly
before recording the new route. Do not rely on a stale reverse pointer.

Before an actionable role send use
`"$B" resolve "$P" "$delivery" @owner "$target_brief"` with the intended
address. Check the returned id and generation against the current claim and
authorized recipient. Reuse an unchanged verified binding within a turn.
On stale, absent, ambiguous or retired bindings reconcile with the coordinator.
Never guess from titles. Send via T3 using the resolved id. The recipient
checks its active claim and intended generation before acting. Routing adds
no permission. Only delegated threads retain native parent notices. Record top-level or legacy lineage and the current overseer alongside the binding.

Use a stable event key in the existing actionable line, after its required
prefix. Combine delivery, sending role and generation, kind, subject (job,
request or decision id), and revision or outcome. Reuse it for the same
notice and send. A changed scope, failure, new attempt or withdrawal gets a
new key. Compare each item with the recorded result before acting. Only mark
handled after the effect is verified. For uncertain writes reconcile the
effect before any retry. Process new items in mixed notices. Preserve H8,
unanswered questions with their original asker, and explicit human steering.
For a mixed or ambiguous batch use `"$B" event "$P" action "$key"`
per actionable item. An unseen key means process, including checking
older receipts if needed. Use `urgent` for failures, stops or steering
(always inspect), `uncertain` for unverified effects (reconcile), and
`routine` for progress or unchanged questions (quiet). A pure repeat ends `NO ACTION: repeat <key>` with no forwarding or rewrite.
An explicit NO ACTION notice follows [sessions](sessions.md#events-instead-of-polling)
without even a brief read. Workers still return requested results.

## Team health and rollback

Include [Linear gate health](linear-watch.md#recovery-and-health) when registered.
On request, scheduled review or a material handover risk, run
`"$B" health "$P" ...` on current paths. Read locally, report exceptions
and deltas only. Match directory to claims and T3 thread status. Use
`t3_thread_configure` for selections and recent `t3_thread_read` for executed
models when available. Report missing observations as unknown. Add outstanding
questions, duplicate events, handoff reasons, last progress, and per-phase
role and worker usage from the review's dw3-metrics output and actual landings.
Do not start a polling loop or another agent.

If a mechanism loses state or misroutes work, suspend it immediately. Retain
current work, claims, jobs and gates. Use last verified explicit thread
bindings, normal actionable delivery, or the latest reconciled plain brief
for the affected component. Preserve the archive. For a human-approved
rollback, export the latest verified state, reconcile all intervening changes,
update entry pointers and release pins at a safe checkpoint, and resume under
the selected rules. Never restore an old snapshot over later work.
