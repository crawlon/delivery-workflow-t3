# delivery-workflow-t3: design decisions

The T3 Code edition of the delivery workflow. One plugin that loads in Claude
and Codex threads inside T3 Code and coordinates roles and workers on any
provider T3 offers.

Base text: Claude delivery-workflow 1.8.5 (`crawlon/claude-skills` at
`7c81677`). Ideas from the Codex edition 1.8.4 (`crawlon/delivery-owner` at
`d315af5`) are restated in this repository's own words, never copied.

Every rule file must agree with this document. When a rule file and this
document disagree, this document wins until the rule file is fixed.

## Human decisions (2026-12-03)

| # | Decision | Source |
| --- | --- | --- |
| H1 | Separate repository, `~/dev/delivery-workflow-t3`. | human |
| H2 | Claude 1.8.5 is the base text; Codex ideas are restated, never copied. | human |
| H3 | Verifier choice merges both editions: the reviewer comes from a provider other than the material author; strength follows the ordinary / high-impact split. | human |
| H4 | A trusted human approval counts wherever the human gave it, once the acting role has verified it at its source. | human |
| H5 | When the planner skill is read in (establish, before any plan work), the planner asks the human which models the other roles use: owner, orchestrator, implementers and reviewers. It offers only models `orchestrator_capabilities` lists, with the A9 defaults and the H3 reviewer table as the recommended options, and records the answers as the complete resolved role profile in a snapshot file in its planning state, passed by path to every role. The launch agreement reuses them and does not ask again; a later change is a new human answer. | human |
| H6 | The `degraded-independent-verification` label applies only when one provider both built and reviewed the work (or the author is unconfirmed). Once two providers took part, as with mixed Claude and Codex authorship or a range whose phases were built and reviewed across providers, a reviewer from either one counts as `cross-provider`; no third provider is needed. The label is inherited from the one-provider editions. (2026-12-03, after the 1.1.0 smoke test) | human |
| H7 | A question for the human also reaches the thread the human watches. The asking role (or, for a question-tool question, its launcher) writes a one-line `HUMAN NEEDED: <name>: <question> → <link>` pointer. Each role passes it to its own launcher, with `t3_thread_send` whenever no completion notice will carry it (notices do not chain: see the mechanics table), and the planner (or the role the human started) shows it first in its reply. It is passed once per question, carries no authority, and the human still answers in the asking thread. (2026-12-03: T3's Agents panel shows one level, and T3 marks a parent only for a subagent's approval, so deeper questions were missed) | human |
| H8 | A parent reacts to a failed child. T3 sends no notice when a child's run fails, so a role checks for its own failed children (`t3_thread_list`, `statuses: ["failed"]`) before ending a turn in which it waits on one, and acts on any failure it hears of. It acts only on a child that still holds a live job, records the retry for the child's current job before sending it (one retry per job, whatever run fails next), inspects the workspace first for a writing child, and retries a transient error once with `t3_thread_send`. After a second failure or a non-transient error it uses only an already-recorded fallback route (such as the reviewer fallback); otherwise it passes a `HUMAN NEEDED` line up. A failed thread further down is reported to its own parent with one `FAILED CHILD` message, never retried by the role that found it. It never picks a provider, model or replacement outside a recorded route. (2026-12-08, after the round-3 smoke test: Owner-dw3r3-g1 failed on a network error and the chain stalled 6 h) | human |
| H9 | No `Upgrade:` line and no owner check for one. Repairs keep the phase's tier unless new complexity requires escalation under H38; moving a phase up a tier is the orchestrator's judgement, recorded in the capability record. (2026-12-08, after the first review: neither edition's roles wrote the line, Claude review 2026-12-03 F4) | human |
| H10 | Workers follow their orchestrator's provider. The implementer rows (every tier and the fallback) run on the orchestrator's provider: a Codex orchestrator implements with Codex workers, a Claude orchestrator with Claude workers. The human may still name other implementers in the H5 answer. Which provider orchestrates follows the planner's provider (H12). Reviewers keep the H3 table: Codex-written work goes to Claude Opus 5.6 (ordinary) and Fable 5.2 (high-impact, chunk reviews). (2026-12-09) | human |
| H11 | The consultant comes from the provider other than the planner and owner's, which is the reviewers' opposite side: Codex `gpt-6.3-astra` / xhigh when the planner and owner run on Claude (Claude reviews the Codex-written code), Claude Fable 5.2 / high when they run on Codex. This covers the deep consult (the root-cause consult included) and outside views. Its fallback is the next model on the same provider (Astra → Sol, Fable → Opus). A profile with no second provider (`claude-only`) keeps its own. (2026-12-09) | human |
| H12 | The recommended setup follows the planner's provider: the human starts the planner on Claude Opus 5.6 or Codex `gpt-6.3-astra` / high, and the rest mirrors. The owner runs on the planner's provider; the orchestrator, and with it the workers (H10) and the consultant (H11), on the other one; reviewers follow the author, so they land on the planner's side. Planner on Opus → `default` (Astra 6.3 / medium orchestrator, Codex workers, Opus / Fable review, Astra consults). Planner on Astra 6.3 → `codex-planner` (Opus orchestrator, Claude workers, Astra 6.3 High / XHigh review, Fable consults). (2026-12-09, updated 2026-12-13 per H29) | human |
| H13 | The root-cause consult is due by count, not by judging blocker kinds: at a phase's second red review in a row. A red is a settled review round that ends `BLOCKED` or `INCONCLUSIVE` on substance: a full review, a repair re-check (`Confirms: sol` included) or a design review of the phase, counted once per round whatever retries or fallback reviewers it took. A failed, cancelled or refused job is not a review result and adds nothing. Only a `PASS` that clears the phase resets the count. At the second red, no repair, revision or dependent work on the phase until one consult's answer is recorded; after it, two more reds in a row go to the human. The consult advises: it resets no repair limit, gate or required verification. (2026-12-10, after review 2026-12-10: Claude 1.8.8 and Codex 1.8.5 both moved to a count because the judged trigger rarely fired; Claude ledger R58, R61) | human |
| H14 | One role per thread. A start prompt, handover entry or packet starts one role and never names two for one thread ("Planner-g2, also acting as Orchestrator-g5"). A thread started by such a prompt takes the role named first, does none of the other role's work, and has that role launched by its usual launcher after reconciling running threads; whoever owns the entry corrects it. (2026-12-10, after Claude 1.8.9 and Codex 1.8.5: a merged CT-259 prompt had a planner dispatching an implementer for about 47 minutes) | human |
| H15 | A brief, launch prompt, handover entry or Standing delivery practice that quotes or summarizes an action reserved for the human carries the verified standing exceptions to it beside the restriction, each with its receipt (thread id and item id, allowed in durable text for this purpose). A successor that finds a restriction without them checks the original sources before asking the human again. (2026-12-10, after Codex 1.8.5 and Claude 1.8.6: a quote copied without its exception caused repeated approval asks) | human |
| H16 | The `Cost:` line is `<wall>; dominant <step and count>`, plus `quota=+<n>%` only for a provider with a reading (A6). No review tally: the review counts rounds from job titles and verdict files. It is also a commit trailer (H24). (2026-12-10, after round 4 left one of three phases without a `Cost:` line; Claude 1.8.7 removed its tally after three reviews of it being skipped, Claude ledger R59) | human |
| H17 | Simplicity is checked, not only instructed. The phase verifier also reviews its diff for over-engineering (reinvented standard library, an unneeded dependency, a speculative abstraction, flexibility nothing uses) and reports each as a nonblocking `simplicity:` finding with what to cut and what replaces it. Such a finding blocks only when the excess breaks a stated acceptance criterion, ruling, invariant or repository requirement, and then it is an ordinary blocker; an adjudicator upholds such a blocker only when the breach is named and shown. Nonblocking findings never make a round red by themselves: a review with only nonblocking findings and enough evidence is a `PASS`, so it is not a red under H13 and starts no repair round. The orchestrator records the findings in its brief. The conformance check, with or without an architecture reference, adds a `SIMPLICITY:` section for the whole range. Whoever commissions it keeps the open items, collected from every lane and tied to their lane, until each is disposed of at a milestone: a cleanup phase is scheduled or the excess is recorded as accepted. That choice never holds the milestone. (2026-12-10, the human asked for a simplicity checkpoint: ponytail was only an instruction to the planning worker and implementer, and no reviewer checked it) | human |
| H18 | A second opinion and a second consultant on a third provider (a trial until H25 kept it). When the role profile has `verifier.second` (recommended: Antigravity `gemini-4-neon`, `thought_level` high, plan mode), each phase review and each conformance check also runs that reviewer in parallel on the same candidate, for simplicity (H17) and architecture drift only: it does no correctness review and returns no phase or chunk verdict. It never clears or holds anything by itself. Its simplicity items join the open list, marked by source. An invariant breach that only it reports goes to the gating reviewer (or, for a conformance check, to the commissioner's spot-check) to confirm or refute; only a confirmed breach acts. When the profile has `consultants.second` (same recommendation; a planner that recommends no consultant under A11 recommends no second consultant either), every `consultants.deep` or `consultants.outside_view` question, the root-cause consult included, also goes to it in parallel; the asker weighs both answers and records its decision. A second job that fails on an execution error gets one retry; a denial, refusal or cancellation is recorded and skipped at once, under the refusal rule. Either way it raises no `HUMAN NEEDED` and nothing waits for it beyond that. Its output is never read as a verdict. Each round records one evaluation line (a commit trailer under H24), and the twice-weekly review tallies them. (2026-12-10, the human, after two parallel Astra and Neon re-checks of 1.9.0 in which Neon found 6 confirmed issues Astra missed, with no false positives; the 2026-11-30 replay, where Neon as a gate passed 3 of 7 slices with real blockers, is why it never gates) | human |
| H19 | Trial: the conformance listing and the milestone gate's conformance condition are computed by `bin/pl-conformance`, not worked out by hand. Each conformance check, each later change to its open blockers and each accepted milestone is one fixed record line (`conformance-check:`, `blocker-update:`, `milestone-accepted:`) in the records file: a plain-text file of its own beside the commissioner's notes, which name its path, naming full commit ids, and a role that records a check copies that line unchanged. `pl-conformance between` and `milestone` print which lanes a check lists, at which commits and over which ranges, or that a between-milestone check is skipped; `pl-conformance gate` says whether a milestone check of the current revision was made at the milestone's HEAD over every lane with no open blocker. The rules stay written in `retained-planning.md` and stay binding; the script applies them, read-only and offline, and starts no agent. Judgment stays with the roles: whether a revision changes structure and which lanes it affects, the reviewer route and any override, and acceptance itself. When the script errors the role fixes the record it names; when it cannot run, the role applies the written rule and says so. After the first delivery that reaches a milestone with it, the twice-weekly review compares its listings with the written rules and recommends keeping or dropping it. (2026-12-10, the human, after asking which processes could be code rather than agent bookkeeping; six of the fifteen 1.9.0 review rounds fixed conformance-range edge cases in prose; records file 2026-12-11, the human, after eleven 1.10.0 review rounds each found another Markdown form in the notes that hid or cleared a blocker) | human |
| H20 | Quiet coordination. A message goes only when the recipient must act or its work changes: a decision request, a ruling, a changed assignment or dependency, a stop, a handoff, or one of the lines the recipient acts on. Never an acknowledgement, thanks, agreement, "noted", an FYI, or a copy of what a notice already carries. A role sends one message per recipient per turn, with every decision for it. The owner sends the planner only `HUMAN NEEDED` lines and the planner-bound events its coordination rules list (one list: a reached review checkpoint, drift triggers, a due conformance check, a milestone ready or completed, `HANDOFF_DUE`, a planning conflict or plan revision request, a direction-review result, completion, a failed child it cannot recover), by message when a lane's notice started its turn; the rest stays in the owner index, which the planner reads at its review checkpoint. A turn's final message with nothing for the launcher starts `NO ACTION:`, and a launcher ends a run started by such a notice in one line; its only tool call is the H8 failed-child check when it waits on a child (H8 comes first). A new lane's ready startup acknowledgement still gets its `CONTINUE`. (2026-12-11, the human, after the review of that day: Planner-ateam-g23's 594 runs were 64% owner turn-end notices and 29% owner sends of the same reports, about 63% no-ops; Owner-ateam-g22 sent 917 messages, about 700 to lanes and many of them acknowledgements, each waking a lane whose reply woke it again; Claude coordinators spent about 82% of the Claude tokens. The full fix is a T3 option that notifies a parent only for failures, questions and explicit sends.) | human |
| H21 | No agent answers another thread's pending question. No role calls `t3_pending_request respond` on, or messages an answer to, a question pending in any other thread: its child's, its launcher's or a peer's, even with the human's own answer given elsewhere. A role that holds that answer tells the human that the other thread still waits, with its link. (2026-12-11, the human, after Owner-ateam-g22 filled Planner-ateam-g23's pending form with the choices the human had typed into its own; the old rule covered only questions from below. The full fix is a T3 change that refuses or marks an agent's `respond` on another thread.) | human |
| H22 | One asker per decision. A decision that a lane, the owner or the planner is already putting to the human stays with that asker; another role passes its pointer once (H7) and never asks it again in its own words. A role about to ask the human checks the pending questions of the threads it launched and of its launcher first. (2026-12-11, the human, after five decisions were put to the human twice in 14 hours) | human |
| H23 | After a refusal, a route the human then names (typed, or a form choice, which grants nothing else) is the decision, and the same lane runs it. No role relabels a refusal as an availability or execution failure to retry or reroute it, and no role replaces a lane to get a route it declined run. (2026-12-11, the human, after an owner called Astra's cybersecurity refusal an availability failure and replaced the lane that declined to reroute) | human |
| H24 | The `Cost:` line (H16) and the `Second:` line (H18, H25) are commit trailers of the phase commit, beside `Implemented-by` and `Reviewed-by`, as well as lines of the phase report; a conformance check, which has no commit, keeps its `Second:` line with its record in the commissioner's notes. (2026-12-11, the human, after `Cost:` was missing on 10 of 21 landings and `Second:` on 32 of about 38 rounds, while trailers were kept on 14 of 18) | human |
| H25 | The H18 second opinion and second consultant are kept, no longer a trial, and tightened: the launcher passes the route's options unchanged (`thought_level: high` for Neon) and records the executed model it got; the prompt forbids verdict words (`PASS`, `BLOCKED`, `VERDICT`, `CONFORMS`); and a round may skip the second opinion when it only re-checks the repair of findings already raised, or when the diff touches only tests, docs or comments. A skipped round records `Second: skipped (<reason>)`. (2026-12-11, the human, after about 38 live rounds: 3 confirmed items only the second found, −2 to +5 minutes added, no refusals; against it, two seconds gave verdict-like output and one ran at low thought level) | human |
| H26 | Only the coordinator opens a pull request, at a milestone, on a typed go-ahead verified at its source or a recorded standing exception; a planner's message, or a general "go on as you were", is neither. (2026-12-11, the human, after a draft PR was opened on a planner message following "T3 is back. Go on as you were.", Claude sibling F2) | human |
| H27 | Adopting this edition from any other harness or version runs one version-free checklist before the first new action: a typed reply for every carried consent or approval (a form answer grants nothing), a full H5 role-profile snapshot for the new planner's provider, and the release pin. (2026-12-11, the human, after both live deliveries came from the 1.8.9 line, which the version-specific migration notes did not name: a form answer taken as consent cost an 18-minute retype, and a role profile was inherited instead of asked) | human |
| H28 | Orchestrators on every provider continue through unlimited compactions when they can verify the objective and phase, authority and gates, active jobs and handles, evidence and findings, and next authorized action. Count compactions for review only. Hand off on human request, a material gap after one targeted reread, repeated loss of decisions or execution state, or demonstrated reasoning failure. Preserve settlement, exclusive transfer and launch permissions. (2026-12-13, human decision to reduce successor startup overhead) | human |
| H29 | For Codex role threads recommend `gpt-6.3-astra` with high reasoning effort for the retained planner and medium for owner and orchestrator. Keep H12 provider assignments, H5 approval and separate worker routes. (2026-12-13) | human |
| H30 | Trial 1.13.0 in both running deliveries. Use one replaceable working brief per retained role, verified original and append-only history, mechanical budget checks (target 100 lines and 12 KB, intervene above 150 lines or 20 KB), documented live-state exceptions, stable delivery-scoped role addresses, action-only event handling and read-only health reporting. Preserve all gates, claims, evidence and jobs. Pilot OPS, Identity and CT-259 execution before broadening. Evaluate for three reviews and adjust or revert components independently. (2026-12-14) | human |
| H31 | Pilot a single provider-independent Linear watcher on Alytiqa. Use a timed T3 gate, durable events, Planner-only notification and recovery across handovers. Observe alongside checkpoints before enabling notifications on verified accuracy. Keep A-team out. Opus 5.5 reviews before deployment. (2026-12-15) | human |
| H32 | Offer sequential, proactive (recommended) or maximum throughput scheduling. Trial proactive in A-team and CT-259 for three reviews. Planner finds independent work, Owner or standalone orchestrator dispatches within scope. Reassess on changes and before waiting, record capacity, blockers and next trigger. Preserve human gates, resource limits, independent review and sole authorship. Carry exclusions through delegation and STOP, check parked profiles and keep advisory reviews non-gating on every provider. (2026-12-16) | human |
| H33 | Carry exact operation and resource limits into each assignment. Enforce advisory-only output at dispatch and intake. Persist Linear scan gaps and failures and reconcile after stale intervals. Replace superseded decisions in the active source before forwarding. Keep parked roles asleep. (Dec 18, F2–F5) | human |
| H34 | In proactive and maximum modes maintain a ready queue, challenge sequencing and seek work outside occupied resources. Dispatch eligible work before waiting. Planner checks coordinator action. Validate decisions and measure unnecessary reminders (target zero) over three reviews per delivery. Preserve H32 boundaries and mandatory stops. (2026-12-20) | human |
| H35 | New Planner, Owner and Orchestrator threads including successors are independent top-level T3 threads. Keep temporary jobs on existing worker routes. Logical overseers coordinate by explicit messages. Migrate existing bindings at authorized handoffs without forced restarts. (2026-12-20) | human |
| H36 | CT-259 uses one stable timer command. Verify the actual schedule destination, active brief and exclusive claim before scanning and waking. Expose binding errors and separate manual and scheduled evidence. Restore notifications only after verified observation. | human |
| H37 | Keep a compact source-linked decision register. Consult it before interpreting rules or reopening questions. Verify successors apply decisions to real cases before release, particularly Planner and Owner. A gated successor needs both verified case acceptance and the human decision, in either order. The verifier sends one actionable case clearance instead of CONTINUE for this path. After compaction check changes and relevant entries. Track conformance on landing receipts and require review coverage or a covering standing exception for follow-ups. | human |
| H38 | Recommend Codex Astra 6.3 High for strong implementation, Sol 6.2 High for routine and Luna Max for basic. Claude uses Opus 5.6 High, Sonnet 5.6 High and Haiku 5.5 respectively. Escalate when repairs exceed assessed capability. Codex ordinary review uses Astra 6.3 High, high-impact, chunk, design and deep consultation use Astra 6.3 XHigh. Keep cost-tiered's cheaper workers and ordinary Sol reviewer, independent adjudication, H5 approvals and existing snapshots. (2026-12-22) | human |
| H39 | Before yielding as last active coordinator with one live dependency, wait once up to 45 seconds for that supervised run when available. Retain H8, H23, ready work and custody checks. A timeout grants nothing. Exclude scheduler IDs before any approval check. Keep delivery identifiers and sibling history outside the distributed plugin. (2026-12-24) | human |
| H40 | After scope changes, require independent clearance of the remaining candidate or a verified, scoped human waiver before commit or draft publication. Keep H13 tied to the settled verdicts and require the consultation answer before repair when due. Severity disputes go back to the reviewer. (2026-12-25) | human |

Defaults chosen by the author where the human did not decide (each is
reversible by one edit and listed so a review can challenge it):

| # | Default | Why |
| --- | --- | --- |
| A1 | Reassess context after compaction. Planner and owner usage thresholds require a real reading. Orchestrators follow H28. | T3 exposes no context reading. Reconciliation gives direct evidence of state loss. |
| A2 | Backstop (scheduled check) only when a role runs unattended for more than a day with no other thread watching. | Claude evidence: backstops are rarely needed and cost turns. |
| A3 | Planner hands off only on the human's yes. | The planner is the human's thread. |
| A4 | Provider-domain work (work about a provider's own tooling) goes to that provider's strongest reviewer first. | Generalizes Claude's Fable-first rule. |
| A5 | Tracker mirror on by default when the repository names a tracker (Claude rule); reconcile before repeating an uncertain tracker write (Codex idea). | Keeps colleagues informed; avoids duplicate writes. |
| A6 | Quota guard kept as the human's rule, per provider, active only where a reading exists; otherwise `quota=?`. | No quota view in T3. |
| A7 | Design-review amendments and the milestone chunk-review gate kept (Claude). | Measured savings; catches cross-phase defects. |
| A8 | Role names `Planner-<key>-g<N>`, `Owner-<key>-g<N>`, `Orchestrator-<plan-key>-g<N>`. Worker and reviewer threads started by any role are named for their job (`Verifier-<plan-key>-<phase>-<n>`, `Consultant-<roadmap-key>-<n>`), never with a role name. | Claude convention; job names from the human after the round-2 smoke test, where `Orchestrator-…-implementer` titles were hard to tell from role threads. |
| A9 | H12 mirrors Claude Opus 5.6 High planner and owner with Astra 6.3 Medium orchestrator, or Astra 6.3 High planner and Medium owner with Opus 5.6 High orchestrator. Bounded planning uses Opus 5.6 High or Astra 6.3 High. UI uses Sonnet 5.6 High or Terra 6.1 Max respectively. Codex Standard unless selected otherwise. | H5, H10, H12, H29 and H38. Keep the approved provider split and allow human overrides. |
| A10 | In a profile with no provider outside the author's (`claude-only`), a same-provider adjudicator may settle a disputed finding on ordinary work; its ruling is degraded like that profile's verdicts, and on high-impact work the human decides. | The profile already labels its verdicts `degraded-independent-verification` (H6) and `tests/check-profiles.py` and `profiles/README.md` implement this; recorded 2026-12-08 after the T2 re-check found rule 11 silent on it. |
| A11 | When the human splits planner and owner across providers (against H12), the planner recommends no consultant and asks the human for those rows. | Codex review of 1.6.0 (Verifier-dw3-1.6.0-1, F3): a recommendation for a split put the consultant on the owner's provider. |
| A12 | The H17 simplicity checks run inside the reviews already in the loop: the phase verifier on its H3 route, the conformance check on its `verifier.chunk_review` route. No separate simplicity job; the only extra job is the optional H18 second opinion. | The lens needs the diff and context the reviewer has already loaded, so a separate job would add a turn and a reload per phase for little gain. Cross-provider independence (H3, H6) matters more than which model looks, and both routes already have it. Neon (Antigravity, Gemini) is not a gating route (its 2026-11-30 replay passed slices with real blockers); after the 1.9.0 trial reviews the human added it as the H18 second opinion beside these checks. Chosen 2026-12-10 when the human asked whether Fable 5.2 or Neon should run the checks. |
| A13 | The H19 records file holds only record lines, blank lines and comment lines starting with `#` in the first column; any other line stops `pl-conformance` with exit 2. A record starts with its prefix in the first column and has exactly its fields. Reasons, corrections and examples go in `#` comments or in the notes, and the script's output is reported with the check's result, never pasted into the file. Name it `conformance-records.txt` beside the notes unless the brief names another path. | Eleven review rounds of 1.10.0 kept finding Markdown forms in the notes (diff lines, task boxes, backtick spans, a colon outside bold, fences in list items, HTML comments) that a parser skipped or misread, each able to hide or clear a blocker and give a false READY. A file with nothing but records, blanks and comments has no Markdown to misread, and anything else fails loudly. Chosen 2026-12-10 as a bare-line rule in the notes; moved to its own file 2026-12-11 with H19. |
| A14 | H27's "any other harness or version" means work coming from another harness or edition (at any version), or a brief with no release pin of this edition; an upgrade within this edition reads only the version notes and their **Re-confirm** items. Reason: asking every carried consent again at each release of this edition would multiply the questions H22 cuts, and those consents were typed under this edition's rules already. | author |
| A16 | Reject unverified re-import over existing brief history. The coordinator supplies current standing decisions with sources and compares them to the resulting snapshot before accepting migration. | Preserve original evidence after head damage and catch stale limits on idle lanes. |
| A15 | Use decimal KB. Keep the approved live path unless pinned or shared. For those cases explicitly bind an adjacent working file and freeze the original. Store byte-exact originals and changes under the role's sole writer. Resolve addresses from current bindings at send time, verify claims and keep T3 ids for actual delivery. | Protect existing references during adoption. T3 controls parent notifications and has no delegated role alias API. |
| A17 | Poll only explicitly registered collaborative issues every two minutes. Persist metadata outside the checkout. Fail closed on unknown binding or incomplete reads and keep checkpoints as fallback. | A skipped gate costs no model turn. A schedule targets a physical thread and must follow verified succession. |
| A18 | Validate a single Parallelism line on 1.15+ briefs against the chosen mode before waiting. Use existing events and audit judgment at review. Older briefs remain readable. | A structural check catches omissions without polling or treating a self-report as proof. |
| A19 | Keep one outstanding coverage interval from the first stale boundary through the latest gap, with a generation counter and checkpoint receipt. Distinguish observed gate failures from intervals without telemetry. | A resumed scan hides an outage unless the obligation survives success. Idle timers must stay quiet. |
| A20 | Check candidate outcomes and idle resource coverage at voluntary waits on 1.16+ briefs via check --parallelism. Allow snapshots of work in progress. | Capture stops and unfinished decisions safely. Receipts still need independent review. |
| A21 | Use explicit startup ACK and verify first-run state. Keep legacy notice rules only for actual delegated edges. H7/H8/H20 follow current assignments for independent roles. | First-run notification is best effort. A root has no parent to wake or stop it. |
| A22 | Read only the registered local scheduled task via SQLite in read-only mode. Fail closed on unavailable or changed schema. Keep checkpoint reads. | The gate receives no destination argument from T3 and schedule tools omit the saved command. |
| A23 | Offer basic Luna → Sol and routine Sol → strong Astra in default. Offer Astra High ↔ Sol High for ordinary Codex review only. Record fallback choices at H5. No fallback from strong to routine or XHigh to ordinary. Pin Sonnet 5.6 High across shipped routes. | Preserve prior effort and same-tier review availability without implicit downgrades. |

## T3 mechanics (the only harness this edition supports)

| Need | T3 mechanism | Notes |
| --- | --- | --- |
| Start a role | `t3_thread_launch`, explicit project, workspaceStrategy, modelSelection and stable clientRequestId | Check returned threadId, root lineage, claim and startup before CONTINUE. |
| Start a delegated worker | `delegate_task` (`mode: async`; `target.projectId`; `target.providerInstanceId`/`model`/`options` from `orchestrator_capabilities`; `isolation: shared` or `worktree`; `title` = canonical name; stable `clientRequestId`) | Retry an unknown outcome with the same `clientRequestId`, never a new one. |
| Hear from a top-level role | `t3_thread_send` to current overseer on every actionable event, regardless of turn origin | Check failures by bound ID. |
| Hear that a delegated child ended a turn | Completion notice: T3 wakes the delegating thread, but only for a child turn that a message started (the launch task, `t3_thread_send`, the human). A turn started by the child's own worker's notice sends none. So a line the launcher must act on from a notice-started turn is sent with `t3_thread_send`; a message-started turn's own notice carries it, and sending as well duplicates it (round-4 smoke test, 2026-12-09). | Proven 2026-12-03 (round-2 smoke test: Orchestrator-B-g1 turns 3 and 5, started by its reviewer's and implementer's notices, never woke the owner). Never poll a delegate. |
| Hear that a child failed | None: a failed run (status `failed`, an `error` item) sent the parent no notice, and the failed thread's queued messages waited for a new message (round-3 smoke test, 2026-12-03). The parent checks with `t3_thread_list` (`statuses: ["failed"]`) per H8. | A `t3_thread_send` to the child starts a new turn and releases its queue. |
| Read a child's result | `task_status` after the notice, or `t3_thread_read` | Reading a result marks it delivered. |
| Continue / message a thread | `t3_thread_send` (`mode: auto`) | Proven to resume a child with its context. Messages from agents show `createdBy: agent` and a `senderThreadId`. |
| Name a thread | `title` at launch; `t3_thread_update` (`rename`) | |
| Own thread id | `orchestrator_capabilities` → `parentThreadId` | The launcher also states the id in `CONTINUE`. |
| Check a thread's model | `t3_thread_configure` (read) | Compare `modelSelection.model` and every option it returns (Codex shows `reasoningEffort`, `serviceTier`) with the approved row; the launch options are the evidence only for fields it omits. |
| Load T3 tools | Claude: ToolSearch `select:mcp__t3-code__<name>`. Codex: its own deferred-tool mechanism, where the names read `mcp__t3_code__<name>`. | Try once before calling a tool absent. |
| Interaction mode | `t3_thread_launch` or `delegate_task` `interactionMode: "default"` for every role, implementer and other writing worker; `"plan"` only for read-only workers | A thread in plan mode cannot write: a role checks its own mode before its first write or launch and asks the human to switch if needed. |
| Find threads | `t3_thread_list`, `t3_thread_read` | |
| Stop a job | `task_cancel` (delegate), `t3_thread_interrupt` (top-level) | |
| Ask the human | The asking thread's own question tool (Claude `AskUserQuestion`), or end the turn with a first-line question | Proven: a delegated child's question reaches the human in that child's thread. A parent sees it (notice, `t3_pending_request`) and never answers it; it passes the H7 `HUMAN NEEDED` pointer up. |
| Backstop | `schedule_task` | Only per A2. |
| Provider catalog | `orchestrator_capabilities` | Replaces `pl-doctor` and every CLI bridge. |
| UI review | `preview_*` tools | Availability inside child threads must be checked at startup. |
| Load a role skill | Read `<plugin root>/skills/<role>/SKILL.md` by absolute path | Works on every provider; doubles as the release pin. |

Removed with the Claude desktop harness: `start_session`, side-session notes,
cards, typed `Launch`, held notes, the send limit, `get_session`,
`set_session_title`, `get_usage`, `wrap_up`, `propose_branch`, Monitor,
`bin/pl-codex`, `pl-agy`, `pl-cursor`, `pl-opencode`, `pl-status`,
`pl-doctor`, and the terminal-CLI fallback.

Known gaps: no context or quota reading (A1, A6); no tool allow-list for a
read-only worker (use `interactionMode: plan` where the provider honours it,
the prompt prohibition, and the orchestrator's before/after `git status`
check); tracker hooks are Claude-only (H31 adds a scheduled gate,
otherwise use checkpoint reads); T3 marks ancestor threads only for a subagent's approval,
not its question (`pendingSubagentRequestsByThread` in t3code, v0.1.9 and
`main` at `9a08ffb`), hence H7. Since 2026-12-08 (the human's report) T3's
agent tree shows every level below the planner, so a deep thread's state is
visible; the H7 line is still needed because nothing marks its question.

## Verifier selection (H3)

1. Record the material author of the candidate: the provider that wrote the
   code (`anthropic`, `openai`, `other`, `human`, `mixed`, `unconfirmed`).
2. Pick the reviewer's provider other than the material author:

   | Author | Ordinary phase | High-impact phase, its repairs, design reviews |
   | --- | --- | --- |
   | Anthropic (Claude) | Codex `gpt-6.3-astra` / high | Codex `gpt-6.3-astra` / xhigh |
   | OpenAI (Codex) | Claude Opus 5.6 / high | Claude Fable 5.2 / high |
   | Other or human | Codex `gpt-6.3-astra` / high | Codex `gpt-6.3-astra` / xhigh |
   | Mixed | the reviewer row of the author with the larger share of the changed lines, so the other provider reviews; `cross-provider` (H6) | same |
   | Unconfirmed | confirm the author first; otherwise the `other` row, labelled `degraded-independent-verification` | same; a degraded PASS never clears high-impact work |

3. The author is the provider of the **model that actually ran** (T3's
   `executedModel`), not the T3 provider instance: Cursor serving
   `claude-opus-5-6` is an Anthropic author. When a fallback worker takes
   over, every provider whose edits remain in the candidate stays an author.
4. Provider-domain work (A4): that provider's strongest reviewer gives a first
   review as input; when that provider also wrote the code, the clearing
   verdict still comes from a reviewer on another provider whenever an
   approved route exists.
5. A disputed finding: first ask the same verifier to clarify, in its own
   thread. If still disputed, one bounded adjudication (also for high-impact
   work and for Fable-raised findings) by `verifier.adjudicator[<raising
   model>]`, which never is the raising model and avoids the code author's
   provider when another is available. Unresolved after that: the human.
6. A re-check of a **changed** candidate (after a repair) is a fresh
   `delegate_task` on the approved route, given the prior findings and the
   repair delta. Only clarification of an unchanged candidate goes to the
   existing reviewer thread.
7. Cross-phase chunk and conformance reviews follow the same author rule: a
   Claude-written range goes to Codex Astra, a Codex-written range to Claude
   Fable, a mixed range by the larger share (H6). No "ordinary strength for small changes" exception; a human-approved
   override is recorded by name.
8. A human-approved cheaper confirmation (`Confirms: sol`) re-checks named
   fixes only; it never alone clears a high-impact phase.
9. Separate candidates may be reviewed in parallel; one candidate has one
   gating reviewer at a time. No dual review; the H18 second opinion on
   simplicity and drift gates nothing and is not one.
10. Mixed authorship takes the row of the author with the larger share of
    the changed lines and is `cross-provider` (H6); unconfirmed authorship is
    confirmed first. A missing required route is a stop, never a silent
    fallback to the ordinary reviewer.
11. The adjudicator is never the raising model and, for single-author work,
    never on the author's provider, except under A10.

## Approvals (H4)

A human approval given in another thread counts when the acting role verifies
it at its source with `t3_thread_read`:

- **Positive human provenance.** Reject a scheduled-task-message marker in
  messageId or itemId (including encoded forms) before considering origin.
  Ambiguous origin requires a verified typed human reply. The item is a `user_message` with
  `createdBy: "user"` and a human-input `creationSource` (for example `web`),
  `visibility: local`, in a workflow thread. `createdBy: "agent"`, `system`,
  missing values, `creationSource: "mcp"`/`provider`/scheduled, and context
  transfers never count. Question-tool answers never count either, in the
  asking thread too: T3 stores them without human provenance (seen in the
  1.1.0 smoke test), and a peer could answer through `t3_pending_request`.
  Approvals and grants are asked as plain questions and need a typed reply;
  question tools stay for choices that grant nothing.
- **Covers what it is used for.** A commit approval covers the exact candidate
  (base commit plus diff id) and "commit only" or "commit and continue". Other
  grants (provider consent, messaging purpose, launch, an autopilot envelope)
  are bound to their own provider, purpose, recipient, assignment or envelope,
  never to a diff that did not exist yet. A bare "yes" counts only with the
  exact question it answers.
- **Not withdrawn.** Before acting on a saved grant, read the later human
  messages in the bound workflow threads; a withdrawal or narrower scope wins.
- **Recorded.** Store the source `threadId` and `itemId` (and the question's
  `itemId` for a bare "yes"). Grants that other roles will rely on are passed
  to them as these receipts in the startup prompt.
- **Commit binding.** The commit approval and the verifier's verdict both bind
  to base commit plus diff id; both are compared with the staged candidate
  before the commit. A HEAD alone never identifies a candidate.

An agent's relay or quotation is a pointer to that source, never evidence by
itself. When provenance cannot be verified, ask the human directly in the
acting thread.

**Refusals.** Classify a refused or failed action first. A permission or
policy denial (the human, the host or the provider said no) stops that action:
no role works around it through another thread, route or provider. Only the
human may then name another route (H23); it runs the same request, unchanged,
under that provider's own policy, and a refusal there stops it too. The named
route grants nothing else: it runs only where every host restriction that
still applies and the existing grants (provider consent among them) allow it;
otherwise the lane asks the human for that grant first. Only an
availability or execution failure (model unavailable, quota, crash) may use an
approved fallback route.

## Codex ideas restated in this edition

Limited confirmations never clear high-impact work alone; reassess after a
compaction before a context-only handoff; hard limits versus working boundaries; keep the human grant beside a
platform refusal; message authority separate from delivery; parallel reviews
of separate candidates; evidence excerpts for reviewers without repository
access; review-packet size limits; consultant output block and reuse of the
same consultant for follow-ups; repository-principle classes (requirement,
approved exception, preference, future target); reconcile before repeating an
uncertain tracker write; record existing evidence instead of planning
redundant work; ask the same verifier to clarify before adjudication;
assisted UI evidence collection (collector plus independent judge); the
`unconfirmed` authorship label; a successor starts its own usage and
compaction counts; adopted-release pin passed by every launcher.
