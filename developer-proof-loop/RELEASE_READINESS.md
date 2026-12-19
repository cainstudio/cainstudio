# Release Readiness

## Ready locally

- Integrated CLI and four-stage orchestration.
- Structured receipts with SHA-256 integrity field.
- Synthetic successful and rejected-remediation demo.
- Focused tests: baseline, findings, stable IDs, approval-gated patching, missing-test disclosure, receipt parsing.
- Read-only GitHub Actions candidate.

## Blocking first public release

- Owner-approved license decision; the included `LICENSE` grants no rights.
- Package-content inspection with the existing fail-closed publication gate.
- Clean-environment installation matrix for Python 3.10–3.14.
- Independent review of action SHA pins and workflow threat model.
- Broader language support and dependency/security integrations.
- Explicit owner approval to publish package, repository, Action, or README changes.

No PyPI package, GitHub release, repository push, or external publication has occurred.
