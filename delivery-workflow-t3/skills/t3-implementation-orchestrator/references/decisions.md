# Decisions across generations

## Register

Use one compact index per delivery in the planning directory. Reuse an existing
decision table if it has these fields, otherwise use `DECISIONS.md`. The standing
practice writer maintains it (planner when bound, otherwise the responsible
coordinator). Other roles send verified changes to that writer. Respect existing
write boundaries. If necessary use an allowed private planning record and
share its absolute path. Never grant repository access to maintain the index.

One row per effective decision or open conflict:

```text
ID | kind | scope and expiry | rule and reason | source | replaces or conflicts with
```

Distinguish human decisions, binding project requirements, temporary restrictions
and agent recommendations. Record who imposed a temporary limit and its release
condition. Cite the original human thread and item or versioned requirement and
section. Mark unknown reasons unknown. Keep superseded detail in history with
a pointer to its replacement. Group by topic and link supporting records.
The index locates authority. It cannot grant permissions or revive spent approvals.

At startup seed from standing practice, plan rulings and current exceptions.
On a verified change update the affected rows and revision, then follow
[change propagation](working-brief.md#changed-standing-decisions). Apply STOP
immediately. Each role records the absolute path, verified revision (content
hash) and relevant IDs in its compact brief. Keep live gates visible.
After compaction compare revisions and reread changes and relevant entries.
If the revision changed without a usable diff, check the current index.
Parked roles reconcile on resume.

## Before deciding or asking

Search by topic and aliases before interpreting a rule, changing a plan,
granting clearance or reopening a question. Check scope, expiry, replacements
and the cited source. On a miss search standing practice and prior rulings.
Use verified decisions directly and repair omissions through the writer.
A first-install limit need not govern later phases. A recommendation alone
cannot restrict the human. Hold affected work on inaccessible or conflicting
authority. Ask only for the unresolved difference or a required fresh approval.
Preserve existing provenance checks and all human gates.

## Successor check

1. Before relinquishment reconcile the index against current rulings and
   recent corrections. Put its path, revision, relevant IDs and short real
   cases in the handoff packet. For planner and owner include at least two,
   one about a settled decision and one about a limit or exception. For an
   orchestrator use one case from its next action. Use actual open questions
   if decisions are missing. Keep expected answers out of the prompts.
2. The successor reads the sources and writes a short receipt in its own
   durable state after exclusive claim. In its own words give the permitted
   action, prohibited action, reason and source IDs for each case and the
   actual next step. Include the revision and unresolved differences. Link
   the receipt in the brief and single startup ACK. A copied list of IDs
   does not demonstrate understanding.
3. The startup verifier compares answers with the sources and current revision
   before accepting startup. Record the result with the generation. On error
   hold startup, identify the discrepancy and have the same claimant correct
   the receipt and brief. Verify by rereading, without a second claim, ACK
   or launch. Recheck affected answers if the register changed. In a manual
   transfer show the human the cases, answers and sources for verification
   before asking for continue. A pending human gate still requires its own
   answer. An early answer or continue cannot bypass a failed check.
4. For a team transfer the planner and owner also compare revision and
   shared decisions at rebind before dependent dispatch. Reconcile differences
   from source without waking parked roles or transferring authority back.
