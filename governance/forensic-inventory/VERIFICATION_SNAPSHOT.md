# CAIN-42 / cainstudio — Forensic verification snapshot

Snapshot date: 2026-12-18. Source: live GitHub API (account `cainstudio`) and the
atlas `CLAIMS_LEDGER.json` (schema `cain42-rsi-atlas-registry/1`). Every figure below
was re-measured, not copied from the earlier inventory.

## 1. Repository census (confirmed)

| figure | reported | measured | match |
|---|---:|---:|---|
| public repositories | 956 | **956** | ✓ |
| Python repositories | 913 | **913** | ✓ |
| licensing-gap repos (no license + NOASSERTION) | 75 | **75** | ✓ |
| repos with no license | 58 | **58** | ✓ |
| repos with NOASSERTION (dual MIT/CC-BY-4.0) | 17 | **17** | ✓ |
| Apache-2.0 / MIT | — | 858 / 23 | — |

The 17 NOASSERTION repos carry a **dual "MIT for code; CC-BY-4.0 for evidence/prose"**
license that GitHub's detector cannot auto-classify (hence NOASSERTION). This is the
"Research Reproduction License" referred to in the directive.

## 2. Claim census (confirmed)

`CLAIMS_LEDGER.json` has **814** claims across 7 classes:

| class | count | directive figure | match |
|---|---:|---:|---|
| 1 VERIFIED BOUNDED RSI | **0** | 0 | ✓ |
| 2 PARTIALLY VERIFIED RSI | **2** | 2 | ✓ |
| 3 SUPPORTING RSI MECHANISM | **203** | 203 | ✓ |
| 4 RELATED BUT NOT RSI | 147 | — | — |
| 5 INCONCLUSIVE | **172** | 172 | ✓ |
| 6 FAILED OR CONTRADICTED | **184** | 184 | ✓ |
| 7 UNTESTED OR BLOCKED | 49 | — | — |
| **class = null** | **57** | — | ✗ defect |

External reproduction: **1** engine (Darla Brown, KSR-81R). Independent scientific
replication of an RSI result: **0** (confirmed from `independent_reproductions` field:
289 claims `0`, 525 `null`, none > 0).

## 3. Discrepancies found (must be explained, not silently reconciled)

1. **57 of 814 claims have `class: null`** despite the profile README stating "every
   claim … placed in one of 7 classes." Their `class_basis` reads "rule-mapped from
   census classification" but the mapping produced null. This is a data-integrity
   defect in the ledger, not a census disagreement.
2. **Profile README is stale**: it says "757 claims from 954 repositories"; the live
   figures are **814 claims** and **956 repositories**. The README predates recent
   additions and must be updated (or the counts linked to the live ledger).
3. **Naming**: the directive and local notes refer to `cain-42-public-disclosure`; the
   actual repository is `cain42-public-disclosure` (no hyphen after `cain`). Functionally
   the same disclosure repo, but the exact name should be cited correctly.

## 4. Verdict

The directive's figures are **accurate** as of 2026-12-18. The two deviations are
(a) 57 unclassified claims in the ledger and (b) a stale profile README. Neither is a
census-scope disagreement; both are concrete defects to fix (see Priority 4).
