<p align="center"><img src="assets/cain42-platform-banner.svg" alt="CAIN-42: Governed AI Research and Experimental Recursive Self-Improvement System" width="100%"></p>

<p align="center">
<img alt="AGI: not established" src="https://img.shields.io/badge/AGI-NOT_ESTABLISHED-6b7280">
<img alt="RSI: experimental" src="https://img.shields.io/badge/RSI-EXPERIMENTAL-b45309">
<img alt="Second-order RSI: not established" src="https://img.shields.io/badge/SECOND_ORDER_RSI-NOT_ESTABLISHED-6b7280">
<img alt="Level E: not established" src="https://img.shields.io/badge/LEVEL_E-NOT_ESTABLISHED-6b7280">
</p>

**CAIN-42 is a governed AI research system and an experimental recursive self-improvement (RSI) program.** It builds systems that search for programs, learn from what they find, pass improvements on, and then test — against fair rivals, at equal compute — whether any of it actually helped. It publishes the answer either way.

## Status panel

| Disclosure | State |
|---|---|
| **AGI** | NOT ESTABLISHED |
| **RSI** | EXPERIMENTAL |
| **SECOND-ORDER RSI** | NOT ESTABLISHED |
| **LEVEL E** | NOT ESTABLISHED |
| **Independent engine reproduction** | 1 (Darla Brown, frozen KSR-81R engine, 14/14 main checks) |
| **Independent scientific replication of an RSI result** | 0 |

## In 30 seconds

