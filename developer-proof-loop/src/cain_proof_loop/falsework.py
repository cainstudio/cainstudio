from __future__ import annotations

import ast
import hashlib
import re
from pathlib import Path

from .models import Finding

SECRET = re.compile(r"(-----BEGIN [A-Z ]*PRIVATE KEY-----|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16})")


def _id(category: str, file: str, line: int | None, evidence: str) -> str:
    raw = f"{category}:{file}:{line}:{evidence}".encode()
    return "FF-" + hashlib.sha256(raw).hexdigest()[:12]


def _finding(category: str, severity: str, confidence: str, file: str, line: int | None,
             explanation: str, evidence: str, reproduction: str, remediation: str) -> Finding:
    return Finding(_id(category, file, line, evidence), category, severity, confidence, file, line,
                   explanation, evidence, reproduction, remediation)


def _python_findings(relative: str, text: str) -> list[Finding]:
    out: list[Finding] = []
    try:
        tree = ast.parse(text, filename=relative)
    except SyntaxError as exc:
        return [_finding("parse_error", "MEDIUM", "HIGH", relative, exc.lineno,
                         "The file does not parse as Python.", str(exc),
                         f"python -m py_compile {relative}", "Fix the syntax error and rerun the workflow.")]
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "eval":
            out.append(_finding("unsafe_dynamic_execution", "HIGH", "HIGH", relative, node.lineno,
                                "eval executes input as Python code and can execute unintended behavior.",
                                ast.get_source_segment(text, node) or "eval(...)",
                                f"Review {relative}:{node.lineno} with a controlled input.",
                                "Use a typed parser or ast.literal_eval for data-only expressions."))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "exec":
            out.append(_finding("unsafe_dynamic_execution", "HIGH", "HIGH", relative, node.lineno,
                                "exec executes arbitrary Python source.",
                                ast.get_source_segment(text, node) or "exec(...)",
                                f"Review {relative}:{node.lineno} with a controlled input.",
                                "Remove dynamic execution or isolate it in a dedicated sandbox."))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "run":
            for keyword in node.keywords:
                if keyword.arg == "shell" and isinstance(keyword.value, ast.Constant) and keyword.value.value is True:
                    out.append(_finding("shell_injection_risk", "HIGH", "HIGH", relative, node.lineno,
                                        "subprocess.run(shell=True) makes command construction sensitive to shell injection.",
                                        ast.get_source_segment(text, node) or "subprocess.run(..., shell=True)",
                                        f"Review command construction at {relative}:{node.lineno}.",
                                        "Pass an argument list with shell=False and validate inputs."))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in {"system", "popen"}:
            out.append(_finding("shell_injection_risk", "HIGH", "MEDIUM", relative, node.lineno,
                                "os.system/os.popen invoke a shell and require strict input controls.",
                                ast.get_source_segment(text, node) or f"os.{node.func.attr}(...)",
                                f"Review command construction at {relative}:{node.lineno}.",
                                "Use subprocess with an argument list and shell=False."))
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            if any(isinstance(child, ast.Pass) for child in node.body):
                out.append(_finding("swallowed_exception", "MEDIUM", "HIGH", relative, node.lineno,
                                    "A bare except/pass hides failures and makes verification unreliable.",
                                    "except: pass", f"Exercise the exception path at {relative}:{node.lineno}.",
                                    "Catch the expected exception, log context, and fail or return an explicit error."))
    return out


def analyze(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    root = root.resolve()
    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in {".git", ".venv", "venv", "node_modules", "__pycache__"} for part in path.parts):
            continue
        relative = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if SECRET.search(text):
            findings.append(_finding("secret_like_material", "CRITICAL", "HIGH", relative, None,
                                     "A private-key or credential-like pattern is present in source.",
                                     "Pattern detected; secret value intentionally withheld.",
                                     f"Inspect {relative} without printing secret contents.",
                                     "Remove the material, rotate it, and use a secret manager."))
        if path.suffix == ".py" and not path.name.startswith("test_"):
            findings.extend(_python_findings(relative, text))
    return sorted(findings, key=lambda item: ({"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}[item.severity],
                                               item.file, item.line or 0, item.finding_id))
