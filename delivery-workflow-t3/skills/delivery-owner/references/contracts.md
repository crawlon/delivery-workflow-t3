# Managed Delivery Contracts

Ordinary Markdown fields in existing repo files, not a service, database or new
tracker hierarchy. Use stable ids and exact paths and revisions; link evidence
instead of copying logs. Model and effort follow the shared
[role profiles](../../implementation-orchestrator/references/shared-protocol.md#role-profiles).

## Owner index

The owner is its sole writer. One file (for example `delivery/<roadmap-key>-index.md`).

### Current snapshot

A replaceable brief at the top:

```text
Target and canonical plan/roadmap revision:
Accepted, open and uncertain criteria; evidence pointers:
Last meaningful capability milestone; latest assessment, learning and rationale:
Now: sessions (name + id + generation), running work, blocker:
Next observable result/actor, prerequisites, evidence that would change direction:
Pending gates; authority, exclusions and their sources; recovery route:
Context (CTX line) and next outcome review:
Planner (if bound): name + id, review checkpoint, max interval, last review, backstop task id:
```

On material change replace superseded fields and keep prior decisions in linked
append-only history. No-change observation needs no rewrite.

### Directory and plan rows

Record once and update only affected fields:

- Milestone and acceptance criteria; canonical plan paths and revisions.
- Human authorization: allowed actions, modes, message directions and purposes,
  session and worktree creation, handoffs, resource bounds, exclusions.
- Planning writers and adopted revisions; planner binding.
- For progressive roadmaps: the launch policy (human approval per new plan, or
  bounded delegated continuation) and each plan's authorization basis.
- Maximum active plans (default two), shared-resource owners, the designated
  integration orchestrator and target.
- A role directory: role, plan key, canonical name, session id, generation,
  active/retired, predecessor/successor, claim evidence, launcher.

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

Owner writes, orchestrator acknowledges. Assign outcomes and invariants; delegate
technical choices and repairs inside them. Mark mandatory mechanisms as
restrictions with their reason and source.

```text
Assignment ID and revision:
Owner and orchestrator: name + session id + generation:
Human authorization references and exact boundaries:
Milestone criterion served; next observable result and required evidence:
Canonical plan path/revision and assigned phase range:
Skill: delivery-workflow:implementation-orchestrator; coordination: owner-managed;
execution: gated | autopilot (original mode authority); handoffs: automatic | manual; compactions: 2 | 3; quota: <pct> | off:
Repository, exact worktree, branch and baseline HEAD:
Allowed areas/resources, shared interfaces, exclusions:
Security/privacy/compatibility invariants; mandatory restrictions and sources:
Architecture reference, numbered invariant ids the slices touch, accepted exceptions:
Delegated technical choices; reserved owner/human decisions; design pointer:
Planner binding and rationale pointers (if any):
Dependencies and required revisions/commits/evidence:
Acceptance checks and integration deliverable:
Execution profile and capability assessment (or preflight to resolve):
Role rows: model/effort, fallback, selection source, successor coverage; provider consent:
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
implementation; the owner records the acknowledgement.

An integration assignment additionally names the incoming verified commits, the
target worktree/branch and baseline HEAD, the exclusive target writer, explicit
merge and commit authority, combined acceptance checks, and that conflict repairs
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

Ordinary GREEN checkpoints stay in the state file; the turn-end note carries a
one-line status. The orchestrator signals the owner (first line of its turn-end
note, or `SendMessage`) only for an agreed outcome checkpoint, an owner decision,
awareness of a pending human approval, a dependency delivery, a stop, a material
human intervention, a handoff or completion.

## Pauses and continuation

| State | Who acts next and what resumes work |
| --- | --- |
| RUNNING | Orchestrator executes the next authorized action; no reply needed. |
| WAITING_OWNER | Owner resolves the named question or performs a due outcome inspection, then sends a concrete continuation. |
| WAITING_HUMAN | The executing session asks the human directly; the human's answer within scope releases it, with no owner receipt gate. |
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
| Reserved product choice, changed outcome/acceptance/compatibility obligation, crossed hard limit, new action authority | The executing session asks the human with the exact boundary and source. |

For example, repairing a type lookup to preserve the agreed access model stays
with execution; changing who can access protected data goes to the owner or human.
Existing explicit restrictions and exact-file caps stay hard until the human
changes them. Before WAITING_HUMAN, name the reserved choice or unmet permission
and its source; if it is only an owner working boundary, use WAITING_OWNER.

## Route by who decides and who executes

- Planning, sequencing, dependencies and drift go to the owner; owner
  coordination is not human approval.
- Missing human approval is asked in the session that will execute the action:
  orchestrators ask for their own commits, scope expansions and external
  transmissions; the owner asks for actions it owns (product decisions, roadmap
  scope, session creation). Workers never solicit approval.
- Save each human request under one decision ID with the exact action,
  assignment revision, evidence and risks. Notify the owner for awareness when
  messaging works, then ask the human; a failed notification never delays the
  question. Reuse applicable human authority wherever it was given.
- Bind every request and response to a decision ID, assignment revision, phase
  and action. Late messages for an old revision or generation never authorize
  current work. If messages contradict, pause the affected action and reconcile.

## Bounded consultation

For a hard technical or cross-plan question the owner (for delivery decisions) or
an orchestrator (within its assignment) commissions a bounded read-only
consultation (one consultant per question, at most one escalation): a `pl-planner` subagent on `opus`/high, the same on `fable`/high
for deep or long-lived questions, or `pl-codex plan --model gpt-6.2-astra --effort
high` for an outside view when the profile allows Codex for planning. The
implementation orchestrator's `shared-protocol.md` → Choosing a reviewer or
consultant says which. Use it for
consequential architecture or shared contracts, competing approaches at a new
planning frontier, an assumption exposed by repeated repairs (always after
two blocked full reviews in a row with new kinds of blocker: the orchestrator's
root-cause consult in `delegated-jobs.md`), or conflicting
cross-plan evidence. Do not ask both the planner and a consultant the same
question; reuse recorded answers. Consultants advise; they never dispatch, write
or grant permissions.
