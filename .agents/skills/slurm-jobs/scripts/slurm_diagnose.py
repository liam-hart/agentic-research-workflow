#!/usr/bin/env python3
"""slurm-diagnose: explain a finished Slurm job from its id, failure-email subject, or email body.

One `sacct` call per invocation over the user's open SSH master; no loops, no polling.
Never submits, cancels, or requeues. If a `resubmit_ledger.py` module sits next to this script
(optional, for a resubmit circuit breaker), each diagnosed cause is recorded there; otherwise
recording is skipped. Pass --no-record to skip it explicitly.

The SSH host comes from --host or the SLURM_SSH_HOST environment variable (an alias from
~/.ssh/config with a ControlMaster already open).

    python3 slurm_diagnose.py 123456 --host mycluster
    python3 slurm_diagnose.py 'Slurm Job_id=123456 Name=x Failed' --host mycluster --log-path auto
    pbpaste | python3 slurm_diagnose.py -
    python3 slurm_diagnose.py 123456 --sacct-file saved.txt --log-path job.log   # offline
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

# Optional resubmit circuit breaker (not shipped; the diagnosis works without it).
# A `resubmit_ledger` module you write must provide ledger_path(), record_diagnosis(),
# and a LedgerCorrupt exception; see their call sites below.
try:
    import resubmit_ledger as ledger
except ImportError:
    ledger = None

SSH_ALIAS = os.environ.get("SLURM_SSH_HOST", "")  # overridden by --host
SSH_OPTS = ["-o", "BatchMode=yes"]  # never prompt for a password or two-factor code
# WorkDir and StdOut let --log-path auto find the log of a finished job, which scontrol forgets.
SACCT_FIELDS = "JobID,JobName,Partition,AllocTRES,State,ExitCode,Elapsed,NodeList,Submit,Start,End,WorkDir,StdOut"
LOG_TAIL_LINES = 40
PATTERNS_FILE = Path(__file__).with_name("failure_patterns.json")
JOB_ID = r"\d+(?:_\d+)?"
ID_PATTERN = rf"(?:Job_id=|[\w-]*slurm\.|\bJobId=)({JOB_ID})"
EMAIL_STATE = (rf"Job_id={JOB_ID}\s+Name=\S+\s+([A-Za-z]+)", rf"[\w-]*slurm\.{JOB_ID}:\s*([A-Za-z]+)")
EMAIL_TO_STATE = {"failed": "FAIL", "cancelled": "CANCEL", "began": "RUNNING", "ended": "COMPLETED",
                  "preempted": "PREEMPT"}


class SshDown(RuntimeError):
    pass


def extract_ids(text: str) -> list[str]:
    ids = re.findall(ID_PATTERN, text)
    if not ids and re.fullmatch(rf"[\s,]*{JOB_ID}(?:[\s,]+{JOB_ID})*[\s,]*", text):
        ids = re.findall(JOB_ID, text)
    return list(dict.fromkeys(ids))


def email_states(text: str) -> dict[str, str]:
    out = {}
    for pat in EMAIL_STATE:
        for m in re.finditer(pat, text):
            jid = re.search(JOB_ID, m.group(0)).group(0)
            out.setdefault(jid, m.group(1))
    return out


def require_master() -> None:
    if not SSH_ALIAS:
        raise SshDown("no SSH host: pass --host or set SLURM_SSH_HOST")
    r = subprocess.run(["ssh", "-O", "check", SSH_ALIAS], capture_output=True, text=True)
    if r.returncode != 0:
        raise SshDown(f"the SSH master '{SSH_ALIAS}' is not running ({r.stderr.strip() or 'no socket'}). "
                      f"Open it yourself with `ssh -fN {SSH_ALIAS}` and rerun; this tool never logs in.")


def ssh(cmd: str) -> str:
    r = subprocess.run(["ssh", *SSH_OPTS, SSH_ALIAS, cmd], capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise RuntimeError(f"ssh {SSH_ALIAS} {cmd!r} failed: {r.stderr.strip()}")
    return r.stdout


def parse_sacct(text: str) -> dict[str, dict]:
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if not lines:
        return {}
    head = lines[0].split("|")
    jobs: dict[str, dict] = {}
    for ln in lines[1:]:
        row = dict(zip(head, ln.split("|")))
        base, _, step = row.get("JobID", "").partition(".")
        job = jobs.setdefault(base, {"steps": {}})
        if step:
            job["steps"][step] = row
        else:
            job.update(row)
    return jobs


def elapsed_s(e: str) -> int | None:
    m = re.fullmatch(r"(?:(\d+)-)?(?:(\d+):)?(\d+):(\d+)", e or "")
    if not m:
        return None
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return ((d * 24 + h) * 60 + mi) * 60 + s


def cond_evidence(c: dict, job: dict, log: list[str]) -> str | None:
    """Evidence string if every key in condition c holds, else None."""
    if "state" in c and not re.search(c["state"], job.get("State", "")):
        return None
    if "exit" in c and not re.search(c["exit"], job.get("ExitCode", "")):
        return None
    if "alloc" in c and not re.search(c["alloc"], " ".join(job.get(k, "") for k in ("Partition", "AllocTRES", "NodeList"))):
        return None
    el = elapsed_s(job.get("Elapsed", ""))
    if "min_elapsed" in c and (el is None or el < c["min_elapsed"]):
        return None
    if "max_elapsed" in c and (el is None or el > c["max_elapsed"]):
        return None
    if "log" in c:
        hit = next((ln for ln in log if re.search(c["log"], ln)), None)
        return None if hit is None else f"log line \"{hit.strip()[:160]}\""
    return f"sacct State={job.get('State')} ExitCode={job.get('ExitCode')} Elapsed={job.get('Elapsed')}"


def match(job: dict, log: list[str], patterns: list[dict]) -> list[tuple[dict, str]]:
    hits = []
    for p in patterns:
        ev = next((e for c in p["when"] if (e := cond_evidence(c, job, log))), None)
        if ev:
            hits.append((p, ev))
    return hits


def diagnose(jid: str | None, job: dict | None, log: list[str], patterns: list[dict], email_state: str | None) -> dict:
    job = job or {}
    if jid and not job.get("State"):
        return {"job_id": jid, "category": "unknown", "pattern": None, "resubmit": "no",
                "diagnosis": f"Unknown: job {jid} is not in the sacct output. Check the id; sacct only covers "
                             "this cluster and its retention window. Next step: confirm the id from the email."}
    hits = match(job, log, patterns)
    p, ev = hits[0] if hits else ({"id": None, "category": "unknown", "cause": "no known pattern matched",
                                   "fix": "read the last 40 log lines (rerun with --log-path auto)",
                                   "resubmit": "no"}, "none")
    node = job.get("NodeList", "") or "the node"
    fill = lambda s: s.replace("{node}", node).replace("{jobid}", jid or "")  # noqa: E731
    where = (f"job {jid} ({job.get('JobName', '?')}) ended {job.get('State')} with exit {job.get('ExitCode')} "
             f"after {job.get('Elapsed')} on {node} [{job.get('Partition', '?')}]") if jid else "the log"
    text = (f"{p['category'].capitalize()}: {fill(p['cause'])}. In {where}; evidence: {ev}. "
            f"Next step: {fill(p['fix'])} (resubmit: {p['resubmit']}).")
    want = EMAIL_TO_STATE.get((email_state or "").lower())
    if want and want not in job.get("State", ""):
        text += (f" Note: the email said '{email_state}' but sacct now says {job.get('State')}; "
                 "trust sacct, since emails can arrive tens of minutes late.")
    return {"job_id": jid, "name": job.get("JobName"), "state": job.get("State"),
            "exit_code": job.get("ExitCode"), "elapsed": job.get("Elapsed"), "nodes": job.get("NodeList"),
            "partition": job.get("Partition"), "category": p["category"], "pattern": p["id"],
            "cause": fill(p["cause"]), "evidence": ev, "next_step": fill(p["fix"]),
            "resubmit": p["resubmit"], "also_matched": [h[0]["id"] for h in hits[1:]],
            "email_state": email_state, "diagnosis": text}


def stdout_path(job: dict, jid: str) -> str | None:
    """The job's log path from sacct StdOut, with the common filename patterns expanded."""
    path = (job or {}).get("StdOut", "")
    if not path:
        return None
    base, _, task = jid.partition("_")
    for k, v in (("%j", jid), ("%A", base), ("%a", task), ("%x", job.get("JobName", "")), ("%%", "%")):
        path = path.replace(k, v)
    return path if "%" not in path else None


