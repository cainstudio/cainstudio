# CAIN-42 Developer Proof Loop

**PROVE YOUR REPOSITORY. FIND WHAT IS WRONG. FIX WHAT MATTERS. VERIFY THE RESULT.**

Proofloop, Falsework, Keystone, and CAIN-42 are one free, local-first developer workflow:

```text
PROOFLOOP: baseline -> FALSEWORK: findings -> KEYSTONE: approved patch -> CAIN-42: verification
```

## Try it locally

This is an unpublished release candidate; no PyPI package is claimed.

```bash
cd CAIN42_DEVELOPER_PROOF_LOOP
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -e .
cain check examples/demo/repository
```

The default scan is non-destructive, requires no account, and does not upload source code. It writes a JSON receipt under `.cain-proof-loop/`.

To apply only an explicitly approved safe patch:

```bash
cain check examples/demo/repository --apply-approved --approve FINDING_ID
```

The current candidate supports Python static checks, baseline test discovery, controlled `eval` remediation, and evidence receipts. It does not prove absence of vulnerabilities, replace a security review, or automatically push/merge changes.

## Status

This is a local release candidate pending owner-approved licensing, package publication, and release review. See `RELEASE_READINESS.md`, `SECURITY.md`, and `ARCHITECTURE.md`.

Scientific disclosures: **AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
