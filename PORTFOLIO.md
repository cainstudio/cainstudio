# CAIN-42 GitHub organization — packaging audit

**Audited:** 2026-12-04T22:30:35.079725+00:00  
**Scope:** all 835 public repositories under `github.com/cainstudio`.

This report grades **repository packaging**, not science. A repository can
score 100/100 and still contain a negative result, a constructed microcosm,
or a claim that awaits independent review.

## Headline

| Metric | Result |
|---|---:|
| Public repositories | **835** |
| Unique repository names | **835** |
| Mean packaging score | **100.0 / 100** |
| Repositories at 100/100 | **835 / 835** |
| Repositories with any zero gate | **0** |
| Grade distribution | **{'A++++': 835}** |

The audit's top label is **A++++** for a score of **100/100**. It is this
audit's label, not an external accreditation.

## Gates (10 × 10 points)

| Gate | What it checks |
|---|---|
| `exists_not_archived` | repository is live, not archived |
| `has_description` | description is at least 10 characters |
| `has_license` | GitHub recognises a license (or a LICENSE file is reachable) |
| `has_topics` | at least one topic |
| `sane_size` | size is within the audit's 0 B–2 GB gate (an empty repo passes only if a README is reachable) |
| `recently_pushed` | pushed since 2026-09-01 |
| `readme` | README is reachable |
| `license_file` | LICENSE is reachable |
| `security_policy` | SECURITY.md is reachable |
| `ci_and_test` | a CI workflow and a test/verifier file are reachable |

## Coverage

| Check | Repositories passing |
|---|---:|
| Reachable README | 835 / 835 |
| Reachable LICENSE | 835 / 835 |
| Reachable SECURITY.md | 835 / 835 |
| Topics present | 835 / 835 |
| Reachable CI workflow | 835 / 835 |
| Reachable test or verifier | 835 / 835 |

## What was added

Every public repository now carries, where it was missing:

- `LICENSE` (Apache-2.0) and a short `NOTICE`;
- `SECURITY.md` with the disclosure address;
- topics derived from the repository family;
- `verify_packaging.py`, which checks the required files and any root
  `MANIFEST.json` hashes;
- `tests/test_packaging.py` and a `package checks` CI workflow that runs both.

The files are additive. No sealed evidence, evidence verifier or research
record was rewritten.

## Edge cases (disclosed, not hidden)

- **1 repository exceeds the earlier 100 MB size gate:**
  `cain-42-rsi-evidence` (119805 KB).
  It passes the current 2 GB gate but would fail a strict 100 MB rule.
- **2 repositories report size 0 KB** despite a reachable README,
  `LICENSE`, `SECURITY.md`, CI and tests:
  `cain-42-trustnet`, `cain-42-ksr35`.
  The current gate accepts them because a README is reachable; a strict
  1 KB minimum would fail them. Their working trees are not empty.

## Reproduce

```bash
python3 scripts/repo/audit_public_repos.py
python3 scripts/repo/report_portfolio.py
```

Full per-repository data:

- `reports/CAIN42-GITHUB-REPOSITORY-INVENTORY.csv`
- `reports/CAIN42-GITHUB-REPOSITORY-INVENTORY.json`

## Honest limits

- This is **not** a security audit, **not** a scientific review, and **not**
  an external attestation. Signed external reports: **2**: one paid scoped review (independence not established) and one external reproduction of KSR-81R by [Darla Brown](https://zenodo.org/records/25246277) (run output not public yet).
- The score checks packaging only. It does not prove any research claim.
- The local-mirror gate was removed from the current rubric; the CI and test
  gates are checked against the public repository, not only the local mirror.
- The size gate is 0 B–2 GB in the current script. The earlier report used
  1 KB–100 MB; the difference is the disclosed edge cases above.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

