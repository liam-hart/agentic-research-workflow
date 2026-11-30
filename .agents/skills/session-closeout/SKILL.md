---
name: session-closeout
description: Reconcile evidence-backed completion in a research vault and its companion projects, including canonical authorities, validation, one handoff with a verified walkthrough and sign-off, and remaining gates. Use when substantive work ends or the user explicitly requests closeout or a session walkthrough; do not use it to start or plan work.
---

# Session Closeout

Treat closeout as evidence-backed reconciliation, not a declaration that work is done. Follow the live project `AGENTS.md`.

## Reconcile once

1. Fix this session's handoff first. Get the stamp from `date '+%Y-%m-%d-%H%M'`. Append to the handoff your session's work belongs to, or start a new file. Never estimate the stamp: one later than the clock makes the file sort as the latest handoff until that time arrives. A handoff several sessions touched carries one signed walkthrough section per session, and the newest sign-off is the final non-empty line (the shipped `handoff-signoff` rule).
2. Inspect `git status --short`, the focused diff, the active handoff, and the canonical project or area authority for each changed claim, task, decision, or status.
3. Make the smallest supported authority update. Leave external or unverified work open. Do not use an aggregate dashboard as the task-status source.
4. Update the roadmap only when a cross-project priority, gate, dependency, deadline, or completion state changed.
5. Update policy or routine references only when the session changed their governed behavior.
6. Reconcile affected autonomous workload cards by revision check, recording actual delivery and remaining human gates. Refresh the registered project receipt even when eligibility is unchanged; it records checked task/input/contract fingerprints and the reason for no change. The workload receipt gate reports missed coverage; it never repairs tasks or promotes readiness.
7. Learning edge. If the session produced a lesson the researcher accepted (a correction, a confirmed approach, or an incident's root cause), say where it should stand: a rule, the owning skill or reference, or harness memory. Prefer a cross-harness rule or skill over harness-local memory when the lesson applies across clients. In an interactive session, write a memory directly; an unattended run records the proposed lesson in its handoff and writes nothing. A rule, skill, or reference edit is a governance edit and waits for the researcher's approval. Record the change or the proposal in the handoff. No lesson, no line.
8. Write the handoff's `## Walkthrough & Verification` section and verified sign-off (next section). A request for only a walkthrough still gets this one closeout, not a second reconciliation.

Do not infer completion, invent tasks, choose priority or dates, edit guarded daily-note surfaces, or change external workspaces without authority.

## Walkthrough and sign-off

The evidence section of the handoff. Every CLI harness writes it into the active session handoff, or into a standalone closeout file when the user asked for one. A harness that keeps its own user-facing artifact folder may add a copy there, with a short chat summary linking both. In vault notes link vault files as wikilinks and outside files by path; chat replies use clickable links.

```markdown
## Walkthrough & Verification

### Executive Summary
Two or three sentences: what was requested and what was accomplished.

### Changes Made
Every created, modified, or deleted file, linked, with a brief rationale.

### Verification & Testing
The exact commands and the result that matters (exit code, counts). Manual steps, when a command could not show it.

### Next Steps & Handoff
Review gates, follow-up actions, and next-session prerequisites.

Sign-off: <Model Name> (effort: <level>)
```

The shipped `handoff-signoff` rule owns the model-name vocabulary and the effort values. Read both from live session metadata, never from a UI label, a previous session, or how the work felt. In Claude Code read the effort from the `/effort` output in this conversation or the status bar; a saved settings default is not the live value. When neither is visible, write `unknown` and do not fall back to the default. If an existing sign-off is wrong, correct it explicitly rather than repeating the guess. Each session signs its own section.

## Work in other repositories

Handoffs live in this project's `operations/handoffs/`, whichever repository the work touched. The other repository's own `AGENTS.md` names its closeout evidence (for example an issue or pull request with the commit, verification, and remaining gates); use it in addition to the handoff, and run that repository's own checks. Where the other repository has no `AGENTS.md`, record its commit and worktree state in the handoff. This project's validator does not see the other repository's diff; still run it when the session also changed files here.

## Verification

Run task-specific checks, then the live closeout checks under the project's locked interpreter (so optional dependencies such as a YAML parser are present), passing this session's handoff:

```bash
.venv/bin/python3 operations/scripts/validate-agent-closeout.py --phase session --handoff operations/handoffs/<this-session>.md
git diff --check
```

Without `--handoff` a validator picks the newest file, which is another session's whenever sessions overlap. The handoff must exist in that directory. It selects the receipt and never narrows the changed-file checks.

A closeout validator of this shape can do the following; check what yours does:

- **Write-set ledger.** Hooks on session start and after each write record the session's baseline and the exact edited paths with post-write hashes (paths and hashes only, never contents). The validator checks only that set, summarizes ambient dirt from other sessions as one note, fails if a file in the set changed externally after this session wrote it (waived per path when the owner edited it on purpose), and prints exact `git add` and `git commit --only` pathspecs. For files written through shell scripts, merge them in explicitly (`--files <path>...`). With no ledger (headless runs), pass `--files` or `--base <ref>`.
- **Scope.** Without a ledger it scopes to the working tree and falls back to `HEAD`'s commit when the tree is clean, so a post-commit closeout cannot pass vacuously. It prints the scope it used, and a PASS over zero paths is not evidence. In that unscoped mode, a changed project file that another recent handoff (say, from the last seven days) accounts for is a NOTE; one that no recent handoff mentions fails.
- **Inline gates.** The handoff's sign-off line against the rule above, a stamp later than the clock, the walkthrough heading, newly broken wikilinks in changed Markdown (and backlinks when a note moved into an archive), affected decks, autonomous-workload receipts, and hook-config portability.
- **Governance gate.** A non-test edit to scripts, or to a governance file (instructions, hook config, skills, rules), fails unless the instructions file changed in the same pass or the handoff carries a line `AGENTS.md exemption: <reason>` (a real reason, not a placeholder). Test-only edits do not trip it. Every governance change must also be named in the active handoff.

Use `--phase release` only when release readiness is in scope. Report implementation success separately from dirty, unpushed, external, or approval-gated state.

## Boundaries

Commit under the project commit policy (here: verified changes at the end of a completed pass), stage explicit files with `git add <file>...` and commit them with `git commit --only <file>... -m <msg>`. A shared-worktree guard may refuse a plain `git commit`, `-a`, `--amend`, and bulk `git add`; never route around it. Push, send, release, upload, or guarded external edits each require separate authorization. If no content changed, do not manufacture a handoff or commit.
