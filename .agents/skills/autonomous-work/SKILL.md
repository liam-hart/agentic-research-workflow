---
name: autonomous-work
description: Show, prepare, refresh, or execute persistent project-owned autonomous workload cards, unattended, through review and merge. Use when the user says “start working through autonomous tasks”, “show autonomous work across my projects”, or “prepare more autonomous work”. Do not use to rank the day (plan-my-day), triage tasks (triage), or split an ad hoc task into subagents (orchestrate).
---

# Autonomous Work

Turn a finite project workload into verified, delivered work while the researcher is away. Cards describe execution contracts; boards and task notes keep status, dates, priority, and acceptance authority. Command syntax and card schema: [execution contract](references/contract.md).

## Unattended by default

Assume the researcher is not at the computer and will not answer for hours. A run that waits on them has failed.

- Never ask a question, open a decision card, or wait for approval. Do not use any harness question tool or the `collaborate` skill.
- On a decision that is the researcher's, write down the assumption you chose or the question you parked, in the card's `last_run`, the run handoff, and the project's decision-needed marker (for example an issue state). Then move to the next selected card. If the choice is costly to reverse and the card cannot proceed without it, block that card and continue; do not guess on irreversible actions.
- On a failed tool call, retry once a different way. On a denied permission or a guard, hook, or push block, do not route around it: block that card with the exact missing prerequisite and continue.
- Use only actions the grant below already covers. Anything beyond it is a blocker, not a request.
- Keep going until the snapshot is exhausted, the limit is reached, or no independent card can run. Report once, at the end.

## Resolve the request

Read the project's AGENTS and live state first. Unqualified execution means the current project's declared queue; in a repository that tracks work on a GitHub board, the board is the queue, with a card only for the run in flight. Portfolio show is read-only across registered projects; portfolio execution needs that explicit scope. Resolve paths through your project registry (for example `operations/agent-config/autonomous-projects.toml`) and project manifests, never old handoffs. An unavailable checkout or remote stays unavailable.

This skill assumes your own queue engine and registry (a script that reads cards, claims them, and records receipts). Locate its root from a stable path rather than from where a bridge happens to link the skill.

**The grant.** The researcher's execute phrase authorizes that queue's cards for this session: claiming, editing declared `write_scope`, local commits, and independent review. In a repository whose own AGENTS.md permits it, it also authorizes pushing feature or fix branches, opening PRs, and merging PRs that meet the merge tier below. Elsewhere it authorizes local commits only, and only where the project's AGENTS.md allows writes: pushing or merging needs an explicit instruction in the current session. It never authorizes pushing or merging to `main` any other way, publication, external export, or work on another project. A card that is Ready is eligible, not granted; recheck project policy each run.

## Show and refresh

Run a live refresh, then summarize eligibility, last successful refresh, coverage, stale or unavailable inputs, active claims, and latest delivery evidence. Refresh records observations only; it never stamps readiness. If a source hash changed, re-read that authority before revalidating. After a failed remote request, do not reuse cached state.

## Prepare

Inspect tasks, decisions, review state, evidence, tools, and resource ownership. Create or update cards by stable ID. Each needs exact `write_scope` files, a finite deliverable, real acceptance and verification that names an outside judge (see `.agents/rules/ambition.md`; deeper, never a wider scope), delivered dependencies, and non-goals. Ready requires all inputs available and no unresolved decision inside the slice; a missing decision makes the card `needs-preparation` with that decision named. Omit unknown priority and dates. Retire superseded cards with a reason. Write through the revision check.

A card whose scope, acceptance, or verification you edited this session is not executed in the same run. (On a board-backed repository the board issue is the queue and its contract the authority; the in-flight card only mirrors that contract and does not count as preparation.) Hand it to the next run, so author and executor differ.

## Execute

