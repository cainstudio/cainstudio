# CAIN-42 / cainstudio — Repository Consolidation Plan

Date: 2026-12-18. Proposed, not executed. No repository is renamed, archived,
transferred, deleted, or rewritten by this document; every change below requires a
separate, human-approved PR.

## 1. Principles

1. Reuse the canonical hubs that already exist; do not create duplicates.
2. 956 repos is legitimate *for evidence archives* (each study/package is a frozen
   record), but only a small number should be *entry points*.
3. The public experience is fixed by the **profile README + ~18 portfolio projects +
   one atlas**, not by reorganizing 956 records.

## 2. Canonical entry points (reuse)

| role | existing repository | action |
|---|---|---|
| Profile / identity | `cainstudio/cainstudio` | Phase 2 rewrite (new name + nav) |
| Evidence atlas | `cain42-rsi-evidence-atlas` | extend into the Phase 3 platform (register, dashboard, verifier) |
| Independent reproduction | `cain-43-independent-reproduction` | keep as-is; the external-replication ledger |
| Live product evidence | `cain-42-mcpgate`, `cain-42-pbft-cluster` | keep; security/governance tier |

## 3. The 18-project portfolio mapping (Phase 4)

Map the requested portfolio onto *existing* repos where possible; create only where no
equivalent exists. Full status in `PUBLIC_REPOSITORY_CATALOG.csv`.

| # | requested project | existing repo(s) to reuse or extend |
|---|---|---|
| 1 | Research Headquarters | `cainstudio/cainstudio` (profile) — elevate to headquarters |
| 2 | Evidence Verifier | `cain-42-verifier-kits`, atlas `tools/check_atlas.py` |
| 3 | Experiment Registry | `cain42-rsi-evidence-atlas` registry + `CUSTOMER_EVIDENCE_REGISTER` schema |
| 4 | Reproducibility Kit | `cain-42-reproduction-kits` |
| 5 | Benchmark Harness | `cain42-ksr89` + benchmark repos |
| 6 | Statistical Validation Toolkit | `research/KSR-144`/`KSR-150`/`KSR-151` (reuse) |
| 7 | Bounded Improvement Engine | Phase 5 selection (e.g. `cain42-improver-1-self-improvement-test`) |
| 8 | Improver Evaluation Framework | `cain42-improver-1-…` / KSR-154 |
| 9 | Multi-Generation Harness | `CAIN42-GENERATIONAL-RSI`, `cain42-superorganism-v12-…` |
| 10 | Transfer & Inheritance Benchmark | `cain42-cie-1-inheritance-study`, KSR-156 |
| 11 | Adversarial Control Suite | KSR-152 controls (RANDOM_EDIT/EXTRA_SEARCH/…) |
| 12 | Research Integrity Tests | `falsework` + atlas CI |
| 13 | PROOFLOOP Community | `proofloop` repo |
| 14 | FALSEWORK | `falsework` repo |
| 15 | proofloop-verify | `proofloop-verify` / verifier kits |
| 16 | Evidence SDK | new (small) |
| 17 | GitHub Research Action | new (reusable workflow) |
| 18 | Public Research Data | `cain42-rsi-datasets` |

## 4. Consolidation candidates (NOT to be auto-executed)

- 150 "a75-agentic-review" repos + 247 "other" repos: keep as frozen evidence records,
  but **stop creating new top-level repos for every review**; future reviews should be
  directories under a single `agentic-75` evidence repo.
- Empty/duplicate repos (`verified-`, possible near-duplicates in the ksr/lineage
  series): archive with approval.

## 5. Sequencing

Phase 1 (this) → Phase 2 (identity) → Phase 3 (evidence platform) → Phase 4 (18
projects) → Phase 5 (engine release) → Phases 6–10 (proofloop, packages, CI, IP) →
Phases 11–12 (presentation, execution register).
