from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .workflow import run


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="cain", description="CAIN-42 Developer Proof Loop")
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="PROVE -> FIND -> FIX -> VERIFY")
    check.add_argument("path", type=Path)
    check.add_argument("--report", choices=("json", "markdown"), default="json")
    check.add_argument("--report-dir", type=Path, default=Path(".cain-proof-loop"))
    check.add_argument("--no-fix", action="store_true", help="Only establish baseline and findings.")
    check.add_argument("--approve", action="append", default=[], metavar="FINDING_ID",
                       help="Explicitly approve a finding for the safe Keystone patch.")
    check.add_argument("--apply-approved", action="store_true",
                       help="Apply only explicitly approved safe patches; never pushes or merges.")
    args = parser.parse_args(argv)
    if args.command != "check":
        return 2
    if args.apply_approved and args.no_fix:
        parser.error("--apply-approved cannot be combined with --no-fix")
    receipt = run(args.path, args.report_dir, apply_approved=args.apply_approved,
                  approved_ids=set(args.approve), run_tests=True)
    verification = receipt["stages"]["cain_verification"]
    print("PROOFLOOP: BASELINE")
    print(f"  repository: {receipt['repository']}")
    print(f"  commit: {receipt['commit_sha'] or 'not a git repository'}")
    print("FALSEWORK: FINDINGS")
    findings = receipt["stages"]["falsework"]["findings"]
    print(f"  findings: {len(findings)}")
    for finding in findings:
        print(f"  {finding['finding_id']} {finding['severity']} {finding['file']}:{finding['line'] or '?'}")
    print("KEYSTONE: REMEDIATION PLAN")
    print(f"  patches: {len(receipt['stages']['keystone']['patches'])}")
    print(f"  applied: {len(receipt['stages']['keystone']['applied_ids'])}")
    print("CAIN-42: VERIFICATION")
    print(f"  verdict: {verification['result']['verdict'] if verification['result'] else 'NOT_TESTED'}")
    print(f"EVIDENCE: RECEIPT {args.report_dir / (receipt['run_id'] + '.json')}")
    if args.report == "markdown":
        md = args.report_dir / f"{receipt['run_id']}.md"
        md.write_text(f"# CAIN-42 Proof Receipt `{receipt['run_id']}`\n\n"
                      f"- Findings: {len(findings)}\n"
                      f"- Applied patches: {len(receipt['stages']['keystone']['applied_ids'])}\n"
                      f"- Verdict: {verification['result']['verdict'] if verification['result'] else 'NOT_TESTED'}\n",
                      encoding="utf-8")
    result = verification["result"]
    return 0 if result and result["verdict"] == "VERIFIED" else 1 if args.apply_approved else 0


if __name__ == "__main__":
    raise SystemExit(main())