| Question | Answer |
|---|---|
| **What is CAIN-42?** | A governed research platform that searches for programs, learns from its findings, and tests whether that learning really improved anything — under controlled, comparable conditions. |
| **What has it demonstrated?** | Narrow, first-order results in artificial tasks: learning from its own finished work, discovering reusable parts, and inherited knowledge — where the setting favors them. Details in [strongest findings](#strongest-findings). |
| **What has it not demonstrated?** | General intelligence, compounding gains, second-order self-improvement, and the "superorganism." None is established. See [what failed](#what-failed) and [limitations](#limitations). |
| **Where is the strongest evidence?** | The machine-readable [claims ledger](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/CLAIMS_LEDGER.json) and the [evidence dashboard](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/RSI_EVIDENCE_DASHBOARD.md), each claim linked to its source and commit. |
| **How can an outsider reproduce or challenge it?** | [Reproduce a result](#reproduce-a-result), [audit the registry](#reproducibility), or [submit a reproduction or failure](#independent-replication). |

## Navigate

- **[Start here](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/INDEPENDENT_RESEARCHER_START_HERE.md)** — the independent-researcher entry point.
- **[Research program](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/research/index.md)** — research index and experiment registry.
- **[RSI evidence](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/RSI_EVIDENCE_DASHBOARD.md)** — status dashboard, [master register](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/research/RSI_EVIDENCE_REGISTER.md), and [claims ledger](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/CLAIMS_LEDGER.json).
- **[Reproducibility](https://github.com/cainstudio/cain-43-independent-reproduction)** — the frozen KSR-81R engine, independent evaluator, and tamper tests.
- **[Open source](#open-source)** — what is public source vs. evidence vs. proprietary.
- **[Benchmarks](#benchmarks)** — frozen benchmark tasks and controls.
- **[Independent replication](https://github.com/cainstudio/cain-42-external-review-ledger)** — the external review and reproduction ledger.
- **[Security and governance](https://github.com/cainstudio/cain42-governance-attack-suite)** — the enforcement boundary and its limits.
- **[Releases](#releases)** — versioned release record.
- **[Roadmap](#roadmap)** — open problems and next milestones.

## The science in short

- **Where it stands:** [five goals and their state](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/PLATFORM.md), and a [ledger of 20 abilities](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/evolution/capabilities/README.md). Seven are demonstrated, all in narrow settings.
- **What it has shown:** in CAIN-42's own tests, engines that learn from their own finds solve more tasks than the same engines without that learning. Whether that repays the compute depends on the setting: it did in three studies and did not in four.
- **What is unproven:** gains that keep compounding, general intelligence, and the superorganism itself.

**The claim registry (atlas v1.3.0, 17 Dec 2026):** 814 claims across 956 public repositories. 757 are classified into one of 7 classes; 57 remain unclassified (a known ledger defect, tracked for correction).

| Class | Count |
|---|---|
| Verified bounded RSI | 0 |
| Partially verified RSI | 2 |
| Supporting RSI mechanism | 203 |
| Related but not RSI | 147 |
| Inconclusive | 172 |
| Failed or contradicted | 184 |
| Untested or blocked | 49 |

## Strongest findings

| Finding | Result | The catch |
|---|---|---|
| Learning from its own finished work which operations to try first | Supported, +8.8 to +13.8 points | First-order; hurt on unrelated domains |
| Learning which experiments to try first (physics-law search) | Supported, +8.8 points | Did not repay its own practice cost |
| A self-discovered library of parts improves Boolean-circuit search | Supported, +23.39 points | Worse on other domains; stricter per-family count fails |
| Inheriting prior generations' finds (world unchanged) | Supported, +12.9 points | Advantage gone by generation 5 when the world changes |
| An engine rediscovers a reusable primitive and solves previously-unsolvable tasks (KSR-153, 18 Dec 2026) | Supported: held-out solve 0.625 → 1.000, ~11× less compute than brute-force search | Human-placed composite; single task family; the search space is human-specified |

## What failed

- **Compounding gains (generation 3→8):** not supported (+0.07 points).
- **Feeding improvements back beats a frozen teacher:** not supported (−1.3 points).
- **The recursive KSR engine beats a frozen improver at equal compute:** not supported (+0.0433, below the 0.05 bar; with a larger budget the lead vanished).
- **Second-order self-improvement (KSR-143R, IMPROVER-1):** not supported. An improver got better at improving solvers, but improving itself was not the reason.
- **Second-order self-improvement (KSR-154, 18 Dec 2026):** not supported. A self-modified improver exactly matched an original improver given the same edits (0.4083 vs 0.4083); the self-modification process added nothing beyond the configuration it selected.
- **First-order self-improvement benchmark (KSR-152, 18 Dec 2026):** marginal. The adaptive change beat baseline (+0.054, z≈1.9) but a 2× search budget was larger — real but not compute-competitive.
- **Reliability estimator (KSR-150/KSR-151, 18 Dec 2026):** no estimator is both valid (≥0.95 coverage) and powered at C≈100 clusters; the earlier "Bayesian valid" claim was a linear-grid artifact and is retracted.

Full record: [negative results](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/NEGATIVE_RESULTS.md) · [corrections](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/SCIENTIFIC_CORRECTIONS.md).

## Open source

| Tier | Scope |
|---|---|
| **Public source** | Frozen research snapshots, verifiers, evaluators, benchmark fixtures (e.g. the [KSR-81R reproduction kit](https://github.com/cainstudio/cain-43-independent-reproduction)) |
| **Public evidence** | Results, raw rows, manifests, and checksums — published whether they pass or fail |
| **Proprietary** | Product code (e.g. the canonical engine, MCPGate product implementation) is kept private where commercially justified |

Evidence-only repositories are disclosed as such; "source withheld" is stated where it applies. No component is described as open source unless its source is published under a real open-source license.

## Benchmarks

Frozen, deterministic, zero-dependency tasks used across studies (algebraic, graph, sequential, logic-circuit, number-sequence, and an unseen transfer domain). The [KSR-81R package](https://github.com/cainstudio/cain-43-independent-reproduction) ships the frozen engine, the 40 preregistered seeds, 16 arms, and the independent evaluator. Compute is accounted end-to-end, and controls (RANDOM_EDIT, EXTRA_SEARCH, BEST_STATIC, SHUFFLED, compute-matched search) are run at equal cost.

## Reproduce a result

```bash
git clone https://github.com/cainstudio/cain-43-independent-reproduction
cd cain-43-independent-reproduction
python3 evaluator/verify_frozen.py        # 10/10 → FROZEN ARTIFACTS VERIFIED
python3 engine/run_frozen.py --quick --out results/smoke   # 3-seed smoke test
python3 evaluator/independent_evaluator.py --reproduction results/smoke --allow-partial
```

Or audit the whole registry: `python3 -I tools/check_atlas.py` in [`cain42-rsi-evidence-atlas`](https://github.com/cainstudio/cain42-rsi-evidence-atlas).

## Independent replication

- The registry keeps **engine reproduction** and **independent scientific replication** strictly separate.
- Current ledger: 1 signed engine reproduction (Darla Brown, KSR-81R); **0** independent scientific replications of an RSI result.
- Submit a reproduction or a failure: [external reproduction ledger](https://github.com/cainstudio/cain-42-external-review-ledger).

## Releases

Release records and checksums are published per repository (e.g. `SHA256SUMS.txt` in the atlas; `PACKAGE_MANIFEST.sha256` in the reproduction kit). A consolidated release ledger is in progress.

## Roadmap

[Open problems and next milestones](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14) — including whether learning can be made to repay its cost reliably, and whether improvement-of-improvement can be measured at all.

## Limitations

- Almost all results are **internal studies**; the few external checks cover engine integrity and file statistics, not the scientific claims.
- Results are narrow and synthetic; transfer across task families is poor.
- 57 of 814 registry claims are unclassified, and 75 repositories lack a standard license — both under active correction.
- This project does not claim AGI, proven RSI, or a self-improving superorganism.

## Who is behind it

CAIN-42 is developed by Firme AI. AI assistants (mainly Claude) design and run much of the research and write the engines; CAIN-42 is credited only with what its engines actually find.

[Security policy](https://github.com/cainstudio/cainstudio/blob/main/SECURITY.md) · [Take part](https://github.com/cainstudio/cainstudio/blob/main/RESEARCHERS.md) · [Claims](https://github.com/cainstudio/cainstudio/blob/main/CLAIMS.md)
