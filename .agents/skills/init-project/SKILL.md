---
name: init-project
description: Scaffold a new repository, or non-destructively retrofit an existing one, with the agent orientation quintet (AGENTS.md, ROADMAP.md, STATE.md, docs/decisions/, docs/PROJECT_HISTORY.md), harness adapters, and an archetype payload for a data pipeline, Unity/VR experiment, LaTeX manuscript, or reusable package. Use when initializing a project repository or auditing one for missing agent-orientation layers; use sync-docs for an already scaffolded manuscript's review round.
---

# Initialize Project

This skill leaves a repository with the same five-file orientation layer that agents can trust, plus a project-owned `AUTONOMOUS_WORK.md` companion. `STATE.md` says what to pick up next. `ROADMAP.md` gives the phases and what is out of scope. `docs/decisions/` records what is already settled, one file per decision, numbered by its pull request. `docs/PROJECT_HISTORY.md` captures the project's epochal development arc. `AGENTS.md` sets the rules. The workload companion never replaces the board or task authority: on a board-backed repo it is a pointer, because the board is the queue (Status = Ready, Agent = Agent-ready); with `--board none` it holds bounded execution cards. Everything on GitHub (board, issue forms, PR template, workflows, tracking rules) belongs to your own tracking setup, not to this skill. Your `check_orientation.py` validator keeps the enabled contract honest after setup. The template contract is `operations/templates/init-project/README.md`.

## Choose the mode and archetype

| Archetype | Use for | Default board |
|---|---|---|
| `pipeline` | Scientific data, ETL, or modeling code | project board |
| `vr-experiment` | Unity/VR experiment with rig verification | project board |
| `behavioral-task` | 2D behavioral task (web / jsPsych / PsychoPy) | project board |
| `manuscript` | LaTeX-canonical paper with a Word/Zotero review roundtrip | none |
| `package` | Reusable tool or library (no Unity UPM variant yet) | none |

Choose one primary archetype per repo. Do not scaffold into a notes vault; the engine refuses one.

## Workflow

1. **Authorize.** Writing to any repo other than the one you are working in needs the researcher's authorization in the current session. Read the target's nearest `AGENTS.md` for its commit, branch, and worktree policy. Its rules win over this skill.
2. **Greenfield** (new or empty directory):
   `python3 operations/scripts/init_project.py <target> --archetype <a> --greenfield [--name N] [--board-url URL | --board none]`
   `--github-templates` is kept for compatibility and writes nothing; issue forms and the PR template come from your own tracking setup.
3. **Retrofit** (existing repo). Always run it in this order:
   1. Branch or worktree per the target's policy.
   2. Run `init_project.py <target> --archetype <a> --retrofit --report-path <scratch>/retrofit-report.md`. This writes nothing.
   3. Show the researcher the report. Every **conflict** row is the researcher's decision: `local` AGENTS blocks, adapters that carry policy, and README prose that looks like roadmap or status. Do not resolve a conflict by editing. If the researcher declines a missing AGENTS block, pass `--skip-block <id>`. The manifest records it as `skipped_blocks`, so later runs never append that block.
   4. After approval, rerun with `--apply`. Before committing, a dry-run report shows `CONFORMING (no-op)`; after committing, a second `--apply` produces zero diff.
   5. If the report says the decisions log lacks an index, run `operations/scripts/decisions_index.py <path> --write`. A single-file log is the legacy layout; migrate it as in § Decision records once the researcher approves.
   6. Open a PR.
   For a safe workload-only adoption that avoids unrelated quintet conflicts, use the
   same report-first sequence with `--workload-only`. It reports and applies only the
   workload companion, its marked `AGENTS.md` pointer, and a missing v1 capability.
   It adopts an existing document only when it already satisfies the workload contract;
   a generic TODO is never an equivalent queue.
4. **Manuscript archetype.** Before scaffolding, follow [the manuscript procedure](references/manuscript.md): pre-flight choices, Zotero export, build verification.
5. **Fill the first STATE.** Replace the template focus items with 1–3 real, anchored ones. Set `verified_against` to the `main` SHA you checked.
6. **Install the local gate** (not committed; see Verification).
7. **Hand off GitHub tracking.** For a board-backed archetype (`pipeline`, `vr-experiment`, `behavioral-task`, or any run with `--board-url`), provision the board, issue forms, PR template, and workflows with your own tracking setup after the orientation scaffold, and pass `--board-url` to the retrofit so no `"none"` URL is stamped. The scaffold's `AGENTS.md` and `AUTONOMOUS_WORK.md` already point to those files. Do not write them from this skill.

