# Architecture

## Four public stages

1. **Proofloop** discovers repository structure, languages, project types, test commands, commit identity, and limitations.
2. **Falsework** performs bounded deterministic static checks and emits structured findings with IDs, locations, evidence, confidence, reproduction, and remediation.
3. **Keystone** creates an isolated patch plan. Applying a patch requires an explicit finding ID and `--apply-approved`; no push or merge is possible.
4. **CAIN-42 verification** reruns analysis and tests, compares the original finding IDs, records regressions, and emits `VERIFIED`, `PARTIALLY_VERIFIED`, `FAILED`, or `NOT_TESTED`.

## Boundary

This candidate is standalone and has no imports from RSI-X, HEARTFORGE, CRYPTON, private CAIN core, or hosted services. Existing `cainwitness.scan_source` and `cain_verify` implementations were inspected as historical/public interface references; they are not bundled or copied into this candidate. Future adapters must remain optional and preserve the same evidence semantics.
