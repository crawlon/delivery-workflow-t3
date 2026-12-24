# Parallel work

At startup the Planner (or standalone lead) offers one choice with the
existing setup questions. Record the human choice, source, capacity limits,
priority and exclusive resources in Standing delivery practice and carry
them through assignments, briefs, compactions, handoffs and model changes.
Use the same decision across roles. A mode grants no new scope, budget,
thread, worktree, provider, ordering change or execution permission.

- **Sequential** (`sequential`): follow the approved sequence without seeking
  additional overlap. Preserve required concurrent reviews and existing jobs.
- **Proactive** (`proactive`, recommended): actively find and start eligible
  independent work when capacity permits.
- **Maximum throughput** (`maximum`): also split upcoming approved work into
  independent, useful deliverables where expected time saved exceeds extra
  review, merge and token costs. Keep all existing caps.
- `pending` records an unanswered choice only. Continue existing authorized
  scheduling, ask once at the normal decision point and preserve the asker.

## On change and before waiting

In proactive and maximum modes assess at startup, resumption, compaction,
handover, worker or lane completion, dependency clearance, a new block,
long build or test, review start, human gate or resource release. Before
waiting or ending an actionable turn check that the assessment still holds.
Use existing events and current briefs. Reuse an unchanged assessment, skip
duplicate or informational notices per H20 and never poll or wake parked
roles to fill a slot. Urgent stops and human questions take precedence.

1. Planner looks across the roadmap for newly independent deliverables,
   verified dependencies and narrower alternatives to broad holds. Send a
   missed opportunity once to the coordinator with evidence. Check adoption
   or the reason for deferral at the next relevant event. Never dispatch
   execution from planning.
2. Owner checks all lanes. Each orchestrator checks within its assignment
   and reports newly usable capacity or cross-lane opportunities to the Owner.
   For a newly actionable opening use `DECISION NEEDED: capacity — <lane,
   resource freed, eligible work, decision required>` through the existing
   [event rules](sessions.md#events-instead-of-polling). The Owner reassesses
   once per change. No extra message for capacity the Owner already knows
   about, routine status, or a decision the lane can make itself.
   With no Owner the standalone orchestrator coordinates its approved stream.
   Respect the [Owner capacity rules](../../t3-delivery-owner/references/coordination.md#readiness-and-parallel-work)
   for managed plans (default at most two active plans). Preserve review
   capacity, authorized exceptions and existing concurrency limits.
3. Separate dependencies from resource contention. A single test worker can
   serialize tests while an independent review runs. A reserved Mac may allow
   lightweight design when explicitly within the grant. A global STOP,
   quota stop or exclusive hold still binds its entire scope. Never infer
   permission from idle capacity. Check the actual grant, verified producer
   revision, disjoint ownership, isolation, integration order, load and yield
   conditions. If authority is missing, route the decision once.
4. The dispatcher starts eligible work now in priority order until capacity
   is committed or no useful authorized candidate remains. Reuse existing
   lanes, check pending launches and confirm startup under the normal contract.
   Link the assignment or receipt in Jobs or Evidence. A proposal or pending
   send is not a running job. Protect the critical path and yield on contention.

## Ready queue

In proactive and maximum modes refresh the queue on the events above.
Planner examines upcoming approved milestones in priority order. Challenge
each assumed sequence against the actual dependency. Identify the next useful
independent deliverables and their required resources. When tests, builds or
another shared slot are busy, explicitly consider work outside that slot
(implementation, review, investigation and design). Skip busywork and
duplicate effort. Never split around a hold or reorder mandated steps.

Send new opportunities together through the existing route. Owner or standalone
orchestrator reconciles them with local opportunities and pending starts in
the same decision, dispatches all eligible work within caps and returns
receipt references or specific blockers through normal events. Planner
checks for actual startup or justified deferral at the next relevant event.
If missing, route the unresolved decision once, retaining the original key.
Reconsider blocked work when its blocker changes. No polling or extra timers.

## Wait check

Use one line in the current brief. Keep the decision source in Authority.
The five pipe-separated values are mode, active work, available capacity,
reason for any idle capacity and the next observable reassessment event.

```text
Parallelism: proactive | timing tests, UI design | integration | blocked: waiting for verified API revision | API revision accepted
Parallelism: maximum | parser coding, renderer review | none | full | first completion
Parallelism: sequential | phase A | reviewer | sequence | phase A ends
Parallelism: pending | none | UI | pending | startup answer
```

Use `none` for empty active work or capacity. For active search use `full`
only with committed capacity, `blocked: <specific reason>` for dependency,
permission or resource limits, or `clear: <scope checked>` if no independent
work remains. Account for each idle lane. Name the releasing event or final
closure. Check with `pl-brief check CURRENT.md --parallelism MODE` using the
approved mode from the decision record. Resolve discrepancies before a
voluntary wait. Never delay a mandatory stop or bypass a gate to pass.
The checker validates structure and mode. Scheduled reviews compare claims
to real dispatches, waits and missed opportunities.

### Candidate decisions from 1.16

In proactive and maximum modes add these lines in the same update. Use short
comma-separated resource IDs for available capacity, or `none`. For example,
the Owner has a test running, a review started and an idle UI lane.

```text
Parallelism: proactive | tests, review R7 | UI | blocked: missing API | API published
Search: milestone M2 | reviewed schema without test slot
Ready: schema review | reviewer | started | R7 | review return
Ready: reconnect | UI | blocked | needs API v2 | API published
```

Search names the scope examined and what was checked independently of
occupied resources, even when full. Keep one Ready line per distinct
candidate (unique key, resource, outcome, evidence, next event). Cover every
available ID exactly by name. Drop completed rows and archive detail in
existing evidence. Use these outcomes:

- `started` requires a confirmed job receipt and committed capacity.
- `blocked` gives the specific constraint including any occupied slot or cap.
- `sent` gives a routing receipt for Planner referrals, required decisions
  or pending launches. Follow up on the named event. Never count as started.
- `clear` names a searched scope and explains why no useful work remains
  there. Include at least one row even if there are no candidates.
- `ready` is temporary while deciding. Resolve before a voluntary wait.

Run the mode check above before each voluntary wait or actionable turn end.
A plain check, update or health read permits intermediate state. A failed
wait check requires action or correction within authority. Preserve mandatory
stops, questions and platform wait instructions even if interrupted mid-check.
The tool checks recorded fields. Verify receipts and actual eligibility separately.
