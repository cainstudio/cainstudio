# CAIN-42 / cainstudio — IP Exposure Review

Date: 2026-12-18. This is a **name/metadata-level + spot-check** review. It is not a
per-file content audit and must not be represented as one. Findings below are
flags for human review, not proof of exposure.

## 1. Method

- Keyword-matched repository *names* against sensitive terms (credential, secret, key,
  vault, wallet, billing, offsite, ip-, private, customer, production, internal,
  signing, identity, enterprise, investor, keystone).
- Spot-checked the file tree (via the git trees API) of the 6 highest-risk repos.

## 2. Repositories flagged by name

| repository | flag reason | spot-check result |
|---|---|---|
| `cain-42-customers` | "customers" | Contains `CUSTOMER_EVIDENCE_REGISTER.json`, `MANIFEST.json`, `verify_packaging.py`, tests. **No raw customer data seen; requires full content read.** |
| `CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW` | investor/strategy | Business case, milestones, capital ledgers, demos. Public marketing/strategy material (already public). |
| `cain-42-keystone`, `cain-ksr2-keystone-rsi`, `cain-42-study-ksr2-keystone-…`, `cain-42-study-ksr3-…-keystone-…` | internal codebase name "keystone" | `cain-42-keystone` holds signed evidence bundles (MANIFEST.sig.json, quorum receipts, rekor records) — **evidence, not source**. The others need a read. |
| `cain-a75-022-cain-walletlease`, `cain-a75-051-cain-identityseal` | wallet/identity | Standard audit-package layout (`sample/`, `findings.json`, `manifest.json`, `report.md`, `verify_packaging.py`). No keys/creds seen. |
| `cain-42-a75-021-agent-credential-review`, `-051-agent-identity-review` | credential/identity | Review packages; need content read. |
| `cain-42-customer-experience-audit` | customer | Audit package. |
| `CAIN-42-Enterprise-Trust`, `cain-42-product-enterprise-verification`, `cain-42-a75-018/-037-enterprise-…` | enterprise | Enterprise governance/trust packages. |

## 3. What the spot-check found (and did not find)

- **Found**: evidence/audit package structure everywhere sampled (MANIFEST, signatures,
  findings, verify scripts). This is consistent with a "publish the evidence, not the
  raw system" posture.
- **Did not find** (in the sampled trees): private keys, API credentials, `.env` files,
  customer PII. Absence in a tree listing is **not** proof of absence in file contents.

## 4. Actions required before any further publication

1. Full content read of `cain-42-customers` (`CUSTOMER_EVIDENCE_REGISTER.json`) and the
   keystone/identity/credential review packages — confirm no PII, no signing keys, no
   private endpoints.
2. Decide the disposition of `cain-42-keystone` and the two "keystone" study repos:
   either keep as evidence-only, or redact. Do **not** assume Apache-2.0 on an
   evidence bundle licenses the underlying proprietary system it describes.
3. Confirm `CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW` is intended to stay public; it
   contains strategy/capital material that is a business decision, not an engineering one.

## 5. Classification register (per directive)

| class | repositories (representative) |
|---|---|
| A. PUBLIC OPEN SOURCE | engines/tools intended for release (Phase 5 selection) |
| B. PUBLIC RESEARCH EVIDENCE | `cain42-rsi-evidence-atlas`, evidence/ksr/rsi/study repos |
| C. PUBLIC INTERFACES AND SCHEMAS | mcpgate schemas, action-proof formats |
| D. PROPRIETARY IMPLEMENTATION | keystone internal codebase (if any source leaks — review) |
| E. TRADE SECRET | none identified by name (requires content review) |
| F. CUSTOMER OR SECURITY SENSITIVE | `cain-42-customers` (verify) |
| G. NOT SAFE TO RELEASE | none identified at this level |

> **Important**: the local environment (not GitHub) contains `cain-ip-vault-offsite`,
> `cain-ip-offsite`, `cain-keystone-backup`, `cain-billing-backup`, `cain-repo-backup` —
> these are **not** public GitHub repos and must remain off-GitHub. They were not
> touched. This review confirms the public account is not (yet) a source of those secrets.
