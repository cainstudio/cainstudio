from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .falsework import analyze
from .models import Baseline, Finding
from .proofloop import establish_baseline, file_digest


@dataclass
class Verification:
    verdict: str
    original_findings_addressed: bool
    tests_passed: bool | None
    regressions: list[str]
    limitations: list[str]
    source_digest: str

    def to_dict(self) -> dict:
        return {
            "verdict": self.verdict,
            "original_findings_addressed": self.original_findings_addressed,
            "tests_passed": self.tests_passed,
            "regressions": self.regressions,
            "limitations": self.limitations,
            "source_digest": self.source_digest,
        }


def verify(root: Path, baseline: Baseline, original: list[Finding], timeout: int = 120) -> Verification:
    current = analyze(root)
    # IDs include evidence text, so a bad remediation that merely changes
    # eval() to exec() must still count as the original risk remaining.
    original_keys = {(item.category, item.file, item.line) for item in original}
    current_keys = {(item.category, item.file, item.line) for item in current}
    remaining = sorted(original_keys & current_keys)
    after = establish_baseline(root, run_tests=True, timeout=timeout)
    before_statuses = [item.status for item in baseline.test_results]
    after_statuses = [item.status for item in after.test_results]
    tests_passed = None if not after.test_results else all(status == "PASSED" for status in after_statuses)
    regressions = []
    if any(status == "PASSED" for status in before_statuses) and any(status != "PASSED" for status in after_statuses):
        regressions.append("A previously passing baseline command is no longer passing.")
    limitations = list(after.limitations)
    if remaining:
        limitations.append(f"{len(remaining)} original finding location(s) remain.")
    if tests_passed is None:
        verdict = "NOT_TESTED"
    elif regressions:
        verdict = "FAILED"
    elif remaining:
        verdict = "PARTIALLY_VERIFIED"
    elif tests_passed:
        verdict = "VERIFIED"
    else:
        verdict = "FAILED"
    return Verification(verdict, not remaining, tests_passed, regressions, limitations, file_digest(root))
