# 60-Second Quickstart

```bash
cd CAIN42_DEVELOPER_PROOF_LOOP
python3 -m venv .venv && . .venv/bin/activate
python3 -m pip install -e .
cain check examples/demo/repository --report markdown
```

Read the finding IDs, inspect the proposed diff, then approve only a patch you understand:

```bash
cain check examples/demo/repository --apply-approved --approve FF-REPLACE_ME
```

The CLI prints the actual finding ID. Re-run the command with that ID. The receipt records baseline, findings, patch approval/application, tests, and verification separately.
