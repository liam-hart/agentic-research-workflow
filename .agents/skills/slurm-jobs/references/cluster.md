# Cluster facts (template)

Fill this in for your site, and mark each line how it is known: **Observed** (seen on your account), **Docs** (site documentation or announcements), or **Reported** (someone else's notes). Values drift, so re-check with `sinfo`, `sacctmgr`, and your site's quota command before relying on one for a decision. Never put credentials here.

## Account

- Cluster login host and SSH alias:
- Mail address for job notifications (set in the profile, not here if the repo is public):
- Charge account(s) and whose allocation they spend. Discover yours with `sacctmgr show assoc user=$USER`; never invent one.
- Profile settings that matter: `SBATCH_MAIL_*` defaults, model-hub cache root, where the hub token is read from.

## Queues and QOS

| QOS or partition | Cost | Wallclock cap | Preemption | Notes |
|---|---|---|---|---|
| (free or backfill tier) | free | | cancel or requeue? | Preempted jobs on a cancel-mode QOS are gone: keep work short and resumable. |
| (paid production tier) | bills the account | | none | Ask before using. |

- Monthly free allocation and reset date:
- Per-user and per-QOS caps (jobs, GPUs, CPU-hours):

## GPUs

- Types available, memory per card, and the partition for each:
- Default CPUs per GPU and any enforced CPU:GPU ratio (a dry run rejects a header that asks for more):
- Software build constraints: which cards the pinned CUDA/PyTorch build supports (older architectures may have no kernel), and which cards fit which model sizes (weights plus about 20% against card memory).
- Reference timings from your own runs (model, card, items, wall time) for sizing a request.

## Storage

| Tier | Path | Limit | Notes |
|---|---|---|---|
| Home | | | Code and config only. |
| Scratch | | | Purge policy, usually unmodified files after N days; never backed up. |
| Project or group | | | Persistent, shared. |
| Job-local | `${TMPDIR}` | per job | Fast node-local disk, freed at job exit. Copy results out first. |

- Model-hub cache root, package-manager binary and cache locations.
- `hf download` style tools fill `snapshots/<sha>/` but may write no `refs/main`. A job that loads by repo id offline cannot resolve it: write `refs/main` with the pinned sha when missing, and stop if an existing one differs.

## Login nodes

- Per-user CPU, memory, and open-file limits (page cache from writes may count). A download killed with exit 137 hit the memory cap: stream shards with `curl -L ... | dd of=<file> oflag=direct bs=8M`.

## Network from compute nodes

- Whether compute nodes can reach the internet is site policy. Treat it as unverified until a job has been seen to download; prefetch everything and run offline.

## Bad nodes

List each node with the symptom, the date, and the evidence. Add, never delete without a clean run on it. Keep the exclusion line to copy here and in the file your gate reads:

`--exclude=<node1>,<node2>`

Add a node only after a real hardware signature (uncorrectable ECC, no GPU visible to a framework that saw one elsewhere), and check a probe's own bugs first. A node that faulted once and then ran jobs cleanly may be transient: exclude it only if it faults again.

## Lessons from earlier failures

Keep your own tally of failed jobs by cause. These generic lessons held up across many runs:

- A batch shell lacked the login PATH, so a tool was "not found" after seconds. Export PATH in the script.
- A job submitted before the weight prefetch finished died on missing shards. Verify sizes and checksums first and run offline.
- A pinned CUDA build had no kernel for an older GPU. Never put that card in a partition list, and size the model against card memory.
- A reused results folder tripped a resume guard. Use a fresh folder per submission, including after a failed attempt.
- An untyped `--gres=gpu:1` can widen the partition list to an older GPU; check `squeue -o %P` after submitting, and prefer a typed GRES on one partition.
- A known-bad node was left off a submit line and faulted again. Copy the exclusion from this file.
- A script `cd`'d to `$SLURM_SUBMIT_DIR`, undoing `--chdir`. Remove the `cd`; a smoke run catches this in seconds.
- A header asking for more CPUs per GPU than a partition allows is rejected by the dry run. Read the cap from `sbatch --test-only` output.
- A run recorded `FAILED` (exit 1) had written its score before a rerun check differed, and a run recorded `PREEMPTED` had finished. Slurm's state is not the result.
- Start estimates from `--test-only` are conservative: a job estimated days out may start in hours.
- `sacct` keeps a finished job's log path after `scontrol` forgets the job: `sacct -X -j <id> --format=JobID,WorkDir%120,StdOut%120 -P` returns the `--output` pattern with `%j` unexpanded, so substitute the id.
- Slurm emails on cancellation too, and emails can arrive tens of minutes late. Match each to a job id with `sacct` before treating it as news.
