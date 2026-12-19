from __future__ import annotations

import shutil
import tempfile
from pathlib import Path

from cain_proof_loop.falsework import analyze
from cain_proof_loop.proofloop import establish_baseline
from cain_proof_loop.verify import verify
from cain_proof_loop.workflow import run


SOURCE = """def parse_value(value):\n    return eval(value)\n\n\ndef safe_add(left, right):\n    return left + right\n"""
TEST = """from app import safe_add\n\n\ndef test_safe_add():\n    assert safe_add(2, 3) == 5\n"""


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="cain-proof-demo-") as temp:
        root = Path(temp)
        (root / "app.py").write_text(SOURCE)
        (root / "test_app.py").write_text(TEST)
        finding = analyze(root)[0]
        print(f"BASELINE finding: {finding.finding_id} {finding.category}")
        success = run(root, root / "receipts", apply_approved=True, approved_ids={finding.finding_id})
        print("SUCCESS verdict:", success["stages"]["cain_verification"]["result"]["verdict"])

        failed_root = root / "failed"
        failed_root.mkdir()
        (failed_root / "app.py").write_text(SOURCE)
        (failed_root / "test_app.py").write_text(TEST)
        baseline = establish_baseline(failed_root)
        original = analyze(failed_root)
        # A deliberately bad remediation changes unrelated code but leaves the
        # original risk in place. CAIN-42 must reject it.
        (failed_root / "app.py").write_text(SOURCE + "\nunused = 1\n")
        rejected = verify(failed_root, baseline, original)
        print("REJECTED remediation verdict:", rejected.verdict)


if __name__ == "__main__":
    main()
