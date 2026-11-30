---
name: pr-steward
description: Act as the merge steward for a repository where parallel agents keep opening pull requests, reviewing each with a fresh independent reviewer, running the repo's local gates, merging what passes one at a time, holding only what the owner reserves, and re-sweeping as new pull requests arrive. Use when the owner asks to review and merge open pull requests, clear or watch the PR queue, or merge PRs as they come in, especially while CI cannot run. Do not use to review a single diff without merging (use code-review), or for an autonomous run merging its own pull request.
---

# PR Steward

The researcher starts this skill when several agents are opening pull requests in parallel and nobody is merging them. A common trigger is CI that cannot run, for example when the organisation's Actions minutes are used up. The steward reviews every open pull request and merges what passes, on the owner's authority. It holds only what the Authority list reserves, with the review already done, so the owner's decision on a held PR takes a minute. It keeps sweeping until the owner stops it.

## Merge-queue invariants

The steward is a single-writer local merge queue, in the tradition of the "never break main" rule behind bors-style bots, merge queues and Zuul-style dependency gating:

1. **Test the exact combined state (`origin/main` plus the PR), never a stale base.** Content review binds to the PR's head SHA (`headRefOid`). The local gates run on a detached trial merge of the newest `origin/main` and that SHA, so a semantic conflict cannot break `main`, and a clean advance of `main` does not force a push to every open branch and void its review.
2. **A stateless ledger on GitHub.** Every verdict comment carries a machine-readable header, `<!-- pr-steward: state=<approved|changes|held|merged> sha=<oid> gate=<slug> -->`. An interrupted session recovers from the comments plus `git worktree prune`, and a `held` PR re-enters at the same SHA once the owner posts the clearing reply.
3. **Providers before consumers.** An upstream PR or shared generator runs before the PRs that consume it. An upstream hold or generator bug holds the downstream copies; do not burn a fix round on each copy.
4. **Batch exclusive-resource checks and bisect.** Checks that need a single scarce resource (a hardware rig, a license seat) batch the approved PRs that need them onto one train branch. On failure, bisect to eject only the offending PR and land its healthy siblings.

## Relation to /ship

Claude Code's `/ship` and `/steward` cover the author's side of the same pipeline. On one branch they commit, push and open the PR (`/ship` also runs `/code-review` first), then fix CI failures, conflicts and review comments for up to 7 days. They never merge. Only a line the user types starts them, so this skill cannot invoke either one. The split:

- The owner types `/ship` on a clean feature branch to get one PR to merge-ready. The steward stays the only thing that merges.
- The author-side `/code-review` does not replace the steward's independent reviewer.
- `/ship` commits and pushes uncommitted changes wholesale, so never suggest it on a worktree that holds unrelated changes, or where only named files may be staged.
- The steward never pushes to a branch a `/ship` or `/steward` session is watching (step 5).

## Authority

- The owner's request in the current session authorizes this skill for **the named repository, for this session only** (or a multi-repository sweep when the owner lists the repositories). Within the merge scope below, it may push to PR branches, edit PR descriptions, post PR comments and merge. It never pushes to `main` directly, never merges in an unnamed repository, never pushes its own edits to governance files, and never adds or removes a veto label such as `No auto-merge`.
- If the repo has a merge rule (for example `docs/agents/AUTO_MERGE.md`) and an `AGENTS.md`, read both before the first merge for their gates and tracking requirements. Never edit the merge rule.
- **Merge** a PR when all of these hold at its head SHA:
  - A fresh independent reviewer approves the content at the head SHA. An `escalate` only about merge-rule eligibility, with the content approved, counts as approval; `changes`, an `escalate` about the content, or an unresolved question for the owner does not.
  - Every decision or governance hold the PR needs from the owner is answered on the issue or PR, including an explicit reply that clears an earlier `To merge, reply:` hold at that SHA.
  - The local gates pass on the detached trial merge (step 6), and any manual or hardware verification the repo requires before merge has passed.
- **Held, not merged:**
  - Draft PRs, and any PR carrying the owner's veto label.
  - Any PR with a CI job that ran and failed.
  - Any edit to the merge rule, or to the decision log unless the owner authorized that entry on record.
  - Governance files (`AGENTS.md`, `CLAUDE.md`, `.claude/`, `.agents/`, `.github/`, `.githooks/`, `CONTRIBUTING.md`), unless the owner asked for that change on record.
  - Dependency manifests and lock files, unless the sweep explicitly authorizes them; data, participant or raw files; secrets and config holding credentials.
  - Any change to what is recorded, an output schema, randomization, exclusion or validation thresholds, or participant-visible behaviour or timing.
  - Any PR blocked on an unmerged upstream PR or shared generator, still owed a decision, still at `changes` after the fix round, failing the trial merge, or ejected by a train bisection.