def read_log(spec: str | None, jid: str | None, job: dict | None = None) -> list[str]:
    if not spec:
        return []
    if spec == "auto" and jid and (path := stdout_path(job, jid)):
        return ssh(f"tail -n {LOG_TAIL_LINES} {shlex.quote(path)}").splitlines()
    if spec == "auto":
        out = ssh(f"p=$(scontrol show job -o {jid} | sed -n 's/.* StdOut=\\([^ ]*\\).*/\\1/p'); "
                  f"[ -n \"$p\" ] && tail -n {LOG_TAIL_LINES} \"$p\" || echo 'scontrol no longer knows job {jid}' >&2")
        return out.splitlines()
    local = Path(spec).expanduser()
    if local.is_file():
        return local.read_text(errors="replace").splitlines()[-LOG_TAIL_LINES:]
    return ssh(f"tail -n {LOG_TAIL_LINES} {shlex.quote(spec)}").splitlines()


def record_results(results: list[dict], jobs: dict[str, dict]) -> None:
    """Write each diagnosed job's cause into the resubmit ledger, if one is installed. Never fails the diagnosis."""
    if ledger is None:
        return
    path = ledger.ledger_path()
    for r in results:
        if not r.get("job_id") or not r.get("pattern"):
            continue  # unknown job id or log-only run: nothing to key on
        try:
            ledger.record_diagnosis(path, r["job_id"], r.get("name"), r["pattern"], r["category"],
                                    r["resubmit"], (jobs.get(r["job_id"]) or {}).get("Submit"))
        except (ledger.LedgerCorrupt, OSError) as e:
            print(f"slurm-diagnose: warn: not recorded in the resubmit ledger: {e}", file=sys.stderr)
            return


