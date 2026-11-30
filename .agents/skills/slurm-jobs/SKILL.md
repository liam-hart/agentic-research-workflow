---
name: slurm-jobs
description: "Submit, check, diagnose, and retrieve Slurm jobs on an HPC cluster through an agent, and keep cluster storage tidy. Use when a task runs work on a Slurm cluster, reads a job's result or failure email, moves data to or from the cluster, or cleans home or scratch. Do not use to choose the analysis or model itself; that belongs to the project's own skill."
---

# Slurm jobs

Agents reach the cluster through a connection the researcher opened, submit only what the researcher approved, and learn about results from Slurm's email rather than by watching the queue. Cluster facts (partitions, GPU types, QOS, caps, storage roots, bad nodes) live in [references/cluster.md](references/cluster.md), a template you fill in for your site. Read it before writing a job script or touching storage.

## Connection

- The researcher opens the connection: VPN if needed, then an SSH master with two-factor login (for example `ssh -fN <host>` with `ControlMaster` and `ControlPersist` in `~/.ssh/config`). Agents reuse it and never handle two-factor prompts, the VPN, passwords, or keys.
- Check with `ssh -O check <host>`. If the master is not running, say so and stop. Do not retry the connection in a loop, and do not edit `~/.ssh/config` without review.
- Run cluster commands as single `ssh <host> '<command>'` calls. A fresh call reads the shell profile, which is where the mail defaults below live.
- After editing the profile, test it with `env -i bash -c 'source ~/.bashrc; ...'`, not an existing shell, which keeps the old variables.

## Before submitting

- **Ask before every `sbatch`, `scancel`, or requeue.** Show the command, the account, QOS, partition, GPU type, time limit, output paths, and the dry-run result. `sbatch --test-only` is exempt: it submits nothing and spends no allocation, so run it once per proposed submission, never in a loop. A job spends allocation, often a group's or advisor's. A standing approval covers only what the researcher named, such as the same script with one argument changing.
- **Every job emails the researcher on BEGIN, END, and FAIL.** Export `SBATCH_MAIL_TYPE` and `SBATCH_MAIL_USER` in the profile, and still pass `--mail-type=BEGIN,END,FAIL --mail-user=<address>`. Confirm after submitting with `scontrol show job <id> | grep Mail`. A pending job can be fixed with `scontrol update JobId=<id> MailType=... MailUser=...`.
- **Pre-submit checklist.** Each item below prevented a failure that cost queue time, and several recurred after they were written down. Confirm each before asking for approval:
  1. Pinned model weights are complete: sizes and checksums match, and the snapshot has every file the config names. An offline job needs all of them.
  2. **Every card the job could land on runs your pinned software build and fits the model.** A CUDA build may drop kernels for older architectures, so one old card in a partition list is enough to waste a run. Check fit too: weights plus about 20% for activations against card memory. Each extra partition in a list is another card to check.
  3. The results folder is fresh. No earlier attempt, including a failed one, may have touched it: a job that dies after starting can leave state that trips a resume guard on the next run into that folder.
  4. Every tool the script calls is put on PATH inside the script.
  5. The submit line carries the bad-node exclusion copied from the cluster reference, not retyped.
  6. **After submitting, check the partitions before reporting the id**: `squeue -j <id> -o "%i %P"`. An untyped `--gres=gpu:1` can make Slurm add an older GPU partition to the list; a typed GRES (`--gres=gpu:<type>:1`) on one partition did not. If a partition you did not approve appears, remove it while the job is pending with `scontrol update JobId=<id> Partition=<approved list>`.
