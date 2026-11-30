---
name: workflow-audit
description: Audit and revise how the researcher runs agents across sessions (the standing roles, how they coordinate, and which harness features could change that), then put each proposed change to them as a decision and write the accepted ones where they belong. Use when the researcher asks whether their agent workflow is right, or whether a new harness feature should replace part of it. Do not use to audit a repo against its own rules (audit), find code improvements (improve), explain one past choice (explain-why), or regenerate published workflow pages (workflow-overview).
---

# Workflow Audit

The researcher runs several long-lived agent sessions in parallel, each in a role (a merge steward, an autonomous-work runner, a reviewer, and so on), and asks from time to time whether the setup is still right. The outcome is a short list of changes they have accepted or rejected, each written into the file that owns it. Keeping the current setup is a valid result.

## Sources

Read live state before memory, and label anything taken from memory.

- **Roles now:** each harness's own listing of running sessions and peers, its session files, scheduled or looping jobs, and any lock files the repos use to serialize a shared resource.
- **Role rules:** the skills that define each role (`pr-steward`, `autonomous-work`, `orchestrate`, `companion-chat`), the delegation rule (`.agents/rules/delegation.md`), and per repo its `AGENTS.md` and hook configuration.
- **Lessons and friction:** the agent's saved feedback or memory entries, recent session transcripts where the harness keeps them, and the last week of handoffs. Look for repeated traps, races, idle waits, permission bottlenecks, and token or quota cost.
- **The harnesses themselves:** each tool's version, then its current documentation or changelog. Describe a feature from the docs, never from memory.

## Workflow

1. **Scope.** Either the whole setup, or one question such as "should feature X replace role Y?". Say which.
2. **Map the current setup** as a short table: role, working tree, loop cadence, how it coordinates, and what it may merge or push.
3. **List friction with evidence.** Cite the memory entry, handoff, or message behind each item. Drop any item you cannot cite. Include the altitude question (`.agents/rules/ambition.md`): what the researcher still does by hand, or would hold a meeting about, that a durable workflow could absorb.
4. **Check candidate features against the constraints.** For each, give what it does and its documented limits, then test it against what the roles need: resuming across sessions, a single writer for any shared resource, the task board as the only task list, and each role keeping its own permissions and working tree. Mark what the docs do not cover as unverified.
5. **Propose at most five changes.** Each gives the problem, the evidence, the change, its cost or risk, and how to reverse it.
6. **Decide with the researcher** through the `collaborate` skill, one decision card per change, using clickable choices.
7. **Write back.**
   - Put each accepted change in its owner: a skill, an `AGENTS.md` (by pull request where the repo requires one), a hook configuration, harness settings, or a memory or guidance entry.
   - Record a rejected or deferred change as a dated memory line that says what would reopen it, so the next audit does not ask again.

## Boundaries

- Read-only until the researcher accepts a change. Enabling an experimental feature, changing settings, adding or editing a skill, and editing an `AGENTS.md` each need their explicit OK.
- Do not message, stop, or reconfigure another live session without asking: a message costs that session a turn and can interrupt its work.
- Do not take a lock or run a command that another role relies on exclusively.
