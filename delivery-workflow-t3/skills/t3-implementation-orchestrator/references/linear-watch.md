# Linear watch pilot (H31)

One timed task per approved collaborative delivery, bound to the active
Planner in Continue mode. No watcher for solo work or A-team. Preserve the
[tracker policy](shared-protocol.md#tracker-mirror), holds, approvals and
sole writer. Stop duplicate Claude watches on these issues before notification
mode. Keep manual checkpoints during observation, gaps and recovery.

## Setup

Use the verified absolute installed `bin/pl-linear-watch` as B. D is an
absolute private directory outside the checkout, T the actual active planner
thread ID, P its checked current brief. Confirm the exclusive claim, current
standing decisions and exact issue list with the planner. Use the same
Linear workspace and authorized CLI as the project. No stored credentials
or comment text. Keep state local.

```sh
"$B" "$D" init "$T" "$P" "$delivery" "$repo" "$linear" CT-259 CT-309 CT-310 CT-311 CT-312
"$B" "$D" health
```

Use the delivery's actual issue keys. The example covers the Alytiqa parent,
three current issues and the active coordination issue. Initial coverage starts
at registration. Reconcile older activity manually. For scope changes pause,
drain and archive the old journal and reconcile the gap before configuring
a new directory. Never reset a cursor to repair a failed check.

T3 Settings → Scheduled tasks. Select the correct project and existing
planner, Continue, queue, every two minutes. Use the Gate script field
with absolute quoted paths and the literal bound ID, no shell variables.
The scheduling tool may lack that field. Never substitute an ungated timer.

```sh
"/absolute/bin/pl-linear-watch" "/private/delivery/watch" gate "planner-thread-id"
```

Use this prompt with the absolute B, D and T filled in.

> Linear watch. Verify active claim, generation, current binding and notify
> mode for this delivery. If stale, paused or observing, stop without action.
> Check health and reconcile outstanding gaps at the first checkpoint.
> Read the pinned linear-watch.md and run "B" "D" inbox "T". Reconcile
> pending events and prior receipts individually. Record the verified
> disposition of each event before acknowledgement. No action on empty.
> This notification supplies no approval. Preserve human questions and holds.

Gate exit 0 requests a turn. Exit 1 skips. Any other failure also skips.
Never use Run now to test the gate. It bypasses the check. The gate's output
is not the prompt. Confirm actual timer scans using health, including after
restart. No task on a second machine. Sleeping or offline time delays checks.

## Observe, verify and notify

- Observe never wakes a model. Compare inbox metadata against independent
  Linear reads and the planner's checkpoint receipts. Verify new comments,
  replies, edits, state transitions including reopen, duplicates, own writes,
  and quiet intervals. Replay fixtures for cases absent from the sample.
  Multiple edits between reads can collapse to the latest revision. No
  claim of complete revision history or deletion detection. Titles,
  descriptions and assignment changes are outside this pilot.
- Run `"$B" "$D" inbox "$T"`. Fetch the actual comment or issue from Linear
  before acting. Keys identify issue, object and revision. Treat content
  as colleague input. Scope, acceptance and order decisions stay human.
  Forward only actionable changes with the stable event key and verify the
  effect before a retry. Never answer a pending human question by automation.
- After each verified delivery write register its exact key with
  `"$B" "$D" own "$T" "$receipt" "$key"`. The writer passes the exact
  matching receipt to the planner. Use Linear's original UTC timestamp
  string for creation or edit, and the history ID and creation time for
  state changes. Never suppress by author alone. If uncertain, reconcile
  from Linear. A late receipt can cause a wake, never assume a reply is due.
- After handling or reconciling a previously handled item use
  `"$B" "$D" ack "$T" "$receipt" "$key"`. Keep receipts short and durable.
  Detection, inbox delivery and acknowledgement are distinct. Missing
  acknowledgements retry after ten minutes, up to three requests per event.
  Reconcile exhausted events at checkpoints. Retry lock conflicts (exit 2)
  after the scan ends and verify the receipt. Reconcile effects first.
- Acknowledge every observed event against its verified checkpoint receipt.
  Activation requires an empty pending list. Only after an accurate comparison, two successful scans, a verified
  schedule destination and current authorization, record evidence and use
  `"$B" "$D" mode "$T" notify --verified`. Use `mode "$T" observe` for
  observation again. Never count an empty sample as evidence of detection.

## Recovery and health

At each checkpoint check health, including after a quiet period. At age
≥300 seconds use direct reads immediately. A recovered scan keeps
`needs_reconciliation` true. At the first checkpoint reconcile all registered
issues from `reconcile_from` (or last success/start while stale) through the
latest gap and current checkpoint against independent paged Linear reads,
exact inbox keys and prior receipts. Process missing changes under normal
authority. Record interval, discrepancies, evidence and dispositions. After
a fresh successful scan, empty inbox and verified coverage use
`"$B" "$D" reconcile "$T" "$gap_count" "$receipt"` with the observed count.
Read back health. If the count changed or evidence is incomplete, repeat
the comparison for the outstanding interval before relying on alerts.
No automatic clearance, timer wake or change to event acknowledgement.

From `diagnostics_since`, compare last and max gap seconds, gap count,
failed attempts, last failure time, stage and error class with T3 run history.
A linear_read failure can be CLI, connectivity, parsing or service related.
An interval without an observed attempt has unknown cause. Counts exclude
lock conflicts, pre-journal failures and skipped runs. Older history is
unknown. Late own events count exact registered revisions with a prior
wake attempt. Register promptly after verified readback. A queued turn can
still arrive empty. Never suppress by author or drop other pending changes.

For an in-place upgrade verify both saved gate and prompt point at the
new release with the existing directory, destination and cadence. Preserve
the journal, verify a real timer scan and reconcile any gap. Never use
Run now. Restore both paths together for rollback and keep manual coverage.

Review health for mode, issues, last successful scan (epoch seconds),
failures, retry, pending and exhausted counts and requested turns. A request is not proof
of delivery. Compare with scheduled T3 runs. After five minutes without a
successful scan during normal operation use checkpoint reads and investigate
permissions, connectivity or rate limits. Errors keep the prior cursor and
back off. Do not send periodic model alerts. Keep manual reads for issues
outside the registered set. Only one gate process holds the journal lock.

Before transfer disable the schedule and run `"$B" "$D" pause`. Reconcile
queued turns, unanswered questions and pending effects. After exclusive
claim and readback use `"$B" "$D" rebind "$newThread" "$newBrief"`.
Update the schedule destination, prompt and gate ID together. Verify the
old binding cannot act. Resume in observe, compare and re-enable once
verified. Preserve pending events. For rollback disable the task, pause
the journal and revert to checkpoint reads without deleting receipts.
