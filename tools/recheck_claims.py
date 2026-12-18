#!/usr/bin/env python3
"""Rerun each claim's own checker at its pinned commit, from a clean checkout.

  python3 tools/recheck_claims.py --workdir DIR [--timeout 240] [--only ID,ID]

For every (repository, commit) in registry/claims.json whose verification_package
is a runnable command, this fetches exactly that commit into an empty folder
(no credentials, no caches, no files from any developer machine), runs the
command with a time limit and records the exit code, wall time and the last
output line. Results go to registry/rechecks/<date>.json.

A passing checker shows that the published files are intact and that the
study's own code reproduces its own numbers. It is an internal recheck by the
CAIN-42 team: it is not an independent replication and it does not show that
a claim is true.
"""
import argparse, datetime, hashlib, json, os, platform, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOT_RUNNABLE = ("http", "See ", "None yet")
# Checks that the START HERE block and VERIFICATION_STATUS.md point visitors to, beyond the claim checkers.
EXTRAS = [
    ("QUICK-KSR81R", "https://github.com/cainstudio/cain-43-independent-reproduction", "96d7f06a37d9faf884845b4f3979248e8bc5046f",
     "./VERIFY_QUICK.sh"),
    ("TAMPER-KSR81R", "https://github.com/cainstudio/cain-43-independent-reproduction", "96d7f06a37d9faf884845b4f3979248e8bc5046f",
     "printf ' ' >> data/sealed/KSR81R_RAW_RESULTS/seed_1000.json; if ./VERIFY_QUICK.sh >/dev/null; then echo TAMPER NOT DETECTED; exit 1; fi; "
     "git checkout -q -- data/sealed; rm cain/ksr81r/meta.py; if ./VERIFY_QUICK.sh >/dev/null; then echo MISSING FILE NOT DETECTED; exit 1; fi; "
     "echo REJECTED: changed sealed file and missing engine file"),
    ("REDTEAM", "https://github.com/cainstudio/cain-42-verifier-redteam", "a6f319b4e5063f53279ec377ddb251fcde335013", "python3 -I -B tamper.py"),
    ("ATLAS-MAIN", "https://github.com/cainstudio/cain42-rsi-evidence-atlas", "03e0cd712f3a5d23c97f66e418dd0f9010574535", "python3 -I -B tools/check_atlas.py"),
    ("ATLAS-PR8", "https://github.com/cainstudio/cain42-rsi-evidence-atlas", "2af3f55680742aaef210d6cbfaa4895d665593d6", "python3 -I -B tools/check_atlas.py"),
]


def sh(cmd, cwd, timeout, env, wrap=()):
    t = time.monotonic()
    try:
        p = subprocess.run([*wrap, "timeout", "-k", "5", str(timeout), "/usr/bin/time", "-f", "__WALL_SECONDS=%e",
                            "bash", "-c", cmd], cwd=cwd, capture_output=True, text=True, timeout=timeout + 7200, env=env)
        rc, out = p.returncode, p.stdout + p.stderr
        wall = [l for l in out.splitlines() if l.startswith("__WALL_SECONDS=")]
        out = "\n".join(l for l in out.splitlines()
                         if not l.startswith(("__WALL_SECONDS=", "Command exited with non-zero status", "Command terminated by signal")))
        if rc == 124:
            rc = "TIMEOUT"
        if wall:  # time the checker itself, not the wait for the shared lock
            return rc, float(wall[-1].split("=")[1]), out
    except subprocess.TimeoutExpired as e:
        rc, out = "TIMEOUT", ((e.stdout or b"") if isinstance(e.stdout, bytes) else (e.stdout or "").encode()).decode(errors="replace")
    return rc, round(time.monotonic() - t, 2), out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", required=True, help="empty scratch folder on disk")
    ap.add_argument("--timeout", type=int, default=240)
    ap.add_argument("--only", default="")
    ap.add_argument("--extras", action="store_true", help="run only the EXTRAS checks")
    ap.add_argument("--wrap", default="", help="command prefix for each checker, e.g. cain-heavy on a shared server")
    a = ap.parse_args()
    d = json.load(open(os.path.join(ROOT, "registry", "claims.json")))
    only = set(filter(None, a.only.split(",")))
    groups = {}
    for cid, repo, commit, cmd in EXTRAS if a.extras else []:
        if not only or cid in only:
            groups[(repo, commit, cmd)] = [cid]
    for c in [] if a.extras else d["claims"]:
        if only and c["claim_id"] not in only:
            continue
        cmd = c["verification_package"]
        if not c["repository"] or cmd.startswith(NOT_RUNNABLE):
            continue
        groups.setdefault((c["repository"], c["commit"], cmd), []).append(c["claim_id"])
    env = {"PATH": "/usr/local/bin:/usr/bin:/bin", "HOME": a.workdir, "LANG": "C.UTF-8", "PYTHONDONTWRITEBYTECODE": "1"}
    rows = []
    for (repo, commit, cmd), ids in groups.items():
        dest = os.path.join(a.workdir, commit[:12])
        shutil.rmtree(dest, ignore_errors=True)
        os.makedirs(dest)
        fetch = (f"git init -q . && git remote add origin {repo}.git && "
                 f"git -c protocol.version=2 fetch -q --depth 1 origin {commit} && git checkout -q FETCH_HEAD && git rev-parse HEAD")
        frc, _, fout = sh(fetch, dest, 600, env)  # fetch runs outside the lock
        row = {"claims": ids, "repository": repo, "commit": commit, "command": cmd, "timeout_s": a.timeout}
        if frc != 0 or fout.strip().splitlines()[-1:] != [commit]:
            row.update(result="FETCH FAILED", detail=fout.strip()[-300:])
        else:
            rc, secs, out = sh(cmd, dest, a.timeout, env, tuple(a.wrap.split()))
            lines = [l for l in out.splitlines() if l.strip()]
            row.update(result="PASS" if rc == 0 else ("TIMEOUT" if rc == "TIMEOUT" else "FAIL"), exit_code=rc,
                       seconds=secs, last_line=(lines[-1].strip()[:300] if lines else ""),
                       output_sha256=hashlib.sha256(out.encode()).hexdigest())
            if rc != 0:
                row["tail"] = "\n".join(lines[-8:])[-1200:]
        print(f"{row['result']:12} {row.get('seconds','-'):>7}  {repo.rsplit('/',1)[1]}@{commit[:7]}  {','.join(ids)}", flush=True)
        rows.append(row)
        shutil.rmtree(dest, ignore_errors=True)
    rec = {"date": datetime.date.today().isoformat(),
           "run_at_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "who": "CAIN-42 team (an AI agent session on the team's server); internal recheck, not independent",
           "environment": {"python": platform.python_version(), "machine": platform.machine(), "system": platform.platform(),
                           "cpus": os.cpu_count(), "network": "used only to fetch the pinned commit",
                           "limits": "time limit per checker as recorded in each row (timeout_s); 600 MB memory cap; low priority"},
           "results": rows}
    out = os.path.join(ROOT, "registry", "rechecks", f"{rec['date']}.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if (only or a.extras) and os.path.exists(out):
        old = json.load(open(out))
        mine = only or {r for row in rows for r in row["claims"]}
        keep = [r for r in old["results"] if not set(r["claims"]) & mine]
        rec["results"] = keep + rows
    json.dump(rec, open(out, "w"), indent=1)
    open(out, "a").write("\n")
    print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
