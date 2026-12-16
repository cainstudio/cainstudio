# Reconnaissance, 16 December 2026

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

What we found when we checked our own public record before redesigning the profile. Nothing was deleted, renamed or rewritten.

- **Scope:** 941 public repositories listed. The 33 that the profile linked to were inspected more closely, plus the collective, trust and newest RSE studies.
- **Method:** repository history, plans, results and checkers were read. Where a checker is quick, it was run on a fresh copy. The results are in the [claim registry](../CLAIMS.md).

## Problems found

| Problem | Where | Status |
|---|---|---|
| E155, the colony test, was described as a test that came out against the claim. Its verdicts are `NOT_TESTABLE`: none of 216 proposed changes was accepted, so every arm was the same researcher | Several older pages | Stated correctly in the [registry](../CLAIMS.md#col-5). Older pages are unchanged |
| E356R recomputes correctly, but its own checker fails: two file checksums do not match | [superorganism-replication](https://github.com/cainstudio/cain-42-superorganism-replication) | Already explained in its CHECKSUM_NOTES.md. The registry relies on the original E356, which passes |
| The E403-M study page shows `NOT_SUPPORTED`, while its report gives a later corrected verdict | [study-e403m](https://github.com/cainstudio/cain-42-study-e403m) | Not used as evidence here |
| RSE-3 says search, not choosing, is the limit on logic puzzles. RSE-2 found the opposite at ten times the budget | RSE-2, RSE-3 | Both kept, with the budget each applies to |
| Plan and results were first published in the same commit, so outsiders cannot confirm which came first | Studies marked below | Stated in the registry |
| GitHub shows no licence | MERT-3, SEQREC-1 | Open |
| The automatic check on CAIN-42-Superorganism last failed on 6 December, because account settings blocked two standard GitHub actions. The same checks pass when run by hand | CAIN-42-Superorganism | Open: needs a rerun |
| RSE-3 and RSE-4 have a report but no README | RSE-3, RSE-4 | Open |
| The target-pool pilot's raw data was not public | [TARGETPOOL](../CLAIMS.md#targetpool) | Fixed the same day: [published](https://github.com/cainstudio/cain42-target-pool-pilot) |

## Repositories the profile links to

"Same commit" means that the plan and results first appeared together. A dash means that no separate file was matched by name, not that none exists.

| Repository | Commit checked | Licence | Plan and results | Checker |
|---|---|---|---|---|
| [CAIN-42-Superorganism](https://github.com/cainstudio/CAIN-42-Superorganism) | `fcb641e` | Apache-2.0 | — | Yes |
| [cain-42-agi-rsi-claim-audit](https://github.com/cainstudio/cain-42-agi-rsi-claim-audit) | `e162b12` | Apache-2.0 | — | Yes |
| [cain-42-external-review-ledger](https://github.com/cainstudio/cain-42-external-review-ledger) | `9595674` | Apache-2.0 | — | Yes |
| [cain-42-formal-verification](https://github.com/cainstudio/cain-42-formal-verification) | `d74012e` | Apache-2.0 | — | Yes |
| [cain-42-mcpgate](https://github.com/cainstudio/cain-42-mcpgate) | `21e91b8` | Apache-2.0 | — | Yes |
| [cain-42-pbft-cluster](https://github.com/cainstudio/cain-42-pbft-cluster) | `05621e7` | Apache-2.0 | — | Yes |
| [cain-43-independent-reproduction](https://github.com/cainstudio/cain-43-independent-reproduction) | `c65c37a` | Apache-2.0 | Same commit | Yes |
| [cain42-agi-rsi-superorganism-evidence-2026-12-14](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14) | `6ba77f4` | Apache-2.0 | — | Yes |
| [cain42-ascent-1-frozen-study](https://github.com/cainstudio/cain42-ascent-1-frozen-study) | `c38c648` | Not recognized | — | — |
| [cain42-exact-statistics](https://github.com/cainstudio/cain42-exact-statistics) | `797594a` | Not recognized | — | — |
| [cain42-fast-synthesis-engine](https://github.com/cainstudio/cain42-fast-synthesis-engine) | `736db8a` | Not recognized | — | — |
| [cain42-governance-attack-suite](https://github.com/cainstudio/cain42-governance-attack-suite) | `41027dc` | Not recognized | — | — |
| [cain42-hiercomp-1-rsi-study](https://github.com/cainstudio/cain42-hiercomp-1-rsi-study) | `e12affd` | MIT | Same commit | Yes |
| [cain42-hiercomp-2-inverse-rsi](https://github.com/cainstudio/cain42-hiercomp-2-inverse-rsi) | `4aaa80f` | MIT | Same commit | Yes |
| [cain42-learning-on-the-job-devlog](https://github.com/cainstudio/cain42-learning-on-the-job-devlog) | `d8086dd` | MIT | — | Yes |
| [cain42-mert-3-feedback-study](https://github.com/cainstudio/cain42-mert-3-feedback-study) | `a659ba2` | None shown | Plan first | — |
| [cain42-mert2-hiercomp-fair-baseline-audit](https://github.com/cainstudio/cain42-mert2-hiercomp-fair-baseline-audit) | `4c766b8` | MIT | — | Yes |
| [cain42-mert2-targetpool-meta-rsi](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi) | `078e9f8` | MIT | Same commit | Yes |
| [cain42-mert3-dropped-ideas-devlog](https://github.com/cainstudio/cain42-mert3-dropped-ideas-devlog) | `5a2a4a2` | MIT | — | Yes |
| [cain42-onjob-1-learning-study](https://github.com/cainstudio/cain42-onjob-1-learning-study) | `41aee07` | MIT | — | Yes |
| [cain42-rse-2-logiccirc-study](https://github.com/cainstudio/cain42-rse-2-logiccirc-study) | `620d498` | MIT | Same commit | Yes |
| [cain42-rsi-papers](https://github.com/cainstudio/cain42-rsi-papers) | `496201a` | Not recognized | Same commit | Yes |
| [cain42-sci-1-physics-law-study](https://github.com/cainstudio/cain42-sci-1-physics-law-study) | `949dad8` | MIT | Plan first | Yes |
| [cain42-seqrec-1-self-training](https://github.com/cainstudio/cain42-seqrec-1-self-training) | `1610a29` | None shown | Plan first | Yes |
| [cain42-superorganism-v10-equal-time-study](https://github.com/cainstudio/cain42-superorganism-v10-equal-time-study) | `9dd3bf9` | MIT | Same commit | — |
| [cain42-superorganism-v11-unseen-test](https://github.com/cainstudio/cain42-superorganism-v11-unseen-test) | `13741d3` | MIT | Same commit | Yes |
| [cain42-superorganism-v12-compounding-study](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study) | `76043cc` | MIT | Plan first | Yes |
| [cain42-superorganism-v13-meta-eval-transfer](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer) | `3f47e40` | MIT | Same commit | Yes |
| [cain42-superorganism-v14-answer-judgment](https://github.com/cainstudio/cain42-superorganism-v14-answer-judgment) | `faf571e` | MIT | — | Yes |
| [cain42-superorganism-v8-autonomous-scientific-evolution](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution) | `010d347` | Not recognized | Plan first | Yes |
| [cain42-superorganism-v9-clue-invention-evolution](https://github.com/cainstudio/cain42-superorganism-v9-clue-invention-evolution) | `5f39302` | MIT | Same commit | Yes |
| [cain42-v13-fair-baseline-audit](https://github.com/cainstudio/cain42-v13-fair-baseline-audit) | `385d0d1` | MIT | — | Yes |
| [cain42-v9-control-study](https://github.com/cainstudio/cain42-v9-control-study) | `634c178` | MIT | Same commit | — |
