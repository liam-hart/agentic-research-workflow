---
name: low-effort
description: "Surface open items that need little thinking across the researcher's task sources, as a short ranked list they can knock out in a spare moment or a low-energy stretch, then offer to do the agent-doable ones, and say when the list is cleared so they can move up to medium-effort. Use when the researcher asks for low-effort work, quick wins, low-hanging fruit, easy tasks, something small to do, or mindless work for when they are tired. Do not use to rank the whole day (plan-my-day), for one-sitting tasks that need some thought (medium-effort), to pick or start demanding work (high-effort), to process the needs-triage queue (triage), or to run autonomous workload cards (autonomous-work)."
---

# Low Effort

Bottom rung of the effort ladder: `low-effort` → `medium-effort` → `high-effort`. Answer "what can I do without thinking hard?" with a short list ordered by ease. `plan-my-day` ranks by strategy and treats size as a tiebreaker; this skill inverts that. Ease decides what appears and in what order, and strategy never promotes a hard item onto the list. Items with a small judgment inside go to `medium-effort`; demanding focus-block work goes to `high-effort`.

Two modes share one rule: nothing on the list needs a decision or judgment.

- **Quick (default):** short, one-step items for a spare moment.
- **Long:** mindless but lengthy work for a low-energy stretch: checking a batch of BibTeX keys, renaming files to a stated convention, repetitive cleanup with a clear spec. The agent does the repetition and the researcher approves the result.

Invocation: `/low-effort` (quick list), `/low-effort long` (long mode), `/low-effort agent` (only items an agent can finish without the researcher), `/low-effort you` (only items needing the researcher personally), `/low-effort <N>` (cap at N items; default 6). Arguments combine (`/low-effort long agent 3`).

## Workflow

1. **Gather, read-only.** Record the repository's git status first. Read these sources, using whatever the project provides:
   - Open checkboxes from your task notes, boards, or issue tracker. If you have a script that lists every open task (for example `operations/scripts/aggregate-upcoming-tasks.py`), page through it until its end marker, and never present a list built from a partial read. Most tasks are undated and carry no size tag, so judge each from its text. Treat flags such as on-hold, future start date, or needs-triage as signals to check against the source line, not automatic drops.
   - The triage queue, if the project keeps one.
   - Leftovers in the last two daily notes: unresolved non-checkbox bullets only.
   - Unsent drafts in the message inbox (for example `inbox/messages/`).
   - Next steps in the newest handoff, and small unblocked autonomous-work cards.
   - Do not scan the whole workspace. Re-capture git status afterwards and stop if tracked state changed.
2. **Filter.** Keep an item only if all hold; drop (do not demote) the rest:
   - One observable done-state (send this, tick this, reply yes, fix this line, every key checked).
   - No open decision, scientific judgment, or priority call inside it. A done-state that is itself a decision ("decide whether to keep X", "pick one") belongs to `medium-effort`.
   - Not blocked on another person, a pending gate, or a future start date.
   - Not a subtask that waits on an earlier unchecked sibling under the same parent; read the siblings around it.
   - Not already done per a recent handoff.
   - Not a study-operations acceptance criterion (a checklist of evidence to observe on the rig), if the project keeps those.
   - **Quick mode only:** one step, and not a workspace-wide audit, a migration, or anything that fans out across many notes.
   - **Long mode only:** the work is repetitive under a rule already stated in the task or its source note. A batch with no stated rule needs a decision first, so drop it. Workspace-wide migrations and mass passes stay out: they need the researcher's structural approval before they are low-effort.
3. **Judge ease.** Read a quick or short size tag as a signal for quick mode and a day-sized tag as a possible long-mode candidate, never as proof; judge untagged items from the task text. Do not display sizes or time estimates.
4. **Rank.** Easiest and least ambiguous first. Among equally easy items: overdue or due within days first, then by task priority, then oldest. Anything that needs thought is dropped, not placed last.
5. **Tag each item** with who does it: **You** (a send, call, errand, or anything needing the researcher's accounts or judgment), **Agent** (an agent can finish it in this session within normal write rules), or **Either**.
6. **Present** a numbered list of at most N items. Each line: the item, its done-state in a few words, the tag, and a link to the source note. End with "Pick a number." Do not re-scan or offer a fresh list until the researcher has picked, skipped, or declined this one.

## After a pick

- **Agent / Either item:** do it under the normal write rules, report the evidence, then ask whether to tick it. Tick only on the researcher's yes, using `- [x] task text ✓ Done YYYY-MM-DD — reason`. Resolve non-checkbox bullets with strikethrough and "Done"; never turn a daily-note bullet into a checkbox.
- **Long-mode item:** show the rule and the first few results before running the rest, so the researcher approves the pattern rather than every item. Stop and ask if an item does not fit the rule.
- **You item:** offer to prepare what helps (a draft in the message inbox, the exact link or file) and stop.
- Never send email or messages, write calendar events, or export to shared drives; those keep their own authorization gates.

## When the list runs out

Track the items presented in this session. When every one has been done, skipped, or declined, re-gather once and filter again before claiming anything:

- **Nothing new passes:** say "All low-effort items are done," list any skipped items by name, and offer clickable choices: move up to `medium-effort` (recommended), switch modes (quick ↔ long) if the other mode has not been checked, or stop.
- **New items pass:** present them as a fresh list.

If nothing passes on the first gather, use the same message and choices. Do not pad the list.

## Boundaries

- Read-only until a pick. This skill never creates tasks, assigns priority or due dates, or routes tasks; that belongs to `triage`.
- Surface a stale or contradictory item you notice, but do not fix it unasked.

## Verification

- The gather read every page of the task list through its end marker.
- Every listed item traces to a source note and is not marked done in a recent handoff.
- The git-status captures match before and after gathering.
- No item shows a time or size estimate.
- Long mode: every listed item names its repetition rule.
- An "all done" claim follows a fresh re-gather and offers `medium-effort`.