def notify(result: dict) -> None:
    esc = lambda s: (s or "").replace("\\", "\\\\").replace('"', '\\"')  # noqa: E731
    title = f"Job {result.get('job_id') or 'log'}: {result.get('state') or result['category']}"
    first = result["diagnosis"].split(". ")[0].rstrip(".") + "."
    subprocess.run(["osascript", "-e", f'display notification "{esc(first)}" with title "{esc(title)}"'],
                   capture_output=True, text=True)


def main(argv: list[str] | None = None) -> int:
    global SSH_ALIAS
    ap = argparse.ArgumentParser(prog="slurm-diagnose", description=__doc__.split("\n")[0])
    ap.add_argument("--host", default=SSH_ALIAS, help="SSH alias of the cluster (default: $SLURM_SSH_HOST)")
    ap.add_argument("input", nargs="*", help="job id(s), an email subject, or '-' (or nothing) to read an email body on stdin")
    ap.add_argument("--sacct-file", type=Path, help="saved `sacct -P` output; skips SSH for sacct")
    ap.add_argument("--log-path", help="local log file, a path on the cluster, or 'auto' (sacct StdOut, else scontrol)")
    ap.add_argument("--patterns", type=Path, default=PATTERNS_FILE)
    ap.add_argument("--notify", action="store_true", help="send a macOS notification per job (macOS only)")
    ap.add_argument("--json", action="store_true", help="print only the JSON block")
    ap.add_argument("--no-record", action="store_true", help="do not write the diagnosis to a resubmit ledger")
    a = ap.parse_args(argv)
    SSH_ALIAS = a.host
    read_stdin = a.input == ["-"] or (not a.input and not a.log_path)
    text = sys.stdin.read() if read_stdin else " ".join(a.input)
    ids, states = extract_ids(text), email_states(text)
    if not ids and not a.log_path:
        ap.error("no job id found (looked for Job_id=N, slurm.N, JobId=N, or a bare id)")
    if a.log_path and a.log_path != "auto" and len(ids) > 1:
        ap.error("an explicit --log-path needs exactly one job id; use --log-path auto for several")
    patterns = json.loads(a.patterns.read_text())["patterns"]
    remote_log = a.log_path and (a.log_path == "auto" or not Path(a.log_path).expanduser().is_file())
    try:
        if (ids and not a.sacct_file) or remote_log:
            require_master()
        if ids:
            raw = a.sacct_file.read_text() if a.sacct_file else ssh(
                f"sacct -j {','.join(ids)} --format={SACCT_FIELDS} -P")
            jobs = parse_sacct(raw)
            results = []
            for j in ids:
                try:
                    log, note = read_log(a.log_path, j, jobs.get(j)), None
                except RuntimeError as e:  # e.g. a job cancelled before it started has no log
                    log, note = [], str(e).splitlines()[-1][:200]
                r = diagnose(j, jobs.get(j), log, patterns, states.get(j))
                if note:
                    r["log_error"] = note
                    r["diagnosis"] += f" (Log not read: {note})"
                results.append(r)
            if not a.no_record:
                record_results(results, jobs)
        else:
            results = [diagnose(None, None, read_log(a.log_path, None), patterns, None)]
    except SshDown as e:
        print(f"slurm-diagnose: {e}", file=sys.stderr)
        return 3
    except (RuntimeError, subprocess.TimeoutExpired) as e:
        print(f"slurm-diagnose: {e}", file=sys.stderr)
        return 4
    if not a.json:
        for r in results:
            print(r["diagnosis"] + "\n")
    print(json.dumps({"jobs": results}, indent=2))
    if a.notify:
        if sys.platform != "darwin":
            print("slurm-diagnose: --notify needs macOS (osascript); skipped", file=sys.stderr)
        else:
            for r in results:
                notify(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