1. `refresh`. If a Ready card reports a stale `checked_at` or a changed source, re-read its sources: run `stamp` only if the card is still accurate, otherwise return it to `needs-preparation`. A mechanical re-stamp of an unchanged card is not preparation; editing a card's scope, acceptance, or verification is. Recheck session grant and project policy.
2. `select` a finite snapshot (honor any user limit). Run its cards serially. Work discovered mid-run goes to preparation for a later run. If a prior snapshot is stranded, run `select --cancel`.
3. `claim` each card immediately before starting, with an `--owner` unique to this session (its session id on bench work, so a bench lock you hold is recognized) and `--authority-acknowledged`. It returns a generated `run_id` and a `fence`; use the same `--owner` and `run_id` on every later call, and pass `--fence` when you have it. A card another session holds is skipped with `next --card CARD --skip --owner OWNER`, which never touches their claim; never steal a stale claim. A project's rig or bench lock file always wins: block a card that touches a locked resource and move on.
4. `checkpoint --evidence TEXT` the baseline before editing; then `heartbeat` at least every 30 minutes and `checkpoint` at each milestone. Both renew the lease. If `heartbeat` reports `lease_renewed_after_lapse`, compare files against the last checkpoint before continuing. Delegate bounded slices under the project's rules with explicit file ownership. Compare actual files to the checkpoint before resuming; investigate unexpected diffs.
5. Run the card's verification and save the evidence file. Distinguish verified artifact, local commit, PR, merge, publication, and rig evidence in what you record.
6. Deliver (next section), then `reconcile --readiness delivered --note TEXT --verification-evidence FILE` (the engine requires a checkpoint, evidence that is not a queue, registry, or input file and postdates the claim, and a changed `write_scope` file or a `no-change:` note), then `finish --delivery TEXT` (it reuses the evidence stored by `reconcile` and refuses a verified finish before a delivered `reconcile`), then `next` (refused while the claim is active).
   - `finish --outcome blocked --delivery REASON` marks the card blocked on a missing prerequisite and charges nothing.
   - `finish --outcome failed --failure-class logic|transient|fatal --delivery WHAT [--artifact REF]` records a failed attempt: a host suspend costs nothing, and the card is quarantined once its retry budget is spent.
   - A `claim` refused for a stale refresh receipt means `refresh` and retry once; only "not currently ready" or "already claimed" refusals are recorded, with `reconcile --readiness blocked --note REASON --run-id none` (needs `--card`, `--owner`, and no claim).
   - A blocked or interrupted card still calls `next`. After `resume` and `finish`, `next` is not needed if it was already called at interrupt time. After `resume`, use the new `run_id` it returns.

An empty queue gets one preparation pass, then a report. Never manufacture work or poll. Quarantined cards are not work for this run: report them, and `requeue --reason` one only after its cause is fixed (the fix is preparation, so a later run executes it).

## Deliver, review, merge

Commit with targeted `git add <specific file>` of the card's `write_scope`, the queue, and the handoff; never `git add .` or `git commit -a`, and leave unrelated dirt alone.

- **Local-commit projects.** Commit locally at the end of the card. Do not push unless the session grant names it.
- **PR projects.** Work on a `feat/issue-<n>-<slug>` or `fix/issue-<n>-<slug>` branch, in a worktree where the project requires one. Run the project's build and test gates before pushing. Push the branch and open a PR. Use `Closes #n` only for code-only issues and `Refs #n` for issues that still need rig or headset evidence.

**Independent review.** For every PR, spawn a fresh read-only reviewer and give it the PR number and diff, the card's acceptance, non-goals, `write_scope`, and the repository's merge rules (so it can check live board state read-only). Where a second model family is available, prefer it for high-stakes diffs. Do not give the reviewer the author's summary or reasoning. When a merge is intended, its approval is its verbatim per-condition checklist plus the head SHA, posted unedited. It returns approve, changes, or escalate, with evidence per acceptance criterion and a check of the diff against `write_scope` and non-goals. The author never reviews its own PR.

**Merge tier.** The project's own rule governs and this skill may only narrow it. Where the rule is absent or not yet on the project's `main`, never merge: leave the PR open with the reviewer's approval comment and a `Needs decision` or `Waiting` marker, then continue. Where a rule exists, read it in full before any merge and check every condition against the live issue, board, and PR, not the description. Bind approval, gate output, and the merge to one head SHA (`gh pr merge --squash --match-head-commit`). Never add or remove a `No auto-merge` veto label, and never merge a PR that edits governance files, the engine, the registry, or the merge rule itself.

**One fix round.** If the reviewer asks for changes, a worker fixes the named findings once, a different fresh reviewer re-reviews, and a second failure blocks the card with the findings. Escalate verdicts that say `escalate` immediately.

After a merge, confirm the merge commit exists on the target branch, record the PR and merge SHA in the card, and set the issue's status; a merged PR is not rig evidence and does not close a parent task that still needs it.

## Recovery

On interruption, read the claim, checkpoints, actual diff, task state, and test artifacts, and verify owner liveness before recovering. Preserve artifacts; progress prose is not success. Procedure: [contract](references/contract.md).

## Closeout

After the last file change: `refresh`, then run the project's closeout (your own closeout validator, for example `operations/scripts/<your-closeout-validator>.py`, plus `git diff --check` and the project's gates for changed code). The receipt must postdate the last write. Append the walkthrough to the active handoff, listing each card's outcome, parked decisions and assumptions, open PRs awaiting the researcher, and end with the verified sign-off line. Scheduled health and discovery runs are report-only: no cards, claims, executions, commits, or remote changes.
