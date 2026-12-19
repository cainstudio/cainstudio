import json
from pathlib import Path

from cain_proof_loop.falsework import analyze
from cain_proof_loop.keystone import apply_patch, propose
from cain_proof_loop.proofloop import establish_baseline
from cain_proof_loop.receipt import verify_receipt
from cain_proof_loop.workflow import run


def make_repo(tmp_path: Path, body: str, with_test: bool = True) -> Path:
    (tmp_path / "app.py").write_text(body, encoding="utf-8")
    if with_test:
        (tmp_path / "test_app.py").write_text("def test_ok():\n    assert True\n", encoding="utf-8")
    return tmp_path


def test_clean_repository_has_no_false_positive(tmp_path):
    root = make_repo(tmp_path, "def add(a, b):\n    return a + b\n")
    assert analyze(root) == []


def test_falsework_finds_eval_with_stable_id(tmp_path):
    root = make_repo(tmp_path, "def parse(value):\n    return eval(value)\n")
    first = analyze(root)
    second = analyze(root)
    assert first[0].category == "unsafe_dynamic_execution"
    assert first[0].finding_id == second[0].finding_id


def test_keystone_patch_is_explicit_and_confined(tmp_path):
    root = make_repo(tmp_path, "def parse(value):\n    return eval(value)\n")
    finding = analyze(root)[0]
    patch = propose(root, finding)
    assert patch and patch.safe_to_apply and "literal_eval" in patch.diff
    assert apply_patch(root, patch)
    assert "literal_eval" in (root / "app.py").read_text()


def test_failed_remediation_is_not_verified(tmp_path):
    root = make_repo(tmp_path, "def parse(value):\n    return eval(value)\n")
    receipt = run(root, tmp_path / "reports", apply_approved=False)
    assert receipt["stages"]["cain_verification"]["status"] == "NOT_TESTED"


def test_successful_remediation_verifies(tmp_path):
    root = make_repo(tmp_path, "def parse(value):\n    return eval(value)\n")
    finding = analyze(root)[0]
    receipt = run(root, tmp_path / "reports", apply_approved=True, approved_ids={finding.finding_id})
    assert receipt["stages"]["cain_verification"]["result"]["verdict"] == "VERIFIED"


def test_missing_tests_is_limitation_not_defect(tmp_path):
    root = make_repo(tmp_path, "def add(a, b):\n    return a + b\n", with_test=False)
    baseline = establish_baseline(root)
    assert baseline.test_results == []
    assert any("absence of tests" in item for item in baseline.limitations)


def test_receipt_is_machine_readable(tmp_path):
    root = make_repo(tmp_path, "def add(a, b):\n    return a + b\n")
    receipt = run(root, tmp_path / "reports")
    loaded = json.loads((tmp_path / "reports" / f"{receipt['run_id']}.json").read_text())
    assert loaded["run_id"] == receipt["run_id"]
    assert loaded["receipt_sha256"]
    assert verify_receipt(tmp_path / "reports" / f"{receipt['run_id']}.json")
    loaded["run_id"] = "tampered"
    (tmp_path / "reports" / "tampered.json").write_text(json.dumps(loaded))
    assert not verify_receipt(tmp_path / "reports" / "tampered.json")


def test_patch_does_not_escape_repository(tmp_path):
    root = make_repo(tmp_path, "def parse(value):\n    return eval(value)\n")
    finding = analyze(root)[0]
    finding.file = "../outside.py"
    assert propose(root, finding) is None


def test_shell_injection_has_no_automatic_patch(tmp_path):
    root = make_repo(tmp_path, "import subprocess\nsubprocess.run(user_input, shell=True)\n")
    finding = analyze(root)[0]
    patch = propose(root, finding)
    assert patch is not None
    assert patch.safe_to_apply is False
    assert not apply_patch(root, patch)


def test_protected_directory_patch_is_rejected(tmp_path):
    protected = tmp_path / ".github"
    protected.mkdir()
    path = protected / "workflow.py"
    path.write_text("def parse(value):\n    return eval(value)\n")
    finding = analyze(tmp_path)[0]
    patch = propose(tmp_path, finding)
    assert patch and not patch.safe_to_apply
    assert not apply_patch(tmp_path, patch)