- **Run a preflight gate before showing the command.** Build one (a script that takes the sbatch arguments), because the same mistakes recur. One parser should read the `#SBATCH` header and the submit line in every form (`-A x`, `--account x`, `--account=x`), and run the passes cheapest first:
  1. **Static:** card type, one typed partition and GRES, account, QOS, time limit and caps, mail flags, bad-node exclusion, and the script body (PATH exports, cache variables, offline flags, no `cd $SLURM_SUBMIT_DIR` undoing `--chdir`, a fixed results folder, retry-wrapper overrides, a smoke-run hint).
  2. **Project policy:** a table mapping a project to the hardware its decision records allow (see below), and resumability for any preemptible QOS.
  3. **Remote facts** over the open master: the results folder is fresh, the log folder exists, the remote script passes `bash -n`, and its checksum matches the local copy. A closed master fails once and is not retried.
  4. **Scheduler dry run:** `sbatch --test-only` on the exact line. A rejection (account, QOS, GRES, constraint, policy, node configuration, CPU-per-GPU ratio) or unrecognized output fails, and so does an estimated partition outside the requested list, which catches partition widening before billing. The dry run checks the request only; it never runs the script body, so binaries, paths, and weights still rest on passes 1 and 3. Its start estimate goes stale as the queue moves.
  5. **Resubmit breaker** (below). Require `--job-name`; the breaker keys on it.

  The gate prints a pass or fails with a nonzero exit, and a pass is not approval. Keep the bad-node list in one file the gate reads, never only on a submit line.
- **After submitting, run a post-submit check** (build it alongside the gate): confirm the partition list was not widened, mail and the exclusion are set, and record each job id in the resubmit ledger so the breaker sees it.
- **Pick the card by the project's rule first.** A project may pin one GPU type so that every model runs on the same hardware and a rerun repeats on the hardware that produced the original. Do not move cards without the researcher amending that decision, and let the gate enforce it from a recorded decision. Moving jobs to a different card without checking can invalidate a rerun.
- **A probe that flags every node is a bug, not bad hardware.** Several nodes and card types all failing one health check usually means the probe is wrong (for example summing a float16 tensor that overflows). Before adding a node to the bad list on a probe result, check whether the same probe passes on a node that recently ran jobs cleanly.
- **Auto-retry wrappers change the card.** A wrapper that resubmits with the script header's partition and GRES returns to the header's card when the submit line overrode them. Disable its retries or align the header.
- **Paying does not reliably buy speed.** A paid QOS's start estimate may beat the free one by only a day or two. Ask before any job on a QOS that bills an account.
- For a new or changed script, **submit a small smoke run first** (a few items, short `--time`), then scale. A smoke run catches working-directory and path bugs in seconds, before a full run waits in the queue.
- **After a failure, diagnose before resubmitting, and resubmit once per diagnosed cause.** A burst of resubmissions across widening partition lists, while the cause was undiagnosed, produced several failures for causes already known, each billed. A resubmit breaker you build can enforce this from a local gitignored ledger keyed by job name and diagnosed cause: an undiagnosed earlier job or unknown cause blocks; the first failure of a cause allows one trial (for a fix-first cause the script or line must differ); a second failure of the same cause blocks until a recorded fix differs from every failed attempt, or the researcher records an override. Submissions made from another machine are invisible to it.

## Writing the job script

- Batch shells do not inherit the login profile's PATH. Put tools on PATH inside the script (for example `export PATH="$SCRATCH_ROOT/bin:$PATH"`).
- Set every cache explicitly in the script (model hub cache, package-manager cache), using the roots in the cluster reference. Never default to home.
- Prefetch model weights before submitting so the job can run offline. Login nodes often cap memory per user, so stream large shards (`curl -L ... | dd of=<file> oflag=direct bs=8M`) instead of using a download helper that buffers them; such helpers get OOM-killed (exit 137).
- Always set `--time`, an explicit account and QOS, a `--job-name`, and a log path. On a preemptible QOS that cancels rather than requeues, `--requeue` does nothing and a preempted job is gone: keep each job's work short, skip finished items on restart, and write results incrementally. The gate should fail a long job on such a QOS unless its header declares how it resumes (for example a `#SLURM-GATE resumable: <how>` comment).
- Write each job to its own output folder. Several agent sessions may share one account.
- Have the script check the card before it loads weights, and stop within seconds on an unsupported architecture or too little memory. A failure that runs 10 minutes before erroring is billed on a paid QOS.

