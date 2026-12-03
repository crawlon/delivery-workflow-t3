# delivery-workflow-t3 review ledger

Last review: none yet. Window for the first review starts 2026-12-03T00:00:00Z.
Plugin version at seed: 1.0.0 (repo HEAD at seeding; see `git log`).

## Reviewed threads

(none yet)

## Open recommendations

| Id | Opened | Recommendation | Status |
| --- | --- | --- | --- |
| T1 | 2026-12-03 | Run a live smoke test: Codex implementer reviewed by Claude, an approval given in another thread, one handoff. The port was reviewed (Claude review; Codex reviews and two re-checks) but never run. | done 2026-12-03: 1.1.0 smoke test in `dw3-smoke` (Planner-dw3smoke-g2, thread 9123a650), plan complete at `cc80d3a`; its four findings fixed in 1.2.0 |
| T2 | 2026-12-03 | Fixes from the third Codex re-check (commit be26836) were not re-reviewed. | open |
| T3 | 2026-12-03 | Codex review notes live under `~/Documents`, which macOS privacy may block for T3 threads; grant access or have the Codex review also write a copy elsewhere. | open |
| T4 | 2026-12-03 | 1.2.0 changes (H6 review label, typed approvals, stop recovery) untested live; check them in the next real delivery. | partly done 2026-12-03 (round 2 in `dw3-smoke`, roadmap `2b39eb1`): typed approvals and the H6 label passed live; recovery after a stop not run |
| T5 | 2026-12-03 | 1.3.0 `HUMAN NEEDED` pointer (H7) untested live: in the next managed delivery, check that a worker's question shows at the top of the planner's reply, once, with a working link. | failed in round 2: completion notices do not chain, so the lines never reached the owner or planner; fixed in 1.4.0 (send launcher lines with `t3_thread_send`); retest open |
| T6 | 2026-12-03 | Round 3: retest the `HUMAN NEEDED` chain (1.4.0), an approval typed in the planner thread, and recovery after a stop; check the new job names (1.3.1) and commit trailers. | open |

## Trend

| Review | Deliveries | Phases | Tokens/phase | Overhead ratio | Human questions/phase | Notes |
| --- | --- | --- | --- | --- | --- | --- |

## Sync log: Claude sibling

| Date | Claude sha reviewed | Context | Outcome |
| --- | --- | --- | --- |
| 2026-12-03 | `7c81677` (Claude 1.8.5) | Base text of 1.0.0 | Imported as the base (DESIGN.md H2). |
| 2026-12-03 | `16017f8` (Claude 1.8.6) | Release 1.3.0 (questions to the human) | Not applicable: approval quoting, Sol confirmations and Upgrade clause only. |

## Sync log: Codex sibling

| Date | Codex sha reviewed | Context | Outcome |
| --- | --- | --- | --- |
| 2026-12-03 | `d315af5` (Codex 1.8.4) | Ideas for 1.0.0 | 18 ideas restated (DESIGN.md "Codex ideas restated in this edition"). |
| 2026-12-03 | `d315af5` (Codex 1.8.4) | Release 1.3.0 (questions to the human) | No new commits; nothing on surfacing deep questions. |
