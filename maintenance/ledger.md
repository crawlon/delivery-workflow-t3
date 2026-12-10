# delivery-workflow-t3 review ledger

Last review: 2026-12-10T07:35:00Z ([reviews/2026-12-10.md](reviews/2026-12-10.md)). Next window starts there.
Plugin version at seed: 1.0.0 (repo HEAD at seeding; see `git log`).

## Reviewed threads

| Review | Threads |
| --- | --- |
| 2026-12-07 | Round 3 `dw3r3`: Planner-dw3r3-g1 (73c69ef7), Owner-dw3r3-g1 (delegate-task owner-dw3r3-g1), Orchestrator-C-g1 / D-g1 and their job threads (titles only). Rounds 1–2 by metrics only. |
| 2026-12-10 | Round 4 `dw3r4`: Planner-dw3r4-g1 (edeb7724, items 0–149 at 400–500 chars); Owner-dw3r4-g1, Orchestrator-E-g1, Orchestrator-F-g1 by metrics, briefs and titles only. |

## Open recommendations

| Id | Opened | Recommendation | Status |
| --- | --- | --- | --- |
| T1 | 2026-12-03 | Run a live smoke test: Codex implementer reviewed by Claude, an approval given in another thread, one handoff. The port was reviewed (Claude review; Codex reviews and two re-checks) but never run. | done 2026-12-03: 1.1.0 smoke test in `dw3-smoke` (Planner-dw3smoke-g2, thread 9123a650), plan complete at `cc80d3a`; its four findings fixed in 1.2.0 |
| T2 | 2026-12-03 | Fixes from the third Codex re-check (commit be26836) were not re-reviewed. | done 2026-12-08: Codex Sol re-check (thread Recheck-dw3-be26836) found 5 inconsistencies and one DESIGN gap; fixed in 1.5.0 (gap recorded as A10) |
| T3 | 2026-12-03 | Codex review notes live under `~/Documents`, which macOS privacy may block for T3 threads; grant access or have the Codex review also write a copy elsewhere. | done 2026-12-10: the notes folder was readable from the T3 review thread |
| T4 | 2026-12-03 | 1.2.0 changes (H6 review label, typed approvals, stop recovery) untested live; check them in the next real delivery. | partly done 2026-12-03 (round 2 in `dw3-smoke`, roadmap `2b39eb1`): typed approvals and the H6 label passed live; recovery after a stop not run. 2026-12-07: an unplanned stop (API error) in round 3 was recovered by the human's "Go on", not by the skills (T7) |
| T5 | 2026-12-03 | 1.3.0 `HUMAN NEEDED` pointer (H7) untested live: in the next managed delivery, check that a worker's question shows at the top of the planner's reply, once, with a working link. | failed in round 2: completion notices do not chain, so the lines never reached the owner or planner; fixed in 1.4.0 (send launcher lines with `t3_thread_send`); done 2026-12-07: passed in round 3 (planner items 79, 93) |
| T6 | 2026-12-03 | Round 3: retest the `HUMAN NEEDED` chain (1.4.0), an approval typed in the planner thread, and recovery after a stop; check the new job names (1.3.1) and commit trailers. | partly done 2026-12-07: chain, planner-thread approval, job names and trailers passed; planned stop recovery, D1/D2 and closing conformance not run; D1 approval unanswered since 2026-12-03 20:39Z |
| T7 | 2026-12-07 | F1: a provider error ended Owner-dw3r3-g1's turn and the chain stalled 6 h 12 min unseen. Make the manual recovery route name the next event and a time, repeated in replies while waiting (`sessions.md` → Backstop); keep A2. | done 2026-12-08 in 1.5.0, changed by the human: a parent reacts to a failed child (H8); T3's agent tree now shows every level. Retest live; T3 sending the parent a notice for a failed run would remove the gap |
| T8 | 2026-12-07 | F2: `dw3-metrics.py` marker matches the skill listing in every Claude session (352 transcripts vs 38 real). Match release-pin and skill-path text only; add a self-test. | done 2026-12-08: 43 transcripts (dw3-smoke roles and workers), self-test in `tests/run.sh` |
| T9 | 2026-12-07 | F3: review step 3 uses `t3_thread_search`, which missed the dw3r3 threads; use `t3_thread_list` with `titleContains`. | done 2026-12-08 (`delivery-workflow-t3.md` step 3) |
| T10 | 2026-12-07 | Claude sibling F1/R3: lanes waiting inside the turn instead of ending it with `NO ACTION`; adapt with `t3_thread_wait` if the human adopts R3 there. | not adopted 2026-12-08: Claude 1.8.7 did not adopt R3, and in T3 a `t3_thread_wait` loop (45 s per call) costs one model call per wait, more than the owner wake it saves; reopen with evidence |
| T11 | 2026-12-07 | Claude sibling F4/R12: no `Capability:` lines in round-3 briefs either; mirror the human's R12 decision in `phase-capability.md` and `agent-prompts.md`. | done 2026-12-08: `Upgrade:` line and owner check removed (H9, 1.5.0) |
| T12 | 2026-12-08 | Claude 1.8.7 ideas: no orchestrator compaction limit, consult due at the fourth review without PASS, no `review:` tally; Claude 1.8.8 (`5f1028a`): consult due at the second red review in a row, with a `Reds in a row` line. Restate where they fit T3. | done 2026-12-10 in 1.8.0 (H13): count-based, Codex 1.8.5 details; compaction-limit idea not adopted (no handoff evidence here) |
| T13 | 2026-12-09 | Round 4 smoke test of 1.5.0 (`maintenance/smoke/2026-12-09-round4.md`): failed-child rule with a forced network failure, commit approval in the planner thread, planned stop and rebinding, closing conformance. | partly done 2026-12-09: round 4 delivered (`dw3-smoke` `11c58c1`), job names, trailers, `HUMAN NEEDED` delivery and cross-provider conformance held; failed child, planner-thread approval and stop/recovery not run; duplicate events found (fixed in 1.5.1); carried to T14 |
| T14 | 2026-12-09 | Round 5 smoke test of 1.5.1 (`maintenance/smoke/2026-12-09-round5.md`): only the checks rounds 2–4 skipped (failed child, approval typed in the planner thread, stop with recovery and rebinding) plus the 1.5.1 duplicate-event fix. | closed 2026-12-09 without a run: the human chose real use over another smoke round. Check these items in real deliveries instead: an approval typed in the planner thread, a failed child, recovery and rebinding after a planner stop, and no repeated owner events (1.5.1). 2026-12-10: drop the planner-thread approval item (T16). |
| T15 | 2026-12-10 | F1: `dw3-metrics.py` misses archived Codex sessions (`~/.codex/archived_sessions`; round 4's 3 Codex jobs, 0.72M), counts whole-file tokens of transcripts merely touched in the window, counts maintenance sessions run from T3 scratch folders (69.5M) and `codex-auto-review` rollouts. Scan the archive, window the tokens, classify delivery by launch prompt or worker brief, self-test each. | done 2026-12-10 (1.8.0 maintenance): archive scanned, window tokens, role/worker/other (subagents follow their parent), auto-review and zero-window skips, 25 self-test checks; Codex review fixes applied |
| T16 | 2026-12-10 | F2: the planner sends the human to the asking thread (H7; Planner-dw3r4-g1 item 63 "only an answer typed there counts"), so an approval typed in the planner thread cannot be tested. Drop it from T14; in `t3-roadmap-planner/SKILL.md` say "an answer here does not reach it" instead. | done 2026-12-10 in 1.8.0: planner wording and scenario; dropped from T14 |
| T17 | 2026-12-10 | F3: F1 phase of round 4 has no `Cost:` line; E's carry `quota=?`. Drop the `review:` tally and `quota=` (Claude R59, 1.8.7) and count review jobs by title in the metrics tool. | done 2026-12-10 in 1.8.0 (H16) |
| T18 | 2026-12-10 | New T3 capabilities unused: `t3_thread_send` `outputSchema` + `t3_submit_output`, `freshContext`, `t3_queue`. Trial structured verifier verdicts in a smoke run before any DESIGN change. | watch |
| T19 | 2026-12-10 | Claude 1.8.9 / Codex 1.8.5: one role per thread. A start prompt never names two roles; a thread started by one takes the role named first, does none of the other's work and has it launched by the usual launcher (`shared-protocol.md` → Handover readiness, planner and owner `SKILL.md`, scenario). Evidence there: 47 min of a planner dispatching an implementer (CT-259). | done 2026-12-10 in 1.8.0 (H14) |
| T20 | 2026-12-10 | Codex 1.8.5 / Claude 1.8.6: a brief or handoff that quotes a human-reserved action carries its verified standing exceptions beside it. Partly covered by receipts; add one clause to Handover readiness. No evidence here yet. | done 2026-12-10 in 1.8.0 (H15) |
| T21 | 2026-12-10 | Human request: a simplicity checkpoint. Ponytail was only instructed (planning worker, implementer); no reviewer checked it. Phase verifier gets a nonblocking `simplicity:` lens; conformance check a `SIMPLICITY:` pass; planner decides cleanup at the milestone. Model: existing review routes (A12), Neon only as an outside view. | done 2026-12-10 in 1.9.0 (H17, A12) |
| T22 | 2026-12-10 | Trial (human request): Neon as a parallel reviewer. Round 1 on 1.9.0 (`c924f57`, same brief): Astra / high (Verifier-dw3-1.9.0-2) BLOCKED, 2 blockers + 1 minor, all confirmed, ~3 min, 31 items; it alone found lane-unsafe closing of open items and the missing `NO REFERENCE` verdict. Gemini 4 Neon / high via Antigravity (Verifier-dw3-1.9.0-3, ran as `gemini-4-neon-high`) BLOCKED, 1 blocker + 4 minor, all confirmed, ~6 min, 53 items, stayed read-only in plan mode (no read-only runtime); it alone found the simplicity list missing from the owner's brief and every rollover carry list, plus the one-writer slip in the migration note, owner milestone wording and stale CHANGELOG text. Both found the adjudication gap (Astra blocker, Neon minor: Neon under-rated it). No false positives from either. Neon read more files (owner and rollover references) and cited more precisely; Astra reasoned deeper about multi-lane state. Round 2 on `b86ba81`: Astra (Verifier-dw3-1.9.0-4) 1 blocker + 1 minor, ~2 min, 15 items; Neon (Verifier-dw3-1.9.0-5) 1 blocker + 3 minor, ~6 min, 59 items; all confirmed, none false. Both found the same blocker from different sides (Astra: a milestone holding only part of a lane; Neon: the brief named no lanes and the reviewer had no rule for using commit seen, with the exact `merge-base --is-ancestor` fix) and the `NO REFERENCE` reporting gap; Neon alone found milestone disposal not scoped to its lanes and two stale scenarios. Neon stayed read-only again. Summary over two rounds: Neon 9 confirmed (6 unique), Astra 5 confirmed (3 unique), no false positives; Neon under-rated one blocker; Neon about 2-3x slower. On this evidence the human chose (2026-12-10) to add Neon to the workflow as a parallel second opinion on the simplicity and drift checks and as a parallel consultant, never a gate: DESIGN.md H18, evaluated after 20 rounds. | done 2026-12-10 in 1.9.0 (H18); evaluation open |

## Trend

| Review | Deliveries | Phases | Tokens/phase | Overhead ratio | Human questions/phase | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-07 | 3 smoke rounds (r3 open) | 7 (r3: 1 landed, 1 green) | r3 ≈ 7.8M | ≈ 20 (toy phases) | r3: 1.5 | 6 h 12 min stall after API error (F1); metrics narrowed by hand (F2) |
| 2026-12-10 | 1 smoke round (r4, 1.5.0) | 3 landed, 0 repairs | ≈ 10.2M | ≈ 25 (toy phases) | 1.33 | 66 min wall, 46 min human wait; 7/20 planner runs no-op; metrics repaired by hand again (F1) |

## Sync log: Claude sibling

| Date | Claude sha reviewed | Context | Outcome |
| --- | --- | --- | --- |
| 2026-12-03 | `7c81677` (Claude 1.8.5) | Base text of 1.0.0 | Imported as the base (DESIGN.md H2). |
| 2026-12-03 | `16017f8` (Claude 1.8.6) | Release 1.3.0 (questions to the human) | Not applicable: approval quoting, Sol confirmations and Upgrade clause only. |
| 2026-12-08 | `b931b1d` (Claude 1.8.7) | Release 1.5.0 | No failed-child rule there; still has `Upgrade:`. 1.8.7 changes → T12. |
| 2026-12-07 | `ba1ce3b` | Review 2026-12-07; their review 2026-12-03 | Commits ledger-only, not applicable. Their F3 already covered (`delegated-jobs.md`); F1 → T10, F4 → T11; F2 not applicable; F5 covered by this edition. |
| 2026-12-09 | `5f1028a` (Claude 1.8.8) | Release 1.6.0 (workers follow the orchestrator) | Not applicable: Claude workers always share its Claude orchestrator's provider. 1.8.8 count-of-reds consult joins T12. |
| 2026-12-09 | `9176cdd` (Claude 1.8.8) | Release 1.7.0 (setup follows the planner) | Ledger-only commits since `5f1028a`; all its roles run on Claude, nothing to adapt. |
| 2026-12-10 | `8d7dee2` (Claude 1.8.8) | Review 2026-12-10; their review 2026-12-07 (today's not yet written at 07:35Z) | Commits ledger-only (R61 adoptions). R58/R61 → T12; R59 → T17; R57 already in T12; F4 not applicable yet. |
| 2026-12-10 | `bca271d` (Claude 1.8.9) | Update 2026-12-10 (human request); their review 2026-12-10 | One role per agent → T19; window tokens → T15; owner 200k compaction trial not applicable yet (watch); consult F3 → T12. |
| 2026-12-10 | `bca271d` (Claude 1.8.9) | Release 1.8.0 | Restated R48 (one role), 1.8.8 count consult, R59 (no tally), R49 (window tokens); owner compaction-window trial not adopted (Claude Code setting). |
| 2026-12-10 | `bca271d` (Claude 1.8.9) | Release 1.9.0 | No commits since; ponytail instructed in planner and implementer only, no simplicity review. Nothing restated. Its no-dual-review and Gemini rules unchanged; H18 is this edition's own non-gating trial. |

## Sync log: Codex sibling

| Date | Codex sha reviewed | Context | Outcome |
| --- | --- | --- | --- |
| 2026-12-03 | `d315af5` (Codex 1.8.4) | Ideas for 1.0.0 | 18 ideas restated (DESIGN.md "Codex ideas restated in this edition"). |
| 2026-12-03 | `d315af5` (Codex 1.8.4) | Release 1.3.0 (questions to the human) | No new commits; nothing on surfacing deep questions. |
| 2026-12-07 | `d315af5` (Codex 1.8.4) | Review 2026-12-07 | No new commits. Review notes not read: macOS privacy blocks `~/Documents/Kodning-LLMs/workflow-reviews/` (T3). |
| 2026-12-08 | `d315af5` (Codex 1.8.4) | Release 1.5.0 | No new commits; nothing on failed runs or upgrade reasons. |
| 2026-12-09 | `d315af5` (Codex 1.8.4) | Release 1.6.0 (workers follow the orchestrator) | No new commits; its Codex orchestrator already uses Codex workers, as H10 now says. |
| 2026-12-09 | `d315af5` (Codex 1.8.4) | Release 1.7.0 (setup follows the planner) | No new commits; all its roles run on Codex, nothing to adapt. |
| 2026-12-10 | `d315af5` (Codex 1.8.4) | Review 2026-12-10; notes `CURRENT_REVIEW.md`, `2026-12-07.md`, `HANDOFF.md` (header) | No new commits. Notes read for the first time (T3 done). Its findings 1 and 3 already covered here (approval receipts; T7/H8); finding 2 not checked (no handoff this window). |
| 2026-12-10 | `9947be8` (Codex 1.8.5) | Update 2026-12-10 (human request) | Repeated review stop (count-based) → T12; one role per chat → T19; standing exceptions beside quotes → T20 (partly covered); refusal fallback scope already covered. |
| 2026-12-10 | `9947be8` (Codex 1.8.5) | Release 1.8.0 | Restated its repeated review stop details, one retained role per chat, standing exceptions beside quoted limits. |
| 2026-12-10 | `9947be8` (Codex 1.8.5) | Release 1.9.0 | No commits since; no ponytail or simplicity review rule. Nothing restated. |
