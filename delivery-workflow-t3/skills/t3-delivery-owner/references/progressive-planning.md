# Progressive Roadmap Planning

Use when later implementation plans depend on learning from earlier steps. Keep
milestone outcomes, acceptance criteria, compatibility obligations and
constraints fixed; leave unresolved implementation detail visibly unresolved.
A bound planner writes the plans; without one, the owner does (through a worker
for the canonical file). Orchestrators always receive concrete phase plans.

## Select, investigate, plan, execute, learn

1. Select the earliest actionable roadmap step from the dependency graph and
   record its criterion, unknowns and planning state in the index. Keep distant
   steps OUTLINED. If evidence already on record meets a step's outcome (for
   example an integration result from an earlier plan), record that coverage
   against its criterion instead of planning work to produce it again.
2. If a consequential question lacks evidence, mark NEEDS_INVESTIGATION with the
   specific question, necessary evidence and stopping condition. The role owning
   the question commissions bounded research. Prototype edits and live calls need
   their own scope; discovery is not implementation authority.
3. Mark READY_TO_PLAN when evidence suffices. The planning actor writes one
   executable plan: ordered phases, acceptance checks, settled interfaces,
   dependencies, likely verification, capability assessment, design and
   integration checks, exclusions. Surface unresolved product decisions instead of
   guessing.
4. Establish launch authority (below), bind the plan revision to it, and resolve
   dependencies, profile, resource ownership and tracker reconciliation. Only then
   mark READY_TO_EXECUTE.
5. Launch an owner-managed orchestrator through the assignment contract. Keep its
   phase plan frozen except for acknowledged revisions and required human
   decisions. Never delegate "figure out the next step and implement whatever is
   necessary."
6. At delivery, assess evidence at its real scope (including integration), record
   what was learned, criteria closed and dependencies satisfied, and select the
   next step. If execution needs approval, present the concrete plan rather than
   asking generically whether to continue.

Planning an independent upcoming step may overlap current execution when capacity
permits, but do not finalize decisions that depend on unfinished results.

## Authority for newly prepared plans

Record one policy:

- **Human approval per new plan** (default): the owner prepares the plan, then
  presents the exact revision, mode, profile, actions, evidence, risks and open
  decisions for approval before implementation.
- **Bounded delegated continuation:** requires original human authorization for
  plans created later, naming the covered roadmap steps, allowed implementation
  decisions, repositories, actions and modes, risk exclusions, resource and repair
  limits, stopping conditions, and thread/worktree creation for the evolving
  cohort. Before each dispatch record a short eligibility decision binding the
  new plan to that authority. Missing or ambiguous bounds need the human.

T3 accepts a launch on any turn, including one a completion notice began; the
recorded authority, not the turn that prompted the launch, decides whether a
new orchestrator may start.

## Completion

All dispatched plans being green does not complete a roadmap. Map evidence to
every milestone criterion and account for outlined steps; an unmet criterion keeps
the roadmap incomplete, and removing it needs human scope approval. Preserve the
integration and human acceptance gates.