## After submitting

- Report the job id, the expected start, and where results and the log will land. Then stop.
- **Do not poll.** No `watch`, `sleep` loops, `tail -f`, or repeated `squeue`. Agents generate far more scheduler load than people do. The END or FAIL email is the signal, and the researcher brings it to a session. Check `squeue` or `sacct` once when asked or when resuming.
- When the researcher reports failure emails, read `sacct` for their jobs since the last check and match each email to a job id before calling anything new. Emails can arrive late, and a cancellation sends one too; "three more failed" can turn out to be already-diagnosed jobs plus the researcher's own `scancel`.
- An auto-mode safety classifier may refuse an agent's `scancel` even after approval. Give the researcher the exact `! ssh <host> 'scancel <id>'` line to run, then confirm with `sacct`.

## Diagnosing

Start with `python3 scripts/slurm_diagnose.py '<job id, email subject, or - for a pasted body>' --host <ssh host> [--log-path auto|<path>]`. It makes one `sacct` call over the open master, matches `scripts/failure_patterns.json`, and prints the cause, evidence, and one next step, labelled real failure, false positive, already finished, or cancelled by user. It is read-only on the cluster. Add a row to the patterns file when a new failure is diagnosed. By hand:

1. `sacct -j <id> -X --format=JobID,State,ExitCode,Elapsed,MaxRSS,NodeList`. Once a job leaves the queue, `scontrol` reports an invalid job id, so use `sacct`.
2. Read the tail of the job's log, and the epilog for resources used.
3. An uncorrectable ECC error (`CUDA_ERROR_ECC_UNCORRECTABLE`) while loading weights is a bad GPU or node, not the job. Nothing has run, so resubmit unchanged except `--exclude=<node>` and a fresh results folder (ask first), and add the node to the bad-node list. A second fault from one node: tell the researcher, who decides whether to report it to cluster support. Do not email support without their say-so.
4. **Slurm's state is not the result.** Read the application log's last lines before calling a job failed. A job recorded `PREEMPTED` may have finished and scored; a job recorded `FAILED` with exit 1 may have written its score before a rerun check differed. Both can be usable results.
5. Name the cause from the evidence before changing anything. Exit `127` is a missing command; `0:9` or `137` usually means out of memory; `0:15` a time limit or preemption.
6. Make the smallest fix, run `bash -n` on the script, rerun the pre-submit checklist, and ask before resubmitting.

## Storage and cleanup

- Home is small (often 10 to 20 GB). Keep it to code and config. Envs, caches, and weights go on scratch. Results that matter go back to the researcher's machine, the repo, or project storage, because scratch is usually purged and never backed up.
- **Never delete without approval of the specific paths**, and never use `rsync --delete`. Before deleting an environment, save what rebuilds it (`pip freeze`, or the `*.dist-info` names when its Python is broken) to scratch.
- Never search from shared roots (`/`, a storage root, a scratch root). Walk a directory you own, with a depth limit.
- Do not run heavy work on the login node: downloads of many GB, model loading, builds with high `-j`, or reading multi-GB files whole.

## Credentials

- Never read, print, copy, or transmit keys, tokens, or passwords. A model-hub token typically lives in a mode-600 file the profile reads into an environment variable. Never `cat` either, and never echo a token. To check one is set, print its length (`${#TOKEN_VAR}`). To compare two copies, compare hashes.
- Never put a secret in a job script, a log, a commit, or a prompt.

## Verification

- A submission is done when `scontrol show job <id>` shows the approved settings, mail type, and exclusion list, `squeue -j <id> -o "%P"` shows no partition beyond the approved ones, and the id is reported.
- A finished job is done when `sacct` shows its state and exit code, and the results named in the script exist where it said they would.
- A cleanup is done when the cluster's quota command shows the new usage, and the saved rebuild lists exist.
