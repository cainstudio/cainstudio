# CAIN-42 / cainstudio — Organization Forensic Inventory

Date: 2026-12-18. Scope: read-only inventory of the public GitHub account
`github.com/cainstudio` (account type **User**, display name "Vincent Noriega",
created 2026-08-11). No repository was renamed, deleted, archived, transferred, or
rewritten during this inventory.

## 1. Scale

| metric | value |
|---|---|
| public repositories | **956** |
| archived | 0 |
| forks | 0 |
| private | 0 (this account is all-public) |
| primary language | Python (913) |
| license coverage | Apache-2.0 858 · MIT 23 · NOASSERTION 17 · **none 58** |
| repos with no description | 2 |
| total stored size | ≈ 867 MB (GitHub `size` KB sum) |

## 2. Repository classification (name/description-level)

| category | count | meaning |
|---|---:|---|
| other | 247 | unclassified by keyword (needs per-repo review) |
| ksr | 153 | KSR-numbered research packages |
| a75-agentic-review | 150 | "agentic-75" product/paradigm review packages |
| study-experiment | 148 | named studies/experiments (seqrec, mert, proofopt, cie, rse, sci, onjob, …) |
| rsi | 127 | RSI-labeled evidence/results |
| evidence | 25 | general evidence bundles |
| security-governance | 21 | mcpgate/pbft/trust/attestation |
| arc | 19 | ARC benchmark work |
| superorganism | 18 | superorganism-line studies |
| audit-review | 17 | audits/reviews |
| repro-verify | 15 | reproduction/verifier kits |
| benchmark | 7 | benchmark/eval/scoring |
| genesis | 4 | GENESIS program |
| proofloop-falsework | 3 | PROOFLOOP / FALSEWORK |
| marketing-overview | 1 | investor/technology overview |
| lineage | 1 | lineage |

This is a **keyword-level** classification. The 247 "other" and the 153 "ksr" buckets
in particular require per-repository inspection before any consolidation or claims work
is based on them. This inventory does **not** claim every file in every repository was
audited.

## 3. Findings

1. **One canonical evidence hub already exists** — `cain42-rsi-evidence-atlas`
   (757 claims mapped to source+commit, 7 classes, status dashboard). This is the
   natural foundation for the Phase 3 evidence platform; it should be extended, not
   duplicated.
2. **The profile already states honest status** — `cainstudio/cainstudio` README carries
   AGI: not established / RSI: experimental / Level E: not established and links negative
   results. Phase 2 identity work should *align naming*, not invent new claims.
3. **58 repositories have no license** and **17 are NOASSERTION**; **2 have no
   description** (including the empty repo `verified-`, 0 bytes). These are publication
   gaps (see `PUBLICATION_GAP_REPORT.md`).
4. **19 repositories flag as potentially sensitive by name** (credential/identity/
   keystone/customers/investor) — see `IP_EXPOSURE_REVIEW.md`. Spot-checks show most are
   *audit/evidence packages* (manifests, findings, signatures), not raw data, but the
   two named `customers` / `investor` / `keystone` repos require a deeper content scan
   before any re-publication or consolidation.
5. **No archived/private/fork repos** — everything is public and active; there is no
   hidden tier on this account, which simplifies the IP boundary question but raises the
   stakes of accidental over-disclosure.

## 4. What was NOT done (honesty boundary)

- No per-file content audit of 956 repos (only name/description/metadata + spot-checks
  of 6 highest-risk repos).
- No claim-level mapping (that requires reading the 757 claims in the atlas).
- No changes to any repository.

## 5. Next step

Proceed to `REPOSITORY_CONSOLIDATION_PLAN.md` (Phase 1 deliverable) and the
Phase 4 18-project portfolio, reusing the atlas and profile repos rather than
creating duplicates.
