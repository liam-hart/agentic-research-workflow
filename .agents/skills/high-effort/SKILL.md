---
name: high-effort
description: "Pick one demanding, high-value open task for a focus block and prepare it so the researcher starts working instead of setting up; in stuck mode, break an avoided task down to a five-minute first step and a drafted scaffold. Use when the researcher asks for high-effort or deep work, has a focus block, asks for something hard to work on, or says they are avoiding, procrastinating on, or stuck starting a task. Do not use to rank the whole day (plan-my-day), for small or mindless items (low-effort), for one-sitting tasks that need only some thought (medium-effort), or to run agent-executable work unattended (autonomous-work)."
---

# High Effort

Top rung of the effort ladder: `low-effort` → `medium-effort` → `high-effort`. Two questions, one skill:

- **Block (default):** "I have a focus block; what is the one thing worth it, and how do I start?"
- **Stuck:** "I keep avoiding X; how do I start it?"

`low-effort` drops anything that needs thought, and `medium-effort` keeps work that one sitting can finish; this skill surfaces only the demanding work that needs a protected block. `plan-my-day` ranks the whole day; this skill zooms into one session on one task. Requests for "deep work" route here.

Invocation: `/high-effort` (block mode), `/high-effort <project>` (limit candidates to one project), `/high-effort stuck` (find avoided tasks), `/high-effort stuck <task or note>` (start the task the researcher names).

## Block mode

1. **Gather, read-only.** Record the repository's git status first.
   - Active gates and dated pressure in your project state file (for example `operations/STATE.md`).
   - Open checkboxes from your task notes, boards, or inbox. If you have a script that lists every open task (for example `operations/scripts/aggregate-upcoming-tasks.py`), page through it until its end marker, and never present a list built from a partial read. Most tasks are undated and carry no size tag, so judge each from its text. Treat on-hold, future-start, and needs-triage flags as signals to check against the source line, not automatic drops.
   - Next steps in the newest handoff and the last two daily notes.
   - Do not scan the whole workspace. Re-capture git status afterwards and stop if tracked state changed.
2. **Filter.** Keep an item only if all hold:
   - It needs the researcher's own thinking: drafting an argument, designing an analysis, debugging, building, reading closely. Anything an agent can finish unattended belongs to `autonomous-work`.
   - It advances a gate, deadline, or dependency named in the state file, the project authority, or the roadmap.
   - It is unblocked: no pending person, gate, missing input, or future start date.
   - Not a subtask that waits on an earlier unchecked sibling under the same parent; read the siblings around it.
   - It is not already done per a recent handoff, and not a study-operations acceptance criterion.
3. **Rank.** Lowest effort and least ambiguous first among the candidates that pass the filter. Among equally approachable items: by what the task unblocks on the critical path to a dated gate, then task priority, then momentum (touched in the latest handoff or daily notes, so context is warm). No scoring formula and no time estimates.
4. **Present** at most three candidates, one line each: the task, the gate it moves, and a link to the source note. End with "Pick a number." Do not re-scan until the researcher has picked or declined.

### Prepare the picked task (the flight deck)

Gather, read-only, and present in chat:

- **Where it stands:** the last decision or progress note on this task, with its source link.
- **What to open:** the exact files, notes, scripts, or repository paths, linked.
- **Next concrete step:** one physical action that starts the work, small enough to begin in five minutes (see [first step](references/first-step.md)).
- **Start plan:** an if–then line naming the cue and the action ("When I open `discussion.tex`, I write one sentence on what Figure 2 shows").
- **Open questions:** anything unresolved that the block may hit, so the researcher decides it, not the agent.

Then step back. Do not start time boxes, timers, or estimates.

### Close the block

When the researcher says the block is done, propose one progress line for the task's source note: what moved and the next step. Write it only on their yes, under the normal write rules for that note. Tick a checkbox only if they say the task is finished, using `- [x] task text ✓ Done YYYY-MM-DD — reason`.

Then offer the next move as clickable choices: another block (re-scan), step down to `medium-effort` for a lighter stretch, or stop.

## Stuck mode

1. **Find the task.** If the researcher names one, use it. Otherwise list at most three avoided candidates from the same sources as block mode: high-priority items that are overdue, carry a creation date three or more weeks old, or recur in recent handoffs or daily notes without progress. Avoided tasks are often vague, so do not apply block mode's "unblocked" filter until the first step is found; a real blocker then becomes the first step ("ask a collaborator for X").
2. **Find the first step.** Apply [first step](references/first-step.md): name the smallest physical action, the cue for it, and what makes the task aversive (vague, large, unpleasant, or waiting on a decision). If the obstacle is an open decision, say so and offer the `collaborate` skill instead of a scaffold.
3. **Draft a scaffold** so the researcher starts by editing rather than from a blank page: an outline, a stub function and test, the opening lines of a section, a list of the figures to discuss. Place drafts only where the normal write rules allow (your plans folder, your message-draft inbox); otherwise show the scaffold in chat. Manuscript prose still goes through `academic-writing` or `hierarchical-draft`.
4. **Hand over** with one line: the cue, the five-minute action, and permission to stop after five minutes.

## Boundaries

- Read-only until a pick, apart from a stuck-mode scaffold in an allowed location.
- Never creates tasks, assigns priority or due dates, or routes tasks; that belongs to `triage`.
- Never sends messages, writes calendar events, or exports; those keep their own gates.
- The agent prepares and scaffolds; it does not do the thinking the task exists for. Scientific interpretation and design choices stay with the researcher.
- If nothing passes the filter, say so and offer clickable choices: step down to `medium-effort`, `plan-my-day`, or stop. Do not pad the list.

## Verification

- The gather read every page of the task list through its end marker.
- Every candidate traces to a source note and names the gate it moves.
- The flight deck's links resolve and its "where it stands" line cites a source.
- The git-status captures match before and after gathering; the only writes are ones the researcher approved or a scaffold in an allowed location.
- No time estimates appear.
