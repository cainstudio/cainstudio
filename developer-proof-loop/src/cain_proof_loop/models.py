from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


VERDICTS = {"VERIFIED", "PARTIALLY_VERIFIED", "FAILED", "BLOCKED", "NOT_TESTED"}


@dataclass
class Finding:
    finding_id: str
    category: str
    severity: str
    confidence: str
    file: str
    line: int | None
    explanation: str
    evidence: str
    reproduction: str
    remediation: str
    independently_verified: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class CommandResult:
    command: list[str]
    status: str
    exit_code: int | None
    stdout: str
    stderr: str
    duration_seconds: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Baseline:
    repository: str
    commit_sha: str | None
    languages: list[str]
    project_types: list[str]
    checks: list[str]
    test_results: list[CommandResult] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
