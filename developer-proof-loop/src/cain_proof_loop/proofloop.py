from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import time
from pathlib import Path

from .models import Baseline, CommandResult

IGNORED = {".git", ".venv", "venv", "node_modules", "__pycache__", ".tox", "dist", "build"}
LANGUAGES = {".py": "Python", ".js": "JavaScript", ".ts": "TypeScript", ".go": "Go", ".rs": "Rust", ".java": "Java"}


def _git_sha(root: Path) -> str | None:
    try:
        return subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            check=True, text=True, capture_output=True, timeout=5,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None


def _discover(root: Path) -> tuple[list[str], list[str]]:
    languages: set[str] = set()
    project_types: set[str] = set()
    for path in root.rglob("*"):
        if not path.is_file() or any(part in IGNORED for part in path.parts):
            continue
        language = LANGUAGES.get(path.suffix.lower())
        if language:
            languages.add(language)
        if path.name == "pyproject.toml":
            project_types.add("Python project")
        elif path.name in {"package.json", "package-lock.json"}:
            project_types.add("Node project")
        elif path.name == "Cargo.toml":
            project_types.add("Rust project")
        elif path.name == "go.mod":
            project_types.add("Go project")
    if (root / ".github" / "workflows").is_dir():
        project_types.add("GitHub Actions")
    return sorted(languages), sorted(project_types)


def _safe_test_commands(root: Path) -> list[list[str]]:
    commands: list[list[str]] = []
    if (root / "pytest.ini").exists() or (root / "pyproject.toml").exists() or list(root.rglob("test_*.py")):
        commands.append([sys.executable, "-m", "pytest", "-q"])
    package = root / "package.json"
    if package.exists():
        commands.append(["npm", "test", "--", "--if-present"])
    if (root / "go.mod").exists():
        commands.append(["go", "test", "./..."])
    return commands


def _run(command: list[str], root: Path, timeout: int) -> CommandResult:
    started = time.monotonic()
    try:
        proc = subprocess.run(
            command, cwd=root, text=True, capture_output=True, timeout=timeout,
            env={**os.environ, "CI": "1"},
        )
        status = "PASSED" if proc.returncode == 0 else "FAILED"
        return CommandResult(command, status, proc.returncode, proc.stdout[-12000:], proc.stderr[-12000:],
                             round(time.monotonic() - started, 3))
    except subprocess.TimeoutExpired as exc:
        return CommandResult(command, "TIMEOUT", None, str(exc.stdout or "")[-12000:], str(exc.stderr or "")[-12000:],
                             round(time.monotonic() - started, 3))
    except OSError as exc:
        return CommandResult(command, "NOT_AVAILABLE", None, "", f"{type(exc).__name__}: {exc}",
                             round(time.monotonic() - started, 3))


def establish_baseline(root: Path, run_tests: bool = True, timeout: int = 120) -> Baseline:
    root = root.resolve()
    languages, project_types = _discover(root)
    commands = _safe_test_commands(root) if run_tests else []
    results = [_run(command, root, timeout) for command in commands]
    limitations = []
    if not languages:
        limitations.append("No supported source language was detected.")
    if not commands:
        limitations.append("No supported test command was discovered; absence of tests is not treated as a defect.")
    if any(result.status == "NOT_AVAILABLE" for result in results):
        limitations.append("A discovered test runner was unavailable in this environment.")
    return Baseline(str(root), _git_sha(root), languages, project_types,
                    ["repository structure", "language/project discovery", "test discovery"] + [*map(
                        lambda command: " ".join(command), commands)], results, limitations)


def file_digest(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(p for p in root.rglob("*") if p.is_file() and not any(x in IGNORED for x in p.parts)):
        digest.update(path.relative_to(root).as_posix().encode())
        digest.update(path.read_bytes())
    return digest.hexdigest()
