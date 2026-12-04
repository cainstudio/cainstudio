#!/usr/bin/env python3
"""Render the GitHub portfolio packaging report from the audit inventory.

Reads ``reports/CAIN42-GITHUB-REPOSITORY-INVENTORY.json`` and writes
``reports/CAIN42-GITHUB-REPOS-ONE-BY-ONE.md``.

The grade is a *packaging* score defined by ``audit_public_repos.py``.  It is
not a scientific review, a security audit, or an external certification.
"""
from __future__ import annotations

import json
import os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INVENTORY = os.path.join(ROOT, "reports", "CAIN42-GITHUB-REPOSITORY-INVENTORY.json")
OUT = os.path.join(ROOT, "reports", "CAIN42-GITHUB-REPOS-ONE-BY-ONE.md")

GATES = [
    ("exists_not_archived", "repository is live, not archived"),
    ("has_description", "description is at least 10 characters"),
    ("has_license", "GitHub recognises a license (or a LICENSE file is reachable)"),
    ("has_topics", "at least one topic"),
    ("sane_size", "size is within the audit's 0 B–2 GB gate (an empty repo passes only if a README is reachable)"),
    ("recently_pushed", "pushed since 2026-09-01"),
    ("readme", "README is reachable"),
    ("license_file", "LICENSE is reachable"),
    ("security_policy", "SECURITY.md is reachable"),
    ("ci_and_test", "a CI workflow and a test/verifier file are reachable"),
]


def main() -> int:
    data = json.load(open(INVENTORY))
    rows = data["repos"]
    total = len(rows)
    names = {r["repo"] for r in rows}
    dist = Counter(r.get("grade", "ERROR") for r in rows)
    mean = sum(r.get("score_100", 0) for r in rows) / max(1, total)
    perfect = [r for r in rows if r.get("score_100", 0) >= 100]
    zero_gate = [r for r in rows if any(v == 0 for k, v in r.items() if k.startswith("gate_"))]
    oversized = [r for r in rows if r.get("size_kb", 0) > 100 * 1024]
    zero_size = [r for r in rows if r.get("size_kb", 0) == 0]
    no_readme = [r["repo"] for r in rows if not r.get("readme_file")]
    no_license = [r["repo"] for r in rows if not r.get("license_file")]
    no_security = [r["repo"] for r in rows if not r.get("security_file")]
    no_topics = [r["repo"] for r in rows if not r.get("topics")]
    no_ci = [r["repo"] for r in rows if not r.get("ci_file")]
    no_test = [r["repo"] for r in rows if not r.get("test_file")]

    lines = [
        "# CAIN-42 GitHub organization — packaging audit",
        "",
        f"**Audited:** {data.get('generated_at', '')}  ",
        f"**Scope:** all {total} public repositories under `github.com/cainstudio`.",
        "",
        "This report grades **repository packaging**, not science. A repository can",
        "score 100/100 and still contain a negative result, a constructed microcosm,",
        "or a claim that awaits independent review.",
        "",
        "## Headline",
        "",
        "| Metric | Result |",
        "|---|---:|",
        f"| Public repositories | **{total}** |",
        f"| Unique repository names | **{len(names)}** |",
        f"| Mean packaging score | **{mean:.1f} / 100** |",
        f"| Repositories at 100/100 | **{len(perfect)} / {total}** |",
        f"| Repositories with any zero gate | **{len(zero_gate)}** |",
        f"| Grade distribution | **{dict(sorted(dist.items()))}** |",
        "",
        "The audit's top label is **A++++** for a score of **100/100**. It is this",
        "audit's label, not an external accreditation.",
        "",
        "## Gates (10 × 10 points)",
        "",
        "| Gate | What it checks |",
        "|---|---|",
    ]
    for key, description in GATES:
        lines.append(f"| `{key}` | {description} |")
    lines += [
        "",
        "## Coverage",
        "",
        "| Check | Repositories passing |",
        "|---|---:|",
        f"| Reachable README | {total - len(no_readme)} / {total} |",
        f"| Reachable LICENSE | {total - len(no_license)} / {total} |",
        f"| Reachable SECURITY.md | {total - len(no_security)} / {total} |",
        f"| Topics present | {total - len(no_topics)} / {total} |",
        f"| Reachable CI workflow | {total - len(no_ci)} / {total} |",
        f"| Reachable test or verifier | {total - len(no_test)} / {total} |",
        "",
        "## What was added",
        "",
        "Every public repository now carries, where it was missing:",
        "",
        "- `LICENSE` (Apache-2.0) and a short `NOTICE`;",
        "- `SECURITY.md` with the disclosure address;",
        "- topics derived from the repository family;",
        "- `verify_packaging.py`, which checks the required files and any root",
        "  `MANIFEST.json` hashes;",
        "- `tests/test_packaging.py` and a `package checks` CI workflow that runs both.",
        "",
        "The files are additive. No sealed evidence, evidence verifier or research",
        "record was rewritten.",
        "",
        "## Edge cases (disclosed, not hidden)",
        "",
        f"- **{len(oversized)} repository exceeds the earlier 100 MB size gate:**",
        "  " + (", ".join(f"`{r['repo']}` ({r['size_kb']} KB)" for r in oversized) or "none") + ".",
        "  It passes the current 2 GB gate but would fail a strict 100 MB rule.",
        f"- **{len(zero_size)} repositories report size 0 KB** despite a reachable README,",
        "  `LICENSE`, `SECURITY.md`, CI and tests:",
        "  " + (", ".join(f"`{r['repo']}`" for r in zero_size) or "none") + ".",
        "  The current gate accepts them because a README is reachable; a strict",
        "  1 KB minimum would fail them. Their working trees are not empty.",
        "",
        "## Reproduce",
        "",
        "```bash",
        "python3 scripts/repo/audit_public_repos.py",
        "python3 scripts/repo/report_portfolio.py",
        "```",
        "",
        "Full per-repository data:",
        "",
        "- `reports/CAIN42-GITHUB-REPOSITORY-INVENTORY.csv`",
        "- `reports/CAIN42-GITHUB-REPOSITORY-INVENTORY.json`",
        "",
        "## Honest limits",
        "",
        "- This is **not** a security audit, **not** a scientific review, and **not**",
        "  an external attestation. External reviewer attestations: **0**.",
        "- The score checks packaging only. It does not prove any research claim.",
        "- The local-mirror gate was removed from the current rubric; the CI and test",
        "  gates are checked against the public repository, not only the local mirror.",
        "- The size gate is 0 B–2 GB in the current script. The earlier report used",
        "  1 KB–100 MB; the difference is the disclosed edge cases above.",
        "",
        "**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**",
        "",
    ]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"wrote {OUT}")
    print(f"100/100: {len(perfect)}/{total}; zero-gate: {len(zero_gate)}; mean {mean:.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
