# CAIN-42 / cainstudio — License gap forensic review

Date: 2026-12-18. **Metadata-level review.** This is not a file-by-file legal audit and
must not be treated as one. A license is a legal grant; no license is applied here.

## 1. Scope

75 repositories with a licensing gap: **58 with no license file** + **17 NOASSERTION**
(dual "MIT for code / CC-BY-4.0 for evidence" custom license that GitHub cannot
auto-detect). Full list: `LICENSE_GAP_RECOMMENDATIONS.csv`.

## 2. Classification (heuristic, by name/category)

| class | meaning | count |
|---|---|---|
| A | ready for a standard open-source license recommendation (MIT) | 1 |
| B | already has a dual MIT/CC-BY-4.0 license — needs owner/rights confirmation only | 17 |
| C | needs closer inspection before any license | 2 |
| D | potentially proprietary IP | 0 (none identified at name level) |
| E | sensitive/confidential | 0 (none identified at name level) |
| F | research-only — needs a deliberate dual MIT/CC-BY-4.0 publication policy | 55 |
| G | cannot be licensed without further investigation | 0 |

Class A: `cain42-public-disclosure` (public disclosure docs → MIT).
Class C: `CAIN-42-Enterprise-Trust` (no description; contents unread) and `verified-`
(empty repository).

## 3. Recommendations (NOT applied)

- **Class F (55 research repos)**: adopt the dual "MIT for code / CC-BY-4.0 for
  evidence" license already used by the 17 NOASSERTION repos. This is a *publication
  policy*, not a claim that evidence carries patent/copyright protection.
- **Class A (1)**: MIT.
- **Class B (17)**: confirm the author holds rights to all code before re-affirming the
  dual license (single-account author reduces, but does not eliminate, this risk).
- **Class C (2)**: read `CAIN-42-Enterprise-Trust` contents; decide `verified-`
  disposition (archive/delete) before licensing.

## 4. Honesty boundary

- No per-file copyright or third-party-code analysis was performed (see
  `THIRD_PARTY_CODE_REVIEW.md`).
- No license is applied automatically. Every recommendation here is queued for owner
  approval (`LICENSE_APPROVAL_QUEUE.md`).
