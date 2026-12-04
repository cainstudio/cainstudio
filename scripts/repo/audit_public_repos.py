#!/usr/bin/env python3
"""Audit every public repository under the `cainstudio` GitHub account.

Read-only. Uses the public GitHub API for metadata and raw.githubusercontent.com
for README / LICENSE / SECURITY probes. Writes:
  reports/CAIN42-GITHUB-REPOSITORY-INVENTORY.csv
  reports/CAIN42-GITHUB-REPOSITORY-INVENTORY.json

Usage:
  python3 scripts/repo/audit_public_repos.py
  python3 scripts/repo/audit_public_repos.py --limit 20   # smoke test
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

OWNER = "cainstudio"
LOCAL_MIRROR = "/root/cain-github-public"
REPORT_DIR = "reports"
UA = {"User-Agent": "cain-42-repo-audit", "Accept": "application/vnd.github+json"}


def get_json(url: str):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch_repos() -> list[dict]:
    """All public repositories, deduplicated.

    ``sort=updated`` shifts entries between pages while a run is in progress,
    which duplicated two repositories and could skip others.  ``full_name`` is
    stable, the id key removes any residual duplicate, and a short page ends the
    walk.
    """
    by_id: dict[int, dict] = {}
    page = 1
    while page <= 30:
        batch = get_json(
            f"https://api.github.com/users/{OWNER}/repos"
            f"?per_page=100&page={page}&sort=full_name&direction=asc"
        )
        if not batch:
            break
        for repo in batch:
            by_id[repo["id"]] = repo
        if len(batch) < 100:
            break
        page += 1
    return sorted(by_id.values(), key=lambda r: r["full_name"].lower())


def head(url: str) -> int:
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "cain-42-repo-audit"})
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def first_200(repo: str, branch: str, candidates: list[str]) -> tuple[bool, str]:
    for c in candidates:
        if head(f"https://raw.githubusercontent.com/{OWNER}/{repo}/{branch}/{c}") == 200:
            return True, c
    return False, ""


def local_info(repo: str) -> dict:
    d = os.path.join(LOCAL_MIRROR, repo)
    if not os.path.isdir(os.path.join(d, ".git")):
        return {"local_mirror": False}
    def has(p): return os.path.exists(os.path.join(d, p))
    wf = []
    for root in (".github/workflows",):
        p = os.path.join(d, root)
        if os.path.isdir(p):
            wf += [f for f in os.listdir(p) if f.endswith((".yml", ".yaml"))]
    tests = 0
    for base, _dirs, files in os.walk(os.path.join(d, "tests")):
        tests += sum(1 for f in files if f.startswith("test_") and f.endswith(".py"))
    verifiers = 0
    for base, dirs, files in os.walk(d):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__")]
        verifiers += sum(1 for f in files if f.startswith("verify") and f.endswith(".py"))
    dirty = len([x for x in subprocess.run(["git", "-C", d, "status", "--porcelain"],
                                           capture_output=True, text=True).stdout.splitlines() if x.strip()])
    return {
        "local_mirror": True, "local_readme": has("README.md"),
        "local_license": has("LICENSE") or has("LICENSE.md"),
        "local_ci": len(wf), "local_tests": tests, "local_verifiers": verifiers,
        "local_dirty": dirty,
    }


def gate_rows(repo: dict) -> dict:
    name, branch = repo["name"], repo.get("default_branch", "main")
    readme, readme_file = first_200(name, branch, ["README.md", "README.rst", "README.txt", "readme.md"])
    lic, lic_file = first_200(name, branch, ["LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"])
    sec, sec_file = first_200(name, branch, ["SECURITY.md", ".github/SECURITY.md"])
    ci, ci_file = first_200(name, branch, [
        ".github/workflows/package-checks.yml", ".github/workflows/ci.yml",
        ".github/workflows/verify.yml",
    ])
    test, test_file = first_200(name, branch, [
        "tests/test_packaging.py", "verify_packaging.py", "tests/test_public.py",
        "verify_offline.py",
    ])
    li = local_info(name)

    gates = {
        "exists_not_archived": 10 if not repo.get("archived") else 0,
        "has_description": 10 if len(repo.get("description") or "") >= 10 else 0,
        "has_license": 10 if (repo.get("license") or lic) else 0,
        "has_topics": 10 if repo.get("topics") else 0,
        "sane_size": 10 if (0 <= repo["size"] <= 2 * 1024 * 1024 and (repo["size"] > 0 or readme)) else 0,
        "recently_pushed": 10 if repo["pushed_at"][:10] >= "2026-09-01" else 0,
        "readme": 10 if readme else 0,
        "license_file": 10 if lic else 0,
        "security_policy": 10 if sec else 0,
        "ci_and_test": 10 if (ci and test) else 0,
    }
    score = sum(gates.values())
    if score >= 100: g = "A++++"
    elif score >= 95: g = "A+++"
    elif score >= 90: g = "A++"
    elif score >= 85: g = "A+"
    elif score >= 80: g = "A"
    elif score >= 75: g = "B+"
    elif score >= 70: g = "B"
    elif score >= 65: g = "B-"
    elif score >= 60: g = "C+"
    elif score >= 55: g = "C"
    elif score >= 50: g = "C-"
    elif score >= 45: g = "D+"
    elif score >= 40: g = "D"
    else: g = "F"
    return {
        "repo": name, "url": repo["html_url"], "description": repo.get("description") or "",
        "size_kb": repo["size"], "pushed_at": repo["pushed_at"], "archived": repo.get("archived"),
        "license": (repo.get("license") or {}).get("spdx_id") or "",
        "topics": ";".join(repo.get("topics") or []), "stars": repo["stargazers_count"],
        "open_issues": repo["open_issues_count"], "default_branch": branch,
        "readme_file": readme_file, "license_file": lic_file, "security_file": sec_file,
        "ci_file": ci_file, "test_file": test_file,
        "local_mirror": li.get("local_mirror", False), "local_ci": li.get("local_ci", 0),
        "local_tests": li.get("local_tests", 0), "local_verifiers": li.get("local_verifiers", 0),
        "local_dirty": li.get("local_dirty", 0),
        **{f"gate_{k}": v for k, v in gates.items()},
        "score_100": score, "grade": g,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    repos = fetch_repos()
    if args.limit:
        repos = repos[:args.limit]
    print(f"auditing {len(repos)} public repositories...", file=sys.stderr)
    rows = []
    with ThreadPoolExecutor(max_workers=32) as ex:
        futs = {ex.submit(gate_rows, r): r for r in repos}
        for i, fut in enumerate(as_completed(futs), 1):
            try:
                rows.append(fut.result())
            except Exception as e:
                r = futs[fut]
                rows.append({"repo": r["name"], "url": r["html_url"], "grade": "ERROR", "score_100": 0, "error": str(e)})
            if i % 50 == 0:
                print(f"  {i}/{len(repos)}", file=sys.stderr)
    rows.sort(key=lambda x: (x.get("score_100", 0), x["repo"]), reverse=True)
    os.makedirs(REPORT_DIR, exist_ok=True)
    csv_path = os.path.join(REPORT_DIR, "CAIN42-GITHUB-REPOSITORY-INVENTORY.csv")
    with open(csv_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    json_path = os.path.join(REPORT_DIR, "CAIN42-GITHUB-REPOSITORY-INVENTORY.json")
    with open(json_path, "w") as f:
        json.dump({"generated_at": datetime.now(timezone.utc).isoformat(),
                   "owner": OWNER, "count": len(rows), "repos": rows}, f, indent=2)
    dist = {}
    for r in rows:
        dist[r.get("grade", "ERROR")] = dist.get(r.get("grade", "ERROR"), 0) + 1
    print(f"wrote {csv_path} and {json_path}")
    print("grade distribution:", dict(sorted(dist.items())))
    print("mean score:", round(sum(r.get("score_100", 0) for r in rows) / max(1, len(rows)), 1))
    print("A++++ (100):", sum(1 for r in rows if r.get("score_100", 0) >= 100))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
