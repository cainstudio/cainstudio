#!/usr/bin/env python3
"""Record what each evidence repository's GitHub Actions really check, and their latest result.

  python3 tools/audit_workflows.py      needs the GitHub CLI (gh), signed in; reads only

Writes registry/workflow_audit.json. For every repository in registry/claims.json plus the
verification repositories named below, it lists the workflow files, the commands their steps
run, the latest run on the default branch, and whether that run tested the current head.

A workflow is labelled "packaging only" when every step only checks required files, manifest
hashes or the repository's own unit tests. Such a pass says nothing about a scientific result.
"""
import base64, datetime, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTRA = ["cainstudio/cain-43-independent-reproduction", "cainstudio/cain-42-verifier-kits",
         "cainstudio/cain-42-verifier-redteam", "cainstudio/cain42-rsi-evidence-atlas",
         "cainstudio/cain-42-rsi-corrections", "cainstudio/cain-42-rsi-limitations",
         "cainstudio/cain-42-operational-incidents", "cainstudio/cain-42-real-workload-evidence",
         "cainstudio/cain42-ksr81r-evidence", "cainstudio/cain-42-external-review-ledger", "cainstudio/cainstudio"]
PACKAGING = re.compile(r"^(python3? (-\S+ )*verify_packaging\.py|python3? -m unittest\b.*|pip install .*)$")


def gh(path):
    p = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    return json.loads(p.stdout) if p.returncode == 0 else None


def main():
    d = json.load(open(os.path.join(ROOT, "registry", "claims.json")))
    repos = sorted({c["repository"].split("github.com/")[1] for c in d["claims"] if c["repository"]} | set(EXTRA))
    rows = []
    for r in repos:
        meta = gh(f"repos/{r}") or {}
        branch = meta.get("default_branch", "main")
        head = (gh(f"repos/{r}/commits/{branch}") or {}).get("sha")
        files = gh(f"repos/{r}/contents/.github/workflows") or []
        wfs = []
        for f in files if isinstance(files, list) else []:
            body = base64.b64decode((gh(f["url"].split("api.github.com/")[1]) or {}).get("content", "")).decode(errors="replace")
            cmds = [m.strip() for m in re.findall(r"^\s*(?:-\s*)?run:\s*(.+)$", body, flags=re.M)]
            wfs.append({"file": f["name"], "commands": cmds,
                        "kind": "packaging only" if cmds and all(PACKAGING.match(c) for c in cmds) else
                                ("no commands" if not cmds else "runs evidence checks")})
        runs = (gh(f"repos/{r}/actions/runs?branch={branch}&per_page=1") or {}).get("workflow_runs", [])
        last = runs[0] if runs else None
        rows.append({"repository": f"https://github.com/{r}", "default_branch": branch, "head": head,
                     "license": (meta.get("license") or {}).get("spdx_id"),
                     "has_security_md": gh(f"repos/{r}/contents/SECURITY.md") is not None,
                     "actions_enabled": (gh(f"repos/{r}/actions/permissions") or {}).get("enabled"),
                     "workflows": wfs,
                     "latest_run": None if not last else {
                         "workflow": last["name"], "conclusion": last["conclusion"], "status": last["status"],
                         "sha": last["head_sha"], "date": last["created_at"], "url": last["html_url"],
                         "tested_current_head": last["head_sha"] == head}})
        print(r, len(wfs), last and last["conclusion"], file=sys.stderr)
    out = {"date": datetime.date.today().isoformat(), "how": "python3 tools/audit_workflows.py (GitHub API, read only)",
           "repositories": rows}
    with open(os.path.join(ROOT, "registry", "workflow_audit.json"), "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