## Subagents

Run reviewers and fix workers on a mid-tier model at medium effort, not the lead's flagship model: a queue of PRs multiplies the cost. Where two model families are available, review one family's PRs with the other, so their blind spots do not line up. The steward keeps the judgment calls: classification, holds and merges.

## Each pass

1. **Recover and inventory.**
   - Remove orphaned temporary worktrees from interrupted runs and run `git worktree prune` before making new ones. When running `git` or a gate script inside a temporary worktree, scrub `GIT_DIR`, `GIT_WORK_TREE` and `GIT_INDEX_FILE` from the child environment, so nested tests cannot corrupt the outer checkout's config.
   - `gh pr list --state open --json number,title,isDraft,baseRefName,headRefName,headRefOid,mergeable,mergeStateStatus,labels,changedFiles,files,comments,body`.
   - If `changedFiles` exceeds the length of `files`, the list was truncated. Fetch the full path list with `gh api repos/<owner>/<repo>/pulls/<n>/files --paginate --jq '.[].filename'` before classifying; if any path stays unreadable, hold the PR.
   - Read each PR's latest `pr-steward` marker. Skip a PR whose latest marker at the current head SHA is `merged` or `changes` (waiting for a new push). If it is `held`, re-enter the PR at that SHA when the upstream PR named in a `gate=upstream-dependency` hold has merged, or when the owner posted the exact reply the hold comment asked for. Reuse an existing `approve` review for that SHA; otherwise skip it.
2. **Order dependencies and classify.**
   - Build a dependency graph across open PRs from `Depends on #<n>` lines in PR bodies, stacked PRs whose base is not `main`, and shared generator pins. Process providers before consumers.
   - Classify each active head SHA as *held*, *needs the scarce resource*, or *ordinary* from the Authority list and the PR's complete file list, never its description. While an upstream PR is still in flight, defer its consumers as *waiting* without a `held` marker. If the upstream PR is held or needs a generator fix, post `state=held` with `gate=upstream-dependency` naming it.
3. **Review in parallel.** For each PR needing review at its head SHA, make a detached temporary worktree at exactly that SHA, then spawn one fresh read-only reviewer. Check the worktree's HEAD afterwards, because an unquoted shell variable can silently check out `main`. Give the reviewer the repo and PR number, the head SHA, the worktree path, the repo's `AGENTS.md` and merge rule, the denylist, and the linked issue's acceptance criteria, but never the author's summary. It may run read-only `gh` and `git` commands and the head's own gate scripts inside the worktree: a gate script resolves the repo root from its own path, so `main`'s copy run from elsewhere checks the wrong tree. Never run a gate script the PR itself modifies; treat those scripts as untrusted until reviewed. It labels each finding **Important** (a bug the change adds or makes worse, or a broken repo rule), **Pre-existing** (already on `main`), or **Nit**, the scale `/code-review` uses. Only an Important finding makes the verdict `changes`. It returns `approve`, `changes` or `escalate`, with a per-condition checklist naming the head SHA, and states in writing whether the change alters participant-visible behaviour, timing, recorded data, randomization or an output schema. Review held PRs too, so the verdict is waiting for the owner.
4. **One fix round, with a shared-cause breaker.** On `changes`, post the findings with a `state=changes gate=review-changes` marker. If the cause is a file generated by an upstream tool or template across several open PRs, fix the upstream generator PR first rather than patching the copies. Otherwise fix the named findings once on the branch yourself or through a bounded worker, but only if the branch is idle (step 5). A *different* fresh reviewer re-reviews the new SHA. A second `changes`, or an `escalate` about the content at any point, holds the PR (`gate=second-changes`). Never fix by weakening, deleting or skipping a test.
5. **Branch liveness and conflict updates.**
   - A branch is idle when it has had no new commit for at least 15 minutes. Otherwise skip it until the next pass.
   - A branch a live `/ship` or `/steward` session is watching is never idle. Treat it as watched when a local session is listed on it, or when the author has replied to a review thread or pushed a fix in the last 24 hours. Post the findings as a comment and push nothing.
   - Do not merge `origin/main` into a PR branch just because `main` advanced. While `mergeable` is `MERGEABLE` and branch protection allows a `BEHIND` branch, step 6 tests the combined state without touching the branch or voiding its review.
   - Only when `mergeable` is `CONFLICTING`, or a branch rule demands strict up-to-date status, and the branch is idle: merge `origin/main` into it in a temporary worktree and push normally. Never `merge -s ours`, which can silently drop commits, and never rewrite a pushed branch. If the conflict needs architectural judgment, abort and hold (`gate=merge-conflict`).
   - Any push creates a new head SHA, which needs a fresh review and fresh gates.
