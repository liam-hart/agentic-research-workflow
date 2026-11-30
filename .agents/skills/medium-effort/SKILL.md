---
name: medium-effort
description: "Surface open tasks that one sitting can finish but that need some thought (a small judgment call, a drafted reply, a bounded fix or revision), as a short ranked list, then help with the pick. Use when the researcher asks for medium-effort work, something that needs a bit of thought but not a focus block, or wants to move up after the low-effort list is cleared. Do not use to rank the whole day (plan-my-day), for mindless items (low-effort), for demanding focus-block work or avoided tasks (high-effort), to process the needs-triage queue (triage), or to run autonomous workload cards (autonomous-work)."
---

# Medium Effort

Middle rung of the effort ladder: `low-effort` → `medium-effort` → `high-effort`. Answers "what can I finish in one sitting with some thought?" `low-effort` drops anything with a judgment inside it; this skill keeps those items as long as the judgment is small and bounded. `high-effort` takes work that needs a protected focus block or a critical-path push; this skill drops it.

Invocation: `/medium-effort` (list), `/medium-effort <project>` (limit to one project), `/medium-effort agent` (only items an agent can finish, with the researcher approving the result), `/medium-effort you` (only items needing the researcher personally), `/medium-effort <N>` (cap at N items; default 5). Arguments combine.

## Workflow

1. **Gather, read-only.** Use the same sources as `low-effort` (your task notes, boards, or inbox; the triage queue; leftovers in the last two daily notes; unsent drafts; the newest handoff). Record the repository's git status first. If you have a script that lists every open task (for example `operations/scripts/aggregate-upcoming-tasks.py`), page through it until its end marker, and never present a list built from a partial read. Most tasks are undated and carry no size tag, so judge each from its text. Treat on-hold, future-start, and needs-triage flags as signals to check against the source line, not automatic drops. Do not scan the whole workspace. Re-capture git status afterwards and stop if tracked state changed.
2. **Filter.** Keep an item only if all hold; drop (do not demote) the rest:
   - One sitting can finish it, with one observable done-state (reply sent with the decision, script fixed and tests pass, section revised, note reviewed).
   - It contains at most one small, bounded judgment that the researcher can make with the material at hand: choosing between stated options, wording a reply, deciding how to fix a known bug. Open scientific interpretation, study design, or architecture belongs to `high-effort` or `collaborate`.
   - It is not mindless. An item that passes the `low-effort` filter belongs there.
   - It is not blocked on another person, a pending gate, missing input, or a future start date.
   - Not a subtask that waits on an earlier unchecked sibling under the same parent; read the siblings around it.
   - It is not already done per a recent handoff, and not a study-operations acceptance criterion.
   - It is not a workspace-wide audit, migration, or mass pass.
3. **Judge effort.** Read a short size tag as a signal and a day-sized or multi-day tag as a sign it belongs to `high-effort`, never as proof; judge untagged items from the task text. Do not display sizes or time estimates.
4. **Rank.** Lowest effort and least ambiguous first. Among equally easy items: overdue or due within days first, then by task priority, then momentum (touched in the latest handoff or daily notes), then oldest.
5. **Tag each item** with who does it: **You**, **Agent** (an agent can draft or do it and the researcher approves), or **Either**. Name the judgment inside each item in a few words ("pick the date", "choose the fix").
6. **Present** a numbered list of at most N items. Each line: the item, its done-state, the judgment it needs, the tag, and a link to the source note. End with "Pick a number." Do not re-scan until the researcher has picked, skipped, or declined this one.

## After a pick

- **Agent / Either item:** bring the judgment to the researcher first, as a clickable choice when the options are known. Then do the work under the normal write rules, report the evidence, and ask whether to tick it. Tick only on the researcher's yes, using `- [x] task text ✓ Done YYYY-MM-DD — reason`; resolve non-checkbox bullets with strikethrough and "Done".
- **You item:** gather what helps (the source thread, the relevant note, a draft in the message inbox) and stop.
- Never send email or messages, write calendar events, or export to shared drives; those keep their own authorization gates.

## When the list runs out

Track the items presented in this session. When every one has been done, skipped, or declined, re-gather once and filter again before claiming anything:

- **Nothing new passes:** say "No medium-effort items left," list any skipped items by name, and offer clickable choices: move up to `high-effort`, step down to `low-effort`, or stop.
- **New items pass:** present them as a fresh list.

If nothing passes on the first gather, use the same message and choices.

## Boundaries

- Read-only until a pick. This skill never creates tasks, assigns priority or due dates, or routes tasks; that belongs to `triage`.
- The judgment inside each item stays with the researcher. The agent lays out the options and does not pick for them.
- Surface a stale or contradictory item you notice, but do not fix it unasked.

## Verification

- The gather read every page of the task list through its end marker.
- Every listed item traces to a source note and is not marked done in a recent handoff.
- Every item names its one judgment; none would pass the `low-effort` filter.
- The git-status captures match before and after gathering.
- No item shows a time or size estimate.
- A "none left" claim follows a fresh re-gather.
