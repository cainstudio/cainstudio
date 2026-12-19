from __future__ import annotations

import hashlib
import json
import subprocess
import uuid
from datetime import datetime, timezone
from pathlib import Path

from . import __version__
from .falsework import analyze
from .keystone import ProposedPatch, apply_patch, propose
from .proofloop import establish_baseline, file_digest
from .verify import verify


def run(root: Path, report_dir: Path, apply_approved: bool = False, approved_ids: set[str] | None = None,
        run_tests: bool = True) -> dict:
    root = root.resolve()
    report_dir.mkdir(parents=True, exist_ok=True)
    run_id = "proof-" + uuid.uuid4().hex[:16]
    source_digest_before = file_digest(root)
    baseline = establish_baseline(root, run_tests=run_tests)
    findings = analyze(root)
    patches: list[ProposedPatch] = [patch for finding in findings if (patch := propose(root, finding))]
    applied: list[str] = []
    if apply_approved:
        approved_ids = approved_ids or set()
        for patch in patches:
            if patch.finding_id in approved_ids and apply_patch(root, patch):
                applied.append(patch.finding_id)
    verification = verify(root, baseline, findings, timeout=120) if applied else None
    receipt = {
        "run_id": run_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "repository": str(root),
        "commit_sha": baseline.commit_sha,
        "stages": {
            "proofloop": {"status": "COMPLETED", "baseline": baseline.to_dict()},
            "falsework": {"status": "COMPLETED", "findings": [item.to_dict() for item in findings]},
            "keystone": {
                "status": "APPLIED" if applied else "PLAN_ONLY",
                "approval_required": bool(patches),
                "approved_ids": sorted(approved_ids or set()),
                "applied_ids": applied,
                "patches": [
                    {
                        **patch.__dict__,
                        "patch_sha256": hashlib.sha256(patch.diff.encode()).hexdigest(),
                    }
                    for patch in patches
                ],
            },
            "cain_verification": {"status": "COMPLETED" if verification else "NOT_TESTED",
                                  "result": verification.to_dict() if verification else None},
        },
        "tool_version": __version__,
        "source_digest_before": source_digest_before,
        "source_digest_after": file_digest(root),
        "limitations": [
            "Static analysis is bounded and cannot prove absence of defects.",
            "No source is uploaded by this local workflow.",
            "No automatic push, merge, or publication is performed.",
        ],
    }
    canonical = json.dumps(receipt, sort_keys=True, separators=(",", ":")).encode()
    receipt["receipt_sha256"] = hashlib.sha256(canonical).hexdigest()
    path = report_dir / f"{run_id}.json"
    path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return receipt