6. **Verify on a detached trial merge, then merge serially**, one PR at a time in dependency order against the newest `origin/main`. Immediately before each merge:
   - `mergeable` is `MERGEABLE`. `mergeStateStatus` is `CLEAN`, or `UNSTABLE` or `BEHIND` only because checks never started or `main` advanced cleanly. On `BLOCKED` or an unresolvable `DIRTY`, hold; on `UNKNOWN`, retry next pass.
   - No stray local `origin/main` branch shadows the remote-tracking ref.
   - In the temporary worktree, clean leftovers from step 3 and build the trial merge: `git reset --hard && git clean -fdx && git fetch origin main && git checkout --detach origin/main && git merge --no-commit --no-ff <headSHA>`.
   - Run the local gates on that combined tree: the commands the repo's `AGENTS.md` names, plus `git diff --cached --check` (the no-commit merge stages its changes, so a plain `git diff --check` inspects nothing). Where the PR adds a regression test, run it on the trial merge and confirm it also fails with the PR's source change reverted, so the test actually guards the fix. If a gate fails on the combined tree, it is a semantic conflict: `git merge --abort`, then hold (`gate=semantic-conflict`) or use step 4's single fix round.
   - CI (`gh pr checks <n>`): if jobs never started, note it and rely on the gates; if a job ran and failed, hold (`gate=ci-failure`); if CI works again, require it green.
   - **Scarce-resource train.** For PRs whose checks need a single exclusive resource, acquire the resource's lock as its own standalone command, never piped or chained, and touch nothing in the shared checkout if it is held. Make sure the checkout is clean, arm a bounded monitor so a stalled run cannot hold the lock overnight, then create one local `verify/train-<timestamp>` branch at `origin/main` and merge the approved PR heads onto it in dependency order. Run the full verification once on the combined train. On a pass, squash-merge each constituent PR serially (`gh pr merge <n> --squash --match-head-commit <headSHA>`) and post the report on each. On failure, hold a train of one (`gate=bench-train`); for two or more, bisect on fresh train branches, keeping dependent PRs together, to hold only the failing PRs and merge the passing subset. Clean the checkout and release the lock before ending the train.
   - **Body and closing-keyword check.** Before editing a PR body, read it into a verified non-empty temp file, so an edit can never blank the description. Inspect the PR body and the squash commit body: rewrite negated closing keywords (`does not close #N` becomes `leaves issue #N open`), because GitHub's parser matches `close #N` inside them. Confirm `Closes #N` is in the body, not only the title, for code-only issues, and use only `Refs #N` for issues gated on hardware or manual verification.
   - Merge with `gh pr merge <n> --squash --match-head-commit <headSHA>`, unless the repo names another method, and post a `state=merged` marker with the reviewer's checklist, the gate output and the CI note.
7. **After each merge**, confirm the merge commit is on `origin/main`, set the linked issue's status as the repo's tracking rules require, and remove the PR's temporary worktree. When merging the base of a stacked branch, retarget the child PR to `main` with `gh pr edit <child> --base main`. A merged PR is not evidence that anything was verified outside the gates.
8. **Hold** by posting a `state=held` marker with the head SHA, the gate slug, the reason and the reviewer's checklist. Do not change labels and do not push to a held PR. End it with `Blocked by: <gate>. To merge, reply: <exact phrase>`.
9. **Report** in two or three lines per pass: merged (PR and merge SHA), held (PR and its `Blocked by:` line), waiting on a busy branch or an upstream PR, and still under review.

## Pacing

Where the harness has a wakeup timer (Claude Code `/loop` with `ScheduleWakeup`), schedule the next pass at the end of each sweep: about 5–10 minutes while PRs are arriving, 20–30 minutes once the queue is empty. Without one, run one sweep and stop. Never poll with `sleep`, and never end a waiting turn with nothing armed. Stop after two empty passes when the owner asked for a single clear-out rather than a watch.

## Stop and ask

- `AGENTS.md` names a merge rule that `origin/main` does not have: hold everything and ask.
- Another session is merging in the same repo and the merges race (a `--match-head-commit` rejection or a rejected push more than twice): stop and report.
- Two retries fail on the same PR: hold it with the evidence and move on.

## Closeout

Remove any remaining temporary worktrees and run `git worktree prune`. The session handoff lists every PR merged with its merge SHA, every PR held with its `Blocked by:` line, any PR left waiting on a busy branch or an upstream PR, and every merged issue still owed verification outside the gates (manual or hardware checks on `main`).