## Decision records

A repository's decisions are one file each in `docs/decisions/`, with an ID equal to the pull request that records them (`D-42`, then `D-42b`), drafted as `D-pending-<slug>` and numbered by `tools/decisions.py rename-pending`. GitHub allocates the number, so parallel branches cannot collide. The canonical validator is the `decisions.py` template in your template tree; repos hold copies that differ only in their constants, so refresh a repo by copying that file and keeping its constants.

To migrate a repo that has a single-file `docs/DECISIONS.md`, work on a branch with the researcher's approval of the `AGENTS.md` diff (a repo with `docs/decisions/LOG.md` is retrofitted in place with `LOG.md` preserved untouched as `decisions_legacy = "docs/decisions/LOG.md"` and the legacy prefix and last ID stamped in `tools/decisions.py`):

1. Copy the template `decisions.py` to `tools/decisions.py` and set `LEGACY_LAST` to the highest legacy ID; copy the decision template and render the `README.md.tmpl` into `docs/decisions/`.
2. Replace the log's allocation rules and index block with a frozen-log header pointing to `docs/decisions/`. Never renumber or move a legacy entry.
3. Add `docs/decisions/INDEX.md` to `.gitignore`. In `.agents/project.toml` set `decisions = "docs/decisions"`, `decisions_tool`, and `decisions_legacy = "docs/DECISIONS.md"`.
4. Replace any allocation rule in `AGENTS.md` and the repo's procedures with the record procedure, and record the migration as the PR's own decision.
5. Run `tools/decisions.py check` and `check_orientation.py --repo <path>`. A repo with CI may add a `decisions-check` workflow.

## Boundaries

- The engine can only create files, record existing equivalent files in the manifest, or append marked blocks. Never hand-edit an existing file to force it into shape; propose the change instead.
- Never touch serialized engine assets (`Assets/`, `ProjectSettings/`, `Packages/`, `.unity`, `.prefab`, `.asset`, `.meta`).
- Item status lives on the project board. Never copy it into STATE or ROADMAP. STATE carries its own `## Open work` list only when `board = none`.
- Decisions are homed by subject: study and protocol design decisions (paradigm timing, apparatus, session procedure) stay in the study's own authority note outside the repo; analytic decisions (estimands, model families, centering, covariates, exclusions, inference tiers, scoring specifications) live in the analysis-pipeline repository in its decision records; build and package repositories (`vr-experiment`, `behavioral-task`, `package`) record implementation decisions only. Never silently invent an unrecorded protocol or analytic choice.
- The engine never runs git write operations. Commits, pushes, and PRs follow the target's policy and the researcher's authorization.
- A queue's Ready state is eligibility evidence, not permission. Refresh source state,
  dependencies, tools, authority, and protected resources before execution; retain each
  project's review and rig gates.

## Verification

- After setup, `python3 operations/scripts/check_orientation.py --repo <target>` reports no FAIL (including rendered-HTML checks for raw-data, participant-ID, `pagedtable` JSON, and machine-path leaks on `pipeline` repositories that enable the raw-data check).
- On `pipeline` repositories, `--greenfield` and full `--retrofit` (when absent) render `_quarto.yml` (`freeze: false`, `df-print: kable`, `embed-resources: true`), `.Rprofile` (refusing stray `.RData` files in non-interactive runs and activating `renv` when present), and `reports/analysis_walkthrough.qmd` with a synthetic-data smoke-render fallback.
- Legacy manifests receive an autonomous-work adoption warning until `[autonomous_work] capability = "v1"` is explicitly present. Enabled v1 queues are validated through the shared local engine when available.
- Retrofit: running `--apply` a second time produces no diff, and every original file's bytes are an exact prefix of its new version.
- Local gate: where the repo tracks hooks in `.githooks/` (`git config core.hooksPath .githooks`), have `.githooks/commit-msg` run the orientation check alongside `.githooks/pre-commit` (raw-data guard, linter, fast tests). Elsewhere, write `<target>/.git/hooks/commit-msg` as:
  ```sh
  #!/bin/sh
  exec python3 "<tooling-root>/operations/scripts/check_orientation.py" --repo "$(git rev-parse --show-toplevel)" --staged --commit-msg-file "$1"
  ```
  Then run `chmod +x` on it. When a triggered STATE update is genuinely unnecessary, the commit carries `State-Unchanged: <reason>`.
- CI does not enforce this unless the validator is available to the repo's CI. Where it is not, the gate is the local hook plus review.
