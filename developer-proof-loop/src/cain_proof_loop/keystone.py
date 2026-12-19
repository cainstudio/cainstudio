from __future__ import annotations

import difflib
import hashlib
import re
from dataclasses import dataclass
from pathlib import Path

from .models import Finding

PROTECTED_PARTS = {".git", ".github", "secrets", "private", "credentials"}


@dataclass
class ProposedPatch:
    finding_id: str
    file: str
    before_sha256: str
    after_sha256: str
    diff: str
    explanation: str
    safe_to_apply: bool


def propose(root: Path, finding: Finding) -> ProposedPatch | None:
    path = (root / finding.file).resolve()
    try:
        path.relative_to(root.resolve())
        before = path.read_text(encoding="utf-8")
    except (OSError, ValueError, UnicodeDecodeError):
        return None
    after = before
    if finding.category == "unsafe_dynamic_execution" and "eval(" in before:
        after = before.replace("eval(", "ast.literal_eval(", 1)
        if "import ast\n" not in after:
            after = "import ast\n" + after
    elif finding.category == "shell_injection_risk":
        return ProposedPatch(finding.finding_id, finding.file, hashlib.sha256(before.encode()).hexdigest(),
                             hashlib.sha256(before.encode()).hexdigest(), "",
                             "No automatic patch is proposed for shell command construction.", False)
    else:
        return None
    if after == before:
        return None
    diff = "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                        fromfile=f"a/{finding.file}", tofile=f"b/{finding.file}"))
    safe = (
        not re.search(r"(\.\./|\.git|private|secret|credential)", finding.file, re.IGNORECASE)
        and not any(part.lower() in PROTECTED_PARTS for part in Path(finding.file).parts)
    )
    return ProposedPatch(finding.finding_id, finding.file, hashlib.sha256(before.encode()).hexdigest(),
                         hashlib.sha256(after.encode()).hexdigest(), diff,
                         "Replace data-only eval with ast.literal_eval and preserve the original file until approval.",
                         safe)


def apply_patch(root: Path, patch: ProposedPatch) -> bool:
    if not patch.safe_to_apply or not patch.diff:
        return False
    path = (root / patch.file).resolve()
    try:
        path.relative_to(root.resolve())
        before = path.read_text(encoding="utf-8")
    except (OSError, ValueError, UnicodeDecodeError):
        return False
    if hashlib.sha256(before.encode()).hexdigest() != patch.before_sha256:
        return False
    if "eval(" not in before:
        return False
    after = before.replace("eval(", "ast.literal_eval(", 1)
    if "import ast\n" not in after:
        after = "import ast\n" + after
    path.write_text(after, encoding="utf-8")
    return True
