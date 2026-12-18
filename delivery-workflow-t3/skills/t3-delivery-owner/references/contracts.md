# Managed Delivery Contracts

Ordinary Markdown fields in existing repo files, not a service, database or new
tracker hierarchy. Use stable ids and exact paths and revisions; link evidence
instead of copying logs. Model and effort follow the shared
[role profiles](../../t3-implementation-orchestrator/references/shared-protocol.md#role-profiles).

## Owner index

Keep the [current snapshot and active routes](../../t3-implementation-orchestrator/references/working-brief.md)
in the index or its explicitly bound adjacent brief. Put long standing detail
and completed events behind verified references.

The owner is its sole writer. One file (for example `delivery/<roadmap-key>-index.md`).

### Current snapshot

A replaceable brief at the top:

```text
Target and canonical plan/roadmap revision:
Accepted, open and uncertain criteria; evidence pointers:
Last meaningful capability milestone; latest assessment, learning and rationale:
Now: threads (name + thread id + generation), running work, blocker:
Next observable result/actor, prerequisites, evidence that would change direction:
Pending gates; authority, exclusions and their sources; recovery route:
Context (CTX line) and next outcome review:
Role profile: snapshot path and revision; source (H5 answer thread id + item id, date):
Planner (if bound): name + id, review checkpoint, max interval, last review, backstop task id:
Architecture reference; last conformance check (its record line); simplicity list (open and accepted): path in the commissioner's notes; conformance records file: absolute path:
```

On material change replace superseded fields and keep prior decisions in linked
append-only history. No-change observation needs no rewrite.

### Directory and plan rows

Record once and update only affected fields:

- Milestone and acceptance criteria; canonical plan paths and revisions.
- Human authorization, each with its source thread id and item id: allowed
  actions, modes, message directions and purposes, thread and worktree
  creation, handoffs, resource bounds, exclusions.
- Planning writers and adopted revisions; planner binding.
- For progressive roadmaps: the launch policy (human approval per new plan, or
  bounded delegated continuation) and each plan's authorization basis.
- Maximum active plans (default two), shared-resource owners, the designated
  integration orchestrator and target.
- A role directory: role, plan key, canonical name, thread id, launch
  `clientRequestId` and `taskId`, generation, active/retired,
  predecessor/successor, claim evidence, launcher, release pin.

One row per plan:

```text
plan ID | revision | execution | orchestrator name + id + generation | worktree/branch |
dependencies + required commit/evidence | owned paths/resources | state path |
status/phase | last checkpoint | accepted commit/evidence | blocker/decision ID | next action + actor
```

Statuses: READY, RUNNING, WAITING_OWNER, WAITING_DEPENDENCY, WAITING_HUMAN,
BLOCKED, LOCALLY_VERIFIED, INTEGRATED, ACCEPTED. Phase GREEN alone is not plan
acceptance. For not-yet-planned steps keep a row with step id, criterion,
planning state (OUTLINED, NEEDS_INVESTIGATION, READY_TO_PLAN, READY_TO_EXECUTE),
unknowns and next planning action — see [progressive planning](progressive-planning.md).

## Assignment

Use [bounded authorization](../../t3-implementation-orchestrator/references/shared-protocol.md#bounded-authorization)
for each assignment and revision.

Owner writes, orchestrator acknowledges. Assign outcomes and invariants; delegate
technical choices and repairs inside them. Mark mandatory mechanisms as
restrictions with their reason and source.

```text
Assignment ID and revision:
Owner and orchestrator: name + thread id + generation:
Human authorization references (source thread id + item id) and exact boundaries:
Milestone criterion served; next observable result and required evidence:
Canonical plan path/revision and assigned phase range:
Skill: <plugin root>/skills/t3-implementation-orchestrator/SKILL.md at the release pin; coordination: owner-managed;
execution: gated | autopilot (original mode authority); handoffs: automatic | manual; quota: <pct> | off | ?:
T3 project, isolation (shared | worktree), exact worktree, branch and baseline HEAD:
Allowed areas/resources and shared interfaces:
Grant / Allow / Exclude / Check / Stop (expand the five lines from Bounded authorization):
Security/privacy/compatibility invariants; mandatory restrictions and sources:
Architecture reference, numbered invariant ids the slices touch, accepted exceptions:
Delegated technical choices; reserved owner/human decisions; design pointer:
Planner binding and rationale pointers (if any):
Dependencies and required revisions/commits/evidence:
Acceptance checks and integration deliverable:
Execution profile and capability assessment (or preflight to resolve):
Role profile (the same snapshot path and H5 receipt as the owner's startup prompt `Role profile:` line); provider consent per provider, with receipts:
Commit/continuation, tracker (and which role writes it), messaging and handoff authority:
Repair/resource bounds and mandatory stops:
Review policy: design review applicability, early integration check, owner outcome boundary:
Planner review checkpoint and max interval (if a planner is bound):
Phase state path; next authorized action:
```

An unresolved preflight permits inspection and recommendations only. Repository
identity and a plan path alone grant no write permission. The orchestrator
acknowledges the revision, actual workspace/branch/HEAD, exclusive claim, its
settings, verified model/effort, dependencies, state path and next action before
implementation; the owner records the acknowledgement. The orchestrator restates
the snapshot's rows for visibility and asks only for a missing row or a proposed
change, never re-approval of the whole mapping.

An integration assignment additionally names the incoming verified commits, the
target worktree/branch and baseline HEAD, the exclusive target writer, explicit
merge and commit authority, combined acceptance checks, the absolute path of the
conformance records file (for the milestone
gate), and that conflict repairs
go back through a worker, affected checks and independent verification.

## Checkpoint

The orchestrator writes its own phase state; a delta needs at most about 150
words plus pointers:

```text
Assignment/revision, orchestrator name/generation, checkpoint sequence:
Phase and status; criterion advanced:
Branch/HEAD; diff or commit identity:
Tests, UI review or N/A, verifier outcome, evidence pointers:
Blocker, dependency change or decision ID:
Next result/criterion, action and actor:
Preparation/repair: evidenced blocker, new learning, observable exit:
CTX line:
Pause: required event/decision, next actor, notification result, resume trigger:
```

Ordinary GREEN checkpoints stay in the state file; the turn's final message
(the owner's completion notice) carries a one-line status. The orchestrator
signals the owner (first line of that message, or `t3_thread_send`) only for an agreed outcome checkpoint, an owner decision,
awareness of a pending human approval, a dependency delivery, a stop, a material
human intervention, a handoff or completion.

## Pauses and continuation

| State | Who acts next and what resumes work |
| --- | --- |
| RUNNING | Orchestrator executes the next authorized action; no reply needed. |
| WAITING_OWNER | Owner resolves the named question or performs a due outcome inspection, then sends a concrete continuation. |
| WAITING_HUMAN | The executing thread asks the human directly; the human's answer within scope releases it, with no owner receipt gate. The owner never answers it for the human; it passes the `HUMAN NEEDED` line up once. |
| WAITING_DEPENDENCY | The named producer delivers the revision/evidence to the recipient, which validates it and resumes. |
| BLOCKED | The named recovery actor resolves a tool, ownership, authority or evidence failure. |

Only affected actions pause. Ending a turn requires a truthful pause, a completed
assignment, or the owner returning to its event route. Process available decisions
first and name the next actor. If a message fails, record the route failure and
use the recovery route; never leave both sides waiting silently.

## Classify before escalating

Ask only the actor whose decision or authority is actually missing.

| Decision | Responsible actor |
| --- | --- |
| Technical choice, caller/test coverage or repair within delegated areas and agreed invariants, with unchanged interfaces, dependencies, order and risk bounds | Orchestrator, with applicable independent review; no owner round trip. |
| Substantive plan or interface change, changed assignment boundaries, cross-plan dependencies or sequencing inside delegated bounds | Owner adopts; a bound planner writes the planning revision. No human approval merely for a plan revision. |
| Reserved product choice, changed outcome/acceptance/compatibility obligation, crossed hard limit, new action authority | The executing thread asks the human with the exact boundary and source. |

For example, repairing a type lookup to preserve the agreed access model stays
with execution; changing who can access protected data goes to the owner or human.

Keep **hard limits** apart from **working boundaries**. A hard limit is one the
human set (an explicit restriction, an exact file or path cap, an approved
count): record its source, and treat it as fixed until the human changes it —
never read a cap as an estimate, and never take the lack of a word like
"exclusive" as permission to go past it. A working boundary is one the owner set
to organise work (a sequencing choice, a suggested phase size, a default
capacity); the owner may move it within its delegated bounds. When the same hard
limit stops work more than once, propose to the human one concrete, bounded
widening rather than asking case by case. Before WAITING_HUMAN, name the
reserved choice or unmet permission and its source; if it is only an owner
working boundary, use WAITING_OWNER.

## Route by who decides and who executes

- Planning, sequencing, dependencies and drift go to the owner; owner
  coordination is not human approval.
- Missing human approval is asked in the thread that will execute the action:
  orchestrators ask for their own commits, scope expansions and external
  transmissions; the owner asks for actions it owns (product decisions, roadmap
  scope, thread creation). Workers never solicit approval.
- Save each human request under one decision ID with the exact action,
  assignment revision, evidence and risks. Notify the owner for awareness when
  messaging works, then ask the human; a failed notification never delays the
  question. Reuse applicable human authority wherever the human gave it, once the
  acting role has verified it at its source under
  [approvals](../../t3-implementation-orchestrator/references/execution-modes.md#human-approvals-across-threads),
  which owns the provenance, binding and withdrawal rules, and recorded its
  receipt beside it. A relay or quotation from another role is a pointer,
  never the approval; when the source cannot be verified or does not cover
  its object, ask again in the acting thread.
- Bind every request and response to a decision ID, assignment revision, phase
  and action. Late messages for an old revision or generation never authorize
  current work. If messages contradict, pause the affected action and reconcile.

## Bounded consultation

For a hard technical or cross-plan question the owner (for delivery decisions) or
an orchestrator (within its assignment) commissions a bounded read-only
consultation (one consultant per question, at most one escalation; with `consultants.second` in the profile, deep and outside-view questions also go to it in parallel, [second consultant](../../t3-implementation-orchestrator/references/agent-prompts.md#consultation)): a `pl-planner` worker on the profile's `planning_worker` route (Claude Opus 5.5 / high by default), or, for
deep or long-lived questions and outside views, the profile's
`consultants.deep` or `consultants.outside_view` route, which sits on the
provider other than the planner and owner's (DESIGN.md H11: Codex
`gpt-6.2-astra` / high when they run on Claude, Claude Fable 5.2 / high when
they run on Codex), delegated with `delegate_task` when provider consent
covers planning. Every role, the orchestrator included, uses these rows; none
picks a consultant relative to its own provider. The
implementation orchestrator's `shared-protocol.md` → Choosing a reviewer or
consultant says which. Use it for
consequential architecture or shared contracts, competing approaches at a new
planning frontier, an assumption exposed by repeated repairs (always at a
phase's second red review in a row: the orchestrator's root-cause consult in
`delegated-jobs.md`), or conflicting
cross-plan evidence. Do not ask both the planner and a consultant the same
question; reuse recorded answers. Consultants advise; they never dispatch, write
or grant permissions.
