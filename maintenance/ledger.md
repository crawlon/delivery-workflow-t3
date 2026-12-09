# delivery-workflow-t3 review ledger

Last review: 2026-12-07T07:30:00Z ([reviews/2026-12-07.md](reviews/2026-12-07.md)). Next window starts there.
Plugin version at seed: 1.0.0 (repo HEAD at seeding; see `git log`).

## Reviewed threads

| Review | Threads |
| --- | --- |
| 2026-12-07 | Round 3 `dw3r3`: Planner-dw3r3-g1 (73c69ef7), Owner-dw3r3-g1 (delegate-task owner-dw3r3-g1), Orchestrator-C-g1 / D-g1 and their job threads (titles only). Rounds 1–2 by metrics only. |

## Open recommendations

| Id | Opened | Recommendation | Status |
| --- | --- | --- | --- |
| T1 | 2026-12-03 | Run a live smoke test: Codex implementer reviewed by Claude, an approval given in another thread, one handoff. The port was reviewed (Claude review; Codex reviews and two re-checks) but never run. | done 2026-12-03: 1.1.0 smoke test in `dw3-smoke` (Planner-dw3smoke-g2, thread 9123a650), plan complete at `cc80d3a`; its four findings fixed in 1.2.0 |
| T2 | 2026-12-03 | Fixes from the third Codex re-check (commit be26836) were not re-reviewed. | done 2026-12-08: Codex Sol re-check (thread Recheck-dw3-be26836) found 5 inconsistencies and one DESIGN gap; fixed in 1.5.0 (gap recorded as A10) |
| T3 | 2026-12-03 | Codex review notes live under `~/Documents`, which macOS privacy may block for T3 threads; grant access or have the Codex review also write a copy elsewhere. | open (2026-12-07: still "Operation not permitted") |
| T4 | 2026-12-03 | 1.2.0 changes (H6 review label, typed approvals, stop recovery) untested live; check them in the next real delivery. | partly done 2026-12-03 (round 2 in `dw3-smoke`, roadmap `2b39eb1`): typed approvals and the H6 label passed live; recovery after a stop not run. 2026-12-07: an unplanned stop (API error) in round 3 was recovered by the human's "Go on", not by the skills (T7) |
| T5 | 2026-12-03 | 1.3.0 `HUMAN NEEDED` pointer (H7) untested live: in the next managed delivery, check that a worker's question shows at the top of the planner's reply, once, with a working link. | failed in round 2: completion notices do not chain, so the lines never reached the owner or planner; fixed in 1.4.0 (send launcher lines with `t3_thread_send`); done 2026-12-07: passed in round 3 (planner items 79, 93) |
| T6 | 2026-12-03 | Round 3: retest the `HUMAN NEEDED` chain (1.4.0), an approval typed in the planner thread, and recovery after a stop; check the new job names (1.3.1) and commit trailers. | partly done 2026-12-07: chain, planner-thread approval, job names and trailers passed; planned stop recovery, D1/D2 and closing conformance not run; D1 approval unanswered since 2026-12-03 20:39Z |
| T7 | 2026-12-07 | F1: a provider error ended Owner-dw3r3-g1's turn and the chain stalled 6 h 12 min unseen. Make the manual recovery route name the next event and a time, repeated in replies while waiting (`sessions.md` → Backstop); keep A2. | done 2026-12-08 in 1.5.0, changed by the human: a parent reacts to a failed child (H8); T3's agent tree now shows every level. Retest live; T3 sending the parent a notice for a failed run would remove the gap |
| T8 | 2026-12-07 | F2: `dw3-metrics.py` marker matches the skill listing in every Claude session (352 transcripts vs 38 real). Match release-pin and skill-path text only; add a self-test. | done 2026-12-08: 43 transcripts (dw3-smoke roles and workers), self-test in `tests/run.sh` |
| T9 | 2026-12-07 | F3: review step 3 uses `t3_thread_search`, which missed the dw3r3 threads; use `t3_thread_list` with `titleContains`. | done 2026-12-08 (`delivery-workflow-t3.md` step 3) |
| T10 | 2026-12-07 | Claude sibling F1/R3: lanes waiting inside the turn instead of ending it with `NO ACTION`; adapt with `t3_thread_wait` if the human adopts R3 there. | not adopted 2026-12-08: Claude 1.8.7 did not adopt R3, and in T3 a `t3_thread_wait` loop (45 s per call) costs one model call per wait, more than the owner wake it saves; reopen with evidence |
| T11 | 2026-12-07 | Claude sibling F4/R12: no `Capability:` lines in round-3 briefs either; mirror the human's R12 decision in `phase-capability.md` and `agent-prompts.md`. | done 2026-12-08: `Upgrade:` line and owner check removed (H9, 1.5.0) |
| T12 | 2026-12-08 | Claude 1.8.7 ideas: no orchestrator compaction limit, consult due at the fourth review without PASS, no `review:` tally; Claude 1.8.8 (`5f1028a`): consult due at the second red review in a row, with a `Reds in a row` line. Restate where they fit T3. | candidate |
| T13 | 2026-12-09 | Round 4 smoke test of 1.5.0 (`maintenance/smoke/2026-12-09-round4.md`): failed-child rule with a forced network failure, commit approval in the planner thread, planned stop and rebinding, closing conformance. | partly done 2026-12-09: round 4 delivered (`dw3-smoke` `11c58c1`), job names, trailers, `HUMAN NEEDED` delivery and cross-provider conformance held; failed child, planner-thread approval and stop/recovery not run; duplicate events found (fixed in 1.5.1); carried to T14 |
| T14 | 2026-12-09 | Round 5 smoke test of 1.5.1 (`maintenance/smoke/2026-12-09-round5.md`): only the checks rounds 2–4 skipped (failed child, approval typed in the planner thread, stop with recovery and rebinding) plus the 1.5.1 duplicate-event fix. | closed 2026-12-09 without a run: the human chose real use over another smoke round. Check these items in real deliveries instead: an approval typed in the planner thread, a failed child, recovery and rebinding after a planner stop, and no repeated owner events (1.5.1). |

