# CAIN-42 / cainstudio — Secret scan status

Date: 2026-12-18. **Status: INCOMPLETE.** This is a status record, not a completed scan.

## 1. What was done

- Name-level keyword flagging of all 956 repositories (credential/secret/key/vault/
  wallet/billing/customer/keystone/identity/enterprise/investor) → 19 flags.
- File-*tree* spot-checks (via the git trees API) of the 8 highest-risk repos:
  `cain-42-customers`, `cain-42-keystone`, `CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW`,
  `cain-a75-022-cain-walletlease`, `cain-a75-051-cain-identityseal`,
  `cain-42-agentic-75`, `cain42-public-disclosure`, `cain42-ksr83`.
- A regex scan of the newly-authored KSR-151/152/153 files in this project (no matches).

## 2. What was NOT done (and why)

- **No full-content secret scan of 956 repositories.** The earlier code-search API was
  rate-limited; a real scan requires cloning the repositories (≈867 MB) and running a
  detector (e.g. gitleaks/trufflehog) locally.
- **No confirmation of absence.** A clean tree listing is not proof of clean file
  contents.

## 3. Findings (redacted)

| repository | path/area | category |
|---|---|---|
| (none confirmed) | — | — |

No confirmed credential was found in the sampled trees. `SECURITY_FINDINGS_REDACTED.csv`
records this (empty of confirmed findings). Absence in a sample is not absence in the
corpus.

## 4. Next step

Clone the highest-risk 19 repos locally and run `gitleaks detect --redact` (or
equivalent), then extend to the full corpus. Do not print any discovered secret; report
repo + path + category only. Requires approval to install/run scanning tooling if it is
not already present.

## 5. Unreviewed repositories

`UNREVIEWED_REPOSITORIES.csv` lists all 956 repositories as "not content-scanned" with
the 19 name-flagged ones marked "priority". This is the honest coverage boundary.
