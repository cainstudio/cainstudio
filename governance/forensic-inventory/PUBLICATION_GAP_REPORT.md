# CAIN-42 / cainstudio — Publication Gap Report

Date: 2026-12-18. Data-derived from the 956-repo metadata inventory.

## 1. Gaps found

| gap | count | repositories (full list in `PUBLIC_REPOSITORY_CATALOG.csv`) |
|---|---|---|
| Missing license | **58** | e.g. `cain42-rsi`, `cain42-ksr84`–`ksr92`, `cain42-rsi-lineage1/2/3`, `cain42-meta-evolution-…`, `cain42-seqrec-1-self-training`, `cain42-recursive-self-improvement-proof`, `cain43-genesis`, `cain43-ksr113-124`, `cain42-compound-engine`, `cain42-negative-lineage`, `cain42-public-disclosure`, `cain-42-master-evidence`, `cain-42-agi-rsi-portal`, `cain-42-ksr-lineage-71-to-81r`, `cain-42-ksr80-forensic-reconstruction`, `cain-42-ksr81r-blinded-novelty-review`, … |
| NOASSERTION license | 17 | see catalog |
| No description | **2** | `CAIN-42-Enterprise-Trust`, `verified-` |
| Empty repository | **1** | `verified-` (0 bytes, no description, no license) |
| No releases/tags | most (not enumerated) | release discipline is inconsistent across the org |

## 2. Interpretation

1. **Licensing is the largest gap.** 58 repos with no license are legally
   "all rights reserved" by default, which conflicts with the open-research posture
   and makes them un-reusable by outside researchers. This must be fixed (with the
   IP review in `IP_EXPOSURE_REVIEW.md` clearing each one first).
2. **`verified-` is junk.** An empty, undescribed, unlicensed repo. It should be
   archived or deleted only with explicit human approval.
3. **`CAIN-42-Enterprise-Trust`** has no description; add one (it is a Phase-2 naming
   candidate under the new identity).
4. **Release/tag discipline** is inconsistent; the 18-project portfolio (Phase 4)
   should adopt `CHANGELOG` + semver tags + SHA-256 manifests as a baseline for the
   projects that are actual software.

## 3. Proposed remediation order

1. (blocking) IP review of the 19 sensitive-name repos → then license the 58.
2. Add descriptions to the 2 undescribed repos.
3. Archive `verified-` (approval required).
4. Roll out release/tag/manifest conventions to the 18 portfolio projects only
   (not all 956 — that would be noise).
