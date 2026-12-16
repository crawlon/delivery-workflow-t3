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

## Wait check

Use one line in the current brief. Keep the decision source in Authority.
The five pipe-separated values are mode, active work, available capacity,
reason for any idle capacity and the next observable reassessment event.

```text
Parallelism: proactive | OPS timing, UI design | COORD | blocked: waiting for verified API revision | API revision accepted
Parallelism: maximum | CT310 coding, CT311 review | none | full | first completion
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