## Trend

| Review | Deliveries | Phases | Tokens/phase | Overhead ratio | Human questions/phase | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-07 | 3 smoke rounds (r3 open) | 7 (r3: 1 landed, 1 green) | r3 ≈ 7.8M | ≈ 20 (toy phases) | r3: 1.5 | 6 h 12 min stall after API error (F1); metrics narrowed by hand (F2) |

## Sync log: Claude sibling

| Date | Claude sha reviewed | Context | Outcome |
| --- | --- | --- | --- |
| 2026-12-03 | `7c81677` (Claude 1.8.5) | Base text of 1.0.0 | Imported as the base (DESIGN.md H2). |
| 2026-12-03 | `16017f8` (Claude 1.8.6) | Release 1.3.0 (questions to the human) | Not applicable: approval quoting, Sol confirmations and Upgrade clause only. |
| 2026-12-08 | `b931b1d` (Claude 1.8.7) | Release 1.5.0 | No failed-child rule there; still has `Upgrade:`. 1.8.7 changes → T12. |
| 2026-12-07 | `ba1ce3b` | Review 2026-12-07; their review 2026-12-03 | Commits ledger-only, not applicable. Their F3 already covered (`delegated-jobs.md`); F1 → T10, F4 → T11; F2 not applicable; F5 covered by this edition. |
| 2026-12-09 | `5f1028a` (Claude 1.8.8) | Release 1.6.0 (workers follow the orchestrator) | Not applicable: Claude workers always share its Claude orchestrator's provider. 1.8.8 count-of-reds consult joins T12. |
| 2026-12-09 | `9176cdd` (Claude 1.8.8) | Release 1.7.0 (setup follows the planner) | Ledger-only commits since `5f1028a`; all its roles run on Claude, nothing to adapt. |

## Sync log: Codex sibling

| Date | Codex sha reviewed | Context | Outcome |
| --- | --- | --- | --- |
| 2026-12-03 | `d315af5` (Codex 1.8.4) | Ideas for 1.0.0 | 18 ideas restated (DESIGN.md "Codex ideas restated in this edition"). |
| 2026-12-03 | `d315af5` (Codex 1.8.4) | Release 1.3.0 (questions to the human) | No new commits; nothing on surfacing deep questions. |
| 2026-12-07 | `d315af5` (Codex 1.8.4) | Review 2026-12-07 | No new commits. Review notes not read: macOS privacy blocks `~/Documents/Kodning-LLMs/workflow-reviews/` (T3). |
| 2026-12-08 | `d315af5` (Codex 1.8.4) | Release 1.5.0 | No new commits; nothing on failed runs or upgrade reasons. |
| 2026-12-09 | `d315af5` (Codex 1.8.4) | Release 1.6.0 (workers follow the orchestrator) | No new commits; its Codex orchestrator already uses Codex workers, as H10 now says. |
| 2026-12-09 | `d315af5` (Codex 1.8.4) | Release 1.7.0 (setup follows the planner) | No new commits; all its roles run on Codex, nothing to adapt. |
