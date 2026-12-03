# Migration notes

Read this when a role adopts a plugin version newer than the one its own
brief records (the coordinator's brief for a planner), at startup or from a rollout instruction. Read only the versions you
skip. Adopt at a safe checkpoint by reading the new version's SKILL.md by
absolute path; a running role is never restarted to adopt a release.

A new default never overrides a standing ruling or an approved route by
itself. When a note says **Re-confirm**, the coordinator asks the human once at
its next checkpoint (through the planner when one is bound), records the answer
with its source in the brief, and keeps the old route until then. One question
per release, not one per lane.

## 1.8.5

- Changed: when a phase's second full review in a row is blocked with new
  kinds of blocker, repairs stop. The orchestrator first commissions one
  read-only Fable consult on the root cause
  ([root-cause consult](../../implementation-orchestrator/references/delegated-jobs.md#finding-and-repair-scope)).
  A plan or approach change it proposes comes to the planner.
  A project rule that already does this stands as written, including who
  commissions (CT-259's standing practice of 2026-12-01 has the planner
  commission it).
- Applies from the next review round; a running repair finishes first.
- Re-confirm: nothing.

## 1.8.4

- Changed: an owner records minor rulings in its snapshot and messages, not in
  assignment files; a minor ruling gets no commit of its own, an assignment
  revision is committed before adoption (at most one commit per turn), and the
  snapshot is committed with the next revision, launch, handoff or milestone. A
  `blockers=` tally is summed over all rounds. A refused start for a lane in
  another folder asks the human for a typed `Launch <name>`; no card.
- New, opt-in: `Confirms: sol (human, <date>)` in the Standing delivery
  practice. A verified human ruling already given in chat ("Sol for confirms") counts:
  the planner (or the coordinator when no planner is bound) writes the line
  with that ruling's date and source (quote it).
- New, optional: `pl-agy` (Gemini via Antigravity). Not a review route.
- Re-confirm: nothing.

## 1.8.3

- Changed: a design-review blocker with a named fix becomes a design
  amendment in the implementation and phase review prompts; a blocker that
  changes the approach or a shared contract, or has no named fix, still gets
  a second round. Reviews from before 1.8.3 have no `changes approach` marks:
  the orchestrator judges each blocker itself. A repair re-check keeps
  its tier, even when a ruling narrows it. After a compaction with a subagent
  job in flight, one background report-file loop guards against a lost
  completion notice; implementer prompts name a report file from the next
  phase on, so a job started under 1.8.2 has none (use the 45-minute timer). The SKILL.md `Cost:` sentence shows a full example.
- Re-confirm: nothing. A standing ruling that already folds design findings
  into implementation is the same rule. A standing practice of moving repair
  checks from Astra to Sol stops; the coordinator tells the planner once
  (1.8.4 adds the human-only `Confirms: sol` line).

## 1.8.2

- Changed: every `pl-codex` call runs at the Standard tier, whatever the
  Codex config says. Fast and Ultrafast are the human's choice, recorded in
  the brief and passed as `--tier`
  ([speed tier](../../implementation-orchestrator/references/shared-protocol.md#choosing-a-reviewer-or-consultant)).
- Applies once your `pl-codex` is the 1.8.2 one. A session's plugin `bin/`
  is fixed at its start, so a role that adopts 1.8.2 mid-run checks
  `command -v pl-codex` once. If the path is not under the 1.8.2 folder, the
  old wrapper still inherits the Codex config and has no `--tier`. Pass no
  `--tier`, and read `service_tier` in `~/.codex/config.toml` (top level or
  in the active profile) without changing it. If it is anything but `default` or absent, tell the human once
  that this session's Codex reviews run at that tier until a successor or the
  human changes the setting. A successor starts on the new wrapper.
- Re-confirm: nothing. A standing human ruling for a faster tier carries over
  as the brief's `Codex tier:` line.

## 1.8.1

- Changed: planners and owners have no compaction limit; they hand off only
  when one reread cannot close a gap. Backstops are off by default. A weekly
  [quota guard](../../implementation-orchestrator/references/shared-protocol.md#quota-guard)
  (`quota: 95%` by default) pauses at a checkpoint. The tracker writer posts
  the landing comment right after each commit (an owner writer: on reading the
  phase report). Repair re-reviews cover the
  repair diff, and `Cost:` lines carry a `review:` tally.
- Re-confirm: a standing pause rule in the brief becomes `quota:` at its pause
  figure without asking. A running backstop task stays until its
  planner or the human removes it; the planner asks the human once whether to.

## 1.8.0

- Changed: a [tracker mirror](../../implementation-orchestrator/references/shared-protocol.md#tracker-mirror)
  is on by default when the repository names a tracker; "no mirror" opts out.
  The planner owns issue structure, the coordinator writes states and one
  comment per landed commit, and the human keeps assignment and closing.
  Tracker comments are read only in collaborative projects, through a watch
  hook if the repository has one, else by the tracker writer at phase start
  and the planner at direction reviews.
- Re-confirm: a delivery with a standing tracker ruling keeps it; the planner
  restates it as the `Tracker:` line without asking. A delivery whose
  repository names a tracker but has no ruling gets the one-line mirror question
  at the planner's next checkpoint (on unless the human answers "no mirror"),
  not a silent start.

## 1.7.1

- Changed: an implementer above the assessed tier needs an `Upgrade: <reason>`
  ([phase capability](../../implementation-orchestrator/references/phase-capability.md)),
  and repairs keep the original tier. Jobs and verdicts name the brief revision
  and candidate they used ([agent prompts](../../implementation-orchestrator/references/agent-prompts.md)).
  A costly repeat gets one `Repeat:` line in the brief
  ([efficiency review](../../implementation-orchestrator/references/shared-protocol.md#efficiency-review)).
  Minor planner rulings are batched into notes instead of their own commits
  ([retained planning](retained-planning.md)).
- Applies from the next phase brief; running jobs keep their records.
- Re-confirm: nothing.

## 1.7.0

- Changed: one review per phase. The standard reviewer is Codex `gpt-6.2-sol`
  (about $0.50 a review); `gpt-6.2-astra` (about $3) reviews high-impact work,
  its repairs and consequential design reviews. Dual review is gone, blockers
  carry `Reach:`, and a Fable chunk review gates milestones.
- Re-confirm: a standing ruling that sends every final diff to Astra stays in
  force. Ask the human whether to keep it or move ordinary phases to Sol, giving
  the cost gap of about 6x per review. Dual review is not kept
  ([no dual review](../../implementation-orchestrator/references/shared-protocol.md)).
