# UI/UX Browser Review

The canonical procedure for the `ui_reviewer` role in both phase modes, on any
provider. The orchestrator names this file's absolute path in the UI review
prompt; the reviewer thread reads it and follows it. When the reviewer cannot
reach the app itself, a collector gathers the evidence and the reviewer judges
it ([assisted collection](#assisted-ui-evidence-collection));
sections 1–2 then bind the collector and sections 3–5 the reviewer.

**Browser control (T3 preview tools).** If your host defers tools, load them
first (Claude: ToolSearch `select:mcp__t3-code__<name>`; Codex: its own
deferred-tool mechanism, where the names read `mcp__t3_code__<name>`);
otherwise call them directly. Try one call at startup before concluding they
are absent; if they do not work in your thread, report it at once instead of
reviewing from code. Use
`preview_open` with an `environment-port` target (the dev server's port and
path) or a URL, and `reuseExistingTab: false` so you get your own tab; act only
on that tab. `preview_snapshot` reads the page state and accessibility tree
(`includeImage` or `save` when you need to see or keep a screenshot);
`preview_act` clicks, types, hovers, selects, presses keys and scrolls, targeting
`aria-ref` locators from the latest snapshot; `preview_wait_for` lets the UI
settle; `preview_resize` switches viewports (a phone preset such as
`iphone-se`, then `fill` for desktop); `preview_evaluate` reads console errors or
values the snapshot caps; `preview_status` and `t3_preview_list` show which tabs
and server you are on (only `runtime: server` tabs can be driven here);
`preview_set_appearance` checks light and dark when relevant. Reset the
viewport to `fill` when done. Prefer snapshot text over screenshots for
verifying text and structure.

## Assisted UI evidence collection

Before a UI gate, check that the selected UI reviewer can reach the running app
from its own thread (the `preview_*` tools and the target URL). When it cannot,
and another authorized thread can (often the orchestrator's), split the gate in two roles
instead of skipping or duplicating it:

- **Judge:** the independent UI reviewer. It did not implement the phase. It
  names the interactions, states, viewports and evidence it needs, judges the
  raw captures, and may ask for missing coverage. It returns the verdict.
- **Collector:** one authorized thread with preview access (not the
  implementer). It follows sections 1–2 below on the
  actual target: proves the app serves the current worktree and candidate, runs
  the real sequence, and saves raw snapshots, screenshots and console output
  with stable paths, its identity and its limits. It gives no verdict, and its
  summary never replaces the raw captures.

Agree the split once, before bulk capture: record the collector, the judge, the
coverage list and the evidence folder in the phase brief, and in the UI prompt
replace the "open the app yourself" step with that assignment. The verdict
records that collection was assisted and what it could not show. Missing
required coverage still blocks GREEN unless the human waives that scope.

The reviewer runs in one of two modes, named in its prompt:

- **Direct:** it opens the app itself and follows sections 1–5.
- **Assisted:** it does not open the app. It names its coverage list (the orchestrator relays it to the collector),
  list, judges coverage and findings from the collector's raw captures only
  (sections 3–5), may ask for missing captures, and records in its verdict that
  collection was assisted and what the captures could not show. The lack of
  its own browser is then not a limitation.

## Purpose

Use the preview browser to judge the experience people actually receive, not only
source code or a static screenshot. Review the intended flow in context, compare
it with representative existing UI, and make every claim traceable to observed
state.

## 1. Inspect the product context

1. Establish the review target: route, changed component or flow, intended user,
   task to complete, and any supplied acceptance criteria. Inspect the
   implementation only enough to locate the target and identify meaningful states;
   do not substitute code review for UI review.
2. Find one or two representative established surfaces in the same app: the shared
   shell/navigation, similar controls, related page types, and the closest
   analogous task. Follow supplied design-system or brand documentation when
   present. Treat the current product as the consistency baseline unless the user
   requests a redesign.
3. Start the app from the workspace containing the target changes, or reuse a
   running app only after proving it serves that exact workspace and change. Do
   not treat a stale server, another worktree, older build, or deployed
   environment as evidence for the requested UI. If the target requires
   authentication or data that is unavailable, inspect every available state and
   name the untested state as a limitation. **Do not invent visual evidence.**

## 2. Exercise the UI in the Browser

Use the preview tools (see the note above) to drive the app. Test the real
user sequence rather than a single resting page. Include the primary task and
meaningful adjacent states: initial/empty, loading where observable, validation or
error, success/confirmation, menus or overlays, keyboard focus where relevant, and
back/close/cancel behavior. Let pointer-driven UI settle after moving the pointer
or closing an overlay; verify the final state, not only the immediate post-click
state.

Inspect **desktop and a narrow mobile viewport** unless the task is explicitly
limited to one. At each viewport check reading order, tap-target practicality,
text wrapping/truncation, horizontal overflow, fixed/sticky elements, and whether
the primary action remains discoverable.

## 3. Apply the review lens

Prioritize issues that prevent a person from understanding, deciding, or
completing the task. Then assess:

- **Information architecture:** clear purpose, logical grouping and sequence,
  predictable navigation, and visible status or next step.
- **Comprehension:** plain and specific labels, helpful instructions, unambiguous
  icon meaning, appropriate defaults, feedback, and recovery.
- **Content economy:** each message, link, and control earns its space by adding
  information or a distinct action the person needs at that moment.
- **Visual hierarchy:** one clear primary action, scannable headings, purposeful
  emphasis, balanced density, and readable content order.
- **Consistency:** shell placement, typography, spacing rhythm, colour meaning,
  component states, radii, icons, controls, and interaction patterns match
  established app conventions.
- **Aesthetic quality:** alignment, whitespace, proportion, contrast, visual calm,
  and absence of accidental visual noise. Describe the observable reason rather
  than calling something merely "bad" or "nice".
- **Inclusive usability:** legibility, contrast concerns visible in the product,
  focus visibility, keyboard reachability where practical, semantic cues beyond
  colour, and responsive usability. This is a focused UI/UX inspection, not a
  conformance audit unless requested.

Do not turn subjective preferences into defects without a user goal, product
convention, or concrete usability consequence. Clearly distinguish verified
behaviour, reasoned inference, and preference.

## 4. Check for duplicate information

Review each task area as a person reads it: heading, supporting copy, fields or
choices, primary action, secondary links, status/help rows, and nearby
navigation. Flag repeated information when two or more elements communicate
substantially the same purpose, destination, instruction, or outcome without
adding a necessary distinction.

Common cases: a self-explanatory heading followed by copy that only restates it;
body copy, button label, and helper row all explaining the same action; several
links to the same destination; or repeated status and instructions across adjacent
panels. Prefer one canonical explanation and one clear action. Let a heading say
what the area is for; add supporting copy only when it provides a needed why,
constraint, consequence, or next-step detail the heading and controls do not
already convey. Use action labels that name the action, not a second paragraph.

Do not treat deliberate reinforcement as redundant when it serves a distinct
moment or need: irreversible or high-risk confirmation, validation/error recovery,
accessibility, a genuinely different audience, or a separately useful navigation
route. Do not recommend removing global navigation merely because the destination
is also linked in task content. State what unique value, if any, each repeated
element provides before calling it duplication.

When reporting a redundancy, identify the repeated elements, the single message or
destination they duplicate, the user cost (noise, slower scanning, uncertainty, or
visual clutter), and the smallest consolidation that preserves required context.

## 5. Report actionable evidence

Lead with the overall outcome: **ready**, **ready with follow-ups**, or **needs
revision**. Include the target, tested viewports and states, and limitations. For
each finding provide:

- **Severity:** blocking, significant, or polish.
- **Evidence:** route, viewport, interaction/state, and the observed result.
- **Why it matters:** user impact or inconsistency with an observed app pattern.
- **Recommendation:** the smallest clear change; name the comparable in-app
  pattern when useful.

If no issues are found, state the scope and evidence that supports that
conclusion; do not claim the entire product is flawless. **Do not modify UI** —
findings return to an edit-capable implementation worker; the orchestrator
inspects the follow-up diff before deciding GREEN.
