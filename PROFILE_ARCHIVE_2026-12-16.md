> **Archived on 16 December 2026.** This is the earlier profile page, kept word for word below this note. Some older lines, such as "the gain compounds", no longer match the evidence: compounding improvement is not established. See the [current page](README.md).

<!-- CAIN42-HEADQUARTERS:BEGIN -->
# CAIN-42 AGI–RSI Superorganism: the public evidence

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification: [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (signed paid offline review, 165 checks across 100 repositories) · [Darla Brown](https://zenodo.org/records/25246277) (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; run output not public yet)**

CAIN-42 is an experimental research program on AI that improves its own improvement process. Results are published, including what failed.

<!-- PINNED-EVIDENCE:BEGIN -->
## 📌 Pinned: newest CAIN-42 AGI–RSI superorganism evidence (16 December 2026)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification: [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (signed paid offline review, 165 checks across 100 repositories) · [Darla Brown](https://zenodo.org/records/25246277) (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; run output not public yet)**

| Study | What it found | Commit |
|---|---|---|
| **[HIERCOMP-2: inverse-guided bidirectional discovery & causal library ablation](https://github.com/cainstudio/cain42-hiercomp-2-inverse-rsi)** | **3 of 10 planned tests supported** on 20 fresh seeds (`201..220`, 74,880 evals; 45,682 programs clean-room re-executed, 0 mismatches). On `BOOL4`, `G4_INV_HIER` beat unconfounded OE-ON `OE_EQ_LEDGER` by **+23.91pp** (52.6% vs 28.6%, 20/20 seeds, Holm p=0.00001) at **0.846× ops and 0.927× CPU**, beat `G1_INV_EQ_LEDGER` (inverse search without library) by **+23.39pp** at **0.985× ops and 0.999× CPU**, beat `RANDOM_LIB` (+25.47pp) and `HAND_BASELINE` (+4.79pp). Autonomous G1 unary-inverse expansion (`G1_INV`) beat `G0_OE` on **19/20 `REG8` seeds** (+4.69pp, 0.835× ops) and **20/20 `SEQ1D` seeds** (+4.11pp, 0.909× ops, 0.927× CPU; below +5pp bar), recovering `G6` by +9.3pp (`REG8`) and +4.4pp (`SEQ1D`) vs HIERCOMP-1, with transferred `w*` beating negated `w*` on unseen `REG8` (+1.35pp, 15+/2-, p=0.0012). **Honest failures:** 14-op library discovery still trailed `G1_INV_EQ_LEDGER` (`SEQ1D` -5.89pp) and Round-2 compounding remained flat (-0.21pp). **Separate check:** scores reproduce and 16,855 Boolean programs reran with 0 mismatches, but counting task families instead of seeds (stricter, unplanned), none of the ten tests passes after correction. Transfer did not beat the fair baseline, and a second round added nothing. | [`33013f0`](https://github.com/cainstudio/cain42-hiercomp-2-inverse-rsi/tree/33013f09d90c8bfe539893e081b22204faf7045a) |
| **[External reproduction by Darla Brown](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/external_reproductions/2026-12-15-darla-brown)** | **An outside person ran a CAIN engine and reports the same result.** On 15 December 2026 Darla Brown published a signed statement that they ran the frozen KSR-81R engine on their own Android device: 14 of 14 main checks reproduced, with 6 secondary differences disclosed. The signature is valid. The run logs and raw output are not public yet, so others cannot check the run itself. It covers KSR-81R only, not V6-V14, AGI or RSI. | [Zenodo 25246277](https://zenodo.org/records/25246277) |
| **[External review by Amanda](https://github.com/cainstudio/cain-42-external-review-ledger)** | **An outside reviewer ran the public checks and signed a PASS.** On 8 December 2026 Amanda (`1amanda-ctrl`) reported 165 offline checks passing across 100 public CAIN-42 repositories. The signature is valid. This was a paid review ($500), and independence is not established. It covers file integrity and published statistics, not whether the scientific claims are true. | [Signed report](https://github.com/cainstudio/cain-42-external-review-ledger/blob/main/ATTESTATION_1AMANDA_2026-12-08.json) |
| **[ONJOB-1: learning on the job works; the recursive loop does not add to it](https://github.com/cainstudio/cain42-onjob-1-learning-study)** | **3 of 4 planned tests supported; recursion reversed.** On 20 fresh seeds, learning from its own finished work which operations to try first solved more tasks with fewer operations: text +13.8 points, grids +12.7, number sequences (a new domain) +8.8. **The recursive loop gave no benefit:** -1.3 points [-2.4, -0.2] against the same learner taught by a solver that never improves. Learning can hurt when tasks share nothing (-5.0 on sequences). Synthetic tasks; first-order learning, not evidence of RSI. The plan was published first; all 270,000 results replayed with 0 mismatches. | [`41aee07`](https://github.com/cainstudio/cain42-onjob-1-learning-study/tree/41aee07f6873789cd6ab8fbb39165c4961b9e423) |
| **[Audit of MERT-2 and HIERCOMP-1: fair baselines](https://github.com/cainstudio/cain42-mert2-hiercomp-fair-baseline-audit)** | **1 of 8 planned tests supported.** On 20 fresh seeds, MERT-2 beat a fair baseline on logic circuits (19.4% vs 0.0%). Text showed no gain. Six other gains of 10 to 23 points missed the strict test, which counts task families. In MERT-2 the discovered algebra did the work: without the learned library it scored about the same, and better on arithmetic (67.5% vs 56.7%). Internal audit; the plan was published first. | [`f1c12b6`](https://github.com/cainstudio/cain42-mert2-hiercomp-fair-baseline-audit/tree/f1c12b6d1867b57b057078e0c44f5d31841ebdc7) |
| **[MERT-3: feedback needs plenty of practice](https://github.com/cainstudio/cain42-mert-3-feedback-study)** | **All 5 planned tests supported, but learning was not worth its cost.** On 100 new artificial worlds, learning from its own finds each round did not help with 80 practice tasks and did with 4,000 (+2.0 points), even at equal total practice work. Spending the practice work directly on the test beat it at every size, by 12 to 41 points. **Limits:** the gain over learning once was small (+0.63) and reversed in one of four search settings; the learner uses the same kind of table that generates the worlds. 130,665 saved answers were rerun blind by a second Claude session: 0 mismatches. | [`a659ba2`](https://github.com/cainstudio/cain42-mert-3-feedback-study/tree/a659ba261b917ee8dd82a37e8a5b4b5b9c7fd144) |
| **[MERT-3: two dropped ideas (development log)](https://github.com/cainstudio/cain42-mert3-dropped-ideas-devlog)** | **Neither recursive loop showed a clear gain, so both were dropped.** Building on its own finds did not clearly help CAIN-42 find more ways to undo operations (for example 179 without and 175 with feedback, and 162 and 164, over 40 worlds each), and it used more computing. Reusing discovered laws made finding laws cheaper but barely helped solve tasks. Unplanned development screens, not a confirmed result. | [`5a2a4a2`](https://github.com/cainstudio/cain42-mert3-dropped-ideas-devlog/tree/5a2a4a28e494dae243e027406c82e6c90b4cc9a8) |
| **[MERT-2: working backwards through two-input operations](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi)** | Reports 7 of 10 planned tests supported. Its new step beat V13 on logic circuits (+12.8 points) and on a new arithmetic domain (+9.3), with fewer operations. **Caution:** the text and grid gains over "equal-ledger" search (+37.0, +15.0) use a baseline with duplicate removal switched off, the weakness found in the V13 audit. Reported by its own authors. **Fresh-seed audit:** only the logic gain over a fair baseline passed; its leads over V13 (+13.5 on logic, +13.5 on arithmetic) did not pass. | [`c05eb42`](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi/tree/c05eb42c913139d547ba1d00f4b3af91d236cee2) |
| **[HIERCOMP-1: layered composition](https://github.com/cainstudio/cain42-hiercomp-1-rsi-study)** | Reports 2 of 10 planned tests supported: +22.0 points on Boolean circuits over a baseline that does remove duplicates. **Extra improvement rounds added nothing**, and transfer to two other domains got worse (-9.0, -4.4). Reported by its own authors. First audit checks: two of its seeds reran exactly, and one round of learning gave the same gain as the full system (51.9% vs 52.0%). **Fresh-seed audit:** the gain repeated in size (+22.1; one round alone +22.8) but missed the stricter planned test (corrected p 0.074). | [`6a0481f`](https://github.com/cainstudio/cain42-hiercomp-1-rsi-study/tree/6a0481f832084af1dd938244137eeb03c1c16698) |
| **[Learning on the job (development log)](https://github.com/cainstudio/cain42-learning-on-the-job-devlog)** | **Development only, not confirmed.** Learning which operations to try first, from its own finished work, beat never learning in all 8 final pilot worlds with shared structure (51.8% vs 35.7%). Fixes meant to make the recursive loop pay off did not help. Evolving the learning rule itself (META-1) showed no useful room above the human-set rule. | [`08f0b87`](https://github.com/cainstudio/cain42-learning-on-the-job-devlog/tree/08f0b87b51d1fa4317eb1e9935fef6e548a98afa) |
| **[V14: can it judge its own answers?](https://github.com/cainstudio/cain42-superorganism-v14-answer-judgment)** | **1 of 2 planned tests supported.** Combining program cost with agreement among its own programs tells right from wrong answers better than cost alone (0.721 vs 0.660, where 0.5 is guessing; 2,390 fresh answers). Answering only its most confident 80% raised accuracy from 83.5% to 88.2%. Agreement alone was no better than cost, and voting did not pick better answers. It solves no extra tasks and is not evidence of RSI. Small development test; the plan was published first. | [`7eedf33`](https://github.com/cainstudio/cain42-superorganism-v14-answer-judgment/tree/7eedf33f617e23ba99cdad27ab6e7866afda8f6c) |
| **[V13: discovery and transfer](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer)** | 6 of 10 planned tests supported, including transfer to a new grid domain (+12.5 points over its equal-budget baseline). **Caution:** on text tasks, the starting engine with only duplicate removal switched on scored 71.3%, level with the "improved discovery" version (71.1%). A second round of improvement added nothing (-0.4 points). | [`eee366c`](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer/tree/eee366c47666021ece27d2cb41dc7fd4a20f13c2) |
| **[V13 audit: fair baselines](https://github.com/cainstudio/cain42-v13-fair-baseline-audit)** | Rerun on fresh seeds against a baseline that also removes duplicates. **Text gains not supported.** The grid gain held under V13's budget rule (+8.8 points) but **not at equal total operations** (-6.9, interval -14.8 to +1.0; exploratory). Learning did make each search cheaper, but did not repay its own cost on these tests. Internal check, not an external replication. | [`95d75af`](https://github.com/cainstudio/cain42-v13-fair-baseline-audit/tree/95d75af94bf165b31ccba802376c7f435ff6c865) |
| **[V12: recursion helps, then levels off](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study)** | **2 of 3 planned tests supported.** On 15,000 sealed list tasks, letting each new version teach the next beat improving once by 1.06 tasks per 100 (10 of 10 lineages). Going on past generation 3 added nothing measurable (+0.07, not supported). **Limits:** the starting engine, given the same practice compute directly, solved more (43.3% against 41.8%) with about twice as many wrong answers, and a handwritten library also did better. All 124,470 answers were rerun by a second Claude session: 0 mismatches. | [`76043cc`](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study/tree/76043cc1d42374fe90bf3925e10769ecaa94a9fb) |
| **[SEQREC-1: repeated self-training beat training once](https://github.com/cainstudio/cain42-seqrec-1-self-training)** | **Main claim supported; 8 of 9 planned tests.** On 73,324 sealed OEIS number sequences, seven self-training updates scored 43% higher than one at equal steps, and 28% higher than one given 1.4 times the steps (10 of 10 seeds in both). Seven against three was only +6.8%: not supported. **Limits:** the single update came early, and a better-timed one was not tested. This is repeated self-training with a fixed learning rule, not an improver improving itself. The best version still solved only 2.8% of the sequences. All 240,609 answers were rerun blind by a second Claude session: 0 mismatches. | [`0e8417b`](https://github.com/cainstudio/cain42-seqrec-1-self-training/tree/0e8417b7bbc600c47eed68a15fb863c5b93e0cb4) |
| **[V11 unseen test and CAIN-42 MAX](https://github.com/cainstudio/cain42-superorganism-v11-unseen-test)** | Solved 195 of 217 outsider-written tasks; the previous engine solved 188. **Gain not supported** (0 of 3 planned tests), at about 1/34 of the CPU time. | [`060fc78`](https://github.com/cainstudio/cain42-superorganism-v11-unseen-test/tree/060fc78ea425c68473a560d32f2604beb3844036) |
| **[ASCENT-1: does discovery compound?](https://github.com/cainstudio/cain42-ascent-1-frozen-study)** | **No meaningful gain** from extra feedback rounds. What the guide learned did help (+3.8 points at the larger budget). | [`3b09b10`](https://github.com/cainstudio/cain42-ascent-1-frozen-study/tree/3b09b1064665883a15033edda5622bf4aedb9437) |
| **[V10: equal-time test](https://github.com/cainstudio/cain42-superorganism-v10-equal-time-study)** | Search clues made the engine **worse** once their time was counted. | [`b37c0b7`](https://github.com/cainstudio/cain42-superorganism-v10-equal-time-study/tree/b37c0b73eda359b5b8b89ee6157f4aadc26c00f7) |
| **[V9: clue selection](https://github.com/cainstudio/cain42-superorganism-v9-clue-invention-evolution)** | Beat its predecessor by 9.0 points, but the [control study](https://github.com/cainstudio/cain42-v9-control-study) showed **random clues did about as well**. | [`4eed6bf`](https://github.com/cainstudio/cain42-superorganism-v9-clue-invention-evolution/tree/4eed6bf6c15febcd7add775a7b6d315e548e7d00) |
| **[V8: self-taught search guide](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution)** | +4.2 points on our own synthetic tasks. **No transfer** to outsider tasks, and improving the improver did not help. | [`8b45913`](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution/tree/8b45913edc0bbac47f8aa931ae94c5808173cc4a) |

All of these are internal studies. Compounding self-improvement has not been established. Repeated self-training beat a single early update in SEQREC-1, but ONJOB-1, HIERCOMP-1 and HIERCOMP-2 found no benefit from feedback or extra rounds. V12 found a small gain that levelled off after generation 3. In MERT-3 feedback helped only with plenty of practice tasks, and lost to spending the same work directly on the test.
<!-- PINNED-EVIDENCE:END -->

| Start here | What you get |
|---|---|
| **[CAIN-42 MERT-2 — Binary-Inverse Meet-in-the-Middle & 4-Domain Transfer (16 Dec 2026)](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi)** | Frozen 20-seed 4-domain study (`30,600` evals, commit `c05eb42`, advancing from V13 `eee366c`). **7/10 primary hypotheses SUPPORTED**: `StrEditDSL` `+36.97pp` vs equal-ledger plain (`0.984×` ops, `1.002×` CPU) & `+11.33pp` vs `HAND`; autonomous binary inverses (`XOR↔XOR`, `add↔sub`) beat frozen V13 by **`+12.84pp`** on `LogicCircDSL` (`0.473×` ops, `0.515×` CPU; `+14.77pp` vs `HAND`) and **`+9.32pp`** on blind `ModArithDSL` (`0.853×` ops, `0.697×` CPU; `+17.50pp` vs `HAND`); blind `Grid2DDSL` `+15.01pp`. **3/10 NOT SUPPORTED**: H5 Meta-Evaluator null (`−0.23pp`), H6 G5 scheduler null/regressed on 2 domains, H8 Grid vs V13 null (`−0.11pp`). `8/8` verify, `28/28` adv, `8/8` tamper. Internal study |
| **[Superorganism V13 — Algebraic Discovery, Improved Search & Zero-Shot Transfer (16 Dec 2026, latest)](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer)** | Frozen 20-seed 3-domain G0→G6 study (`27,004` evals, commit `eee366c`). **6/10 preregistered primary hypotheses SUPPORTED**: improved discovery beat naive flat libraries (`+15.77pp`, Holm `p=0.00008`, `0.893×` ops, `0.879×` CPU), frozen human baseline (`+9.65pp`, `p=0.00031`), and equal-ledger plain search (`+19.77pp`, `20+/0-`); zero-shot transfer to unseen 2D spatial grids (`Grid2DDSL`) rediscovered Dihedral D4 inverses and beat equal-ledger plain (`+12.50pp`, `20+/0-`) & random (`+15.00pp`, `20+/0-`). **4/10 NOT SUPPORTED**: H1 missed `1.05×` CPU cap (`1.080×` at `0.998×` ops), H6 Round-2 compounding null (`−0.37pp`), H9 `LogicCircDSL` below 5pp bar (`+3.75pp`, `p=0.00146`), H10 Meta-Evaluator transfer null (`+0.00pp`). `8/8` offline verify, `26/26` adversarial, `8/8` tamper. Internal study |
| **[V11 unseen test and CAIN-42 MAX (15 Dec 2026)](https://github.com/cainstudio/cain42-superorganism-v11-unseen-test)** | New engine solved 195 of 217 outsider-written tasks it was not built on; the previous engine solved 188. The planned gain was **not supported** (+3.2 points, interval -1.4 to +9.8), though V11 used about 1/34 of the CPU time. Designed by an AI agent, not evolved by CAIN-42. Includes CAIN-42 MAX: 148 of 250 practice tasks at full compute, and more feedback rounds did not help. Internal |
| **[Superorganism V10 (15 Dec 2026)](https://github.com/cainstudio/cain42-superorganism-v10-equal-time-study)** | With clue scoring counted as time, **search clues made the engine worse**: at about 60 ms per task, best-first search with no clues solved 83.1% and V9's selected clues 74.0% (fresh synthetic tasks). More search beats clues here. Internal development evidence |
| **[Superorganism V9 (15 Dec 2026)](https://github.com/cainstudio/cain42-superorganism-v9-clue-invention-evolution)** | V9 beat G3, the engine it builds on, by 9.0 points (14,080 evaluations, 4 small synthetic languages), and the gain replicated on fresh seeds. **Clue selection does not explain it**: random clues did about as well, and G3 with 2.5x the budget solved far more (69.1% against 54.8%). The two-stage gate did not help. Builds on the [V8 best-first branch](https://github.com/cainstudio/cain42-superorganism-v8-rep-bestfirst-evolution). Internal development evidence |
| **[V9 control study (15 Dec 2026)](https://github.com/cainstudio/cain42-v9-control-study)** | Frozen controls for V9 on 20 fresh seed batches: random clues, no clues, V8's human clues and a larger budget. Internal, not an external replication |
| **[Superorganism V8, release 2 (15 Dec 2026)](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution)** | A search that teaches itself where to look beat the strongest handwritten baseline by +0.042 [0.030, 0.055] at an equal operation budget (3 synthetic domains, 34,560 evaluations, 4 of 4 preregistered tests). One long self-improvement run gave no significant gain (+0.009). Final results: improving the improver did not help (−0.002), and the gain did not carry over to tasks written outside the project. Internal development evidence |
| **[Audit of V6 and V7 (15 Dec 2026)](https://github.com/cainstudio/cain42-superorganism-v6-v7-audit-2026-12-15)** | **Correction: V7 passed 4 of 18 primary tests, not 9, and 1 of 6 in bit vectors, not 5 of 6** ([notice](https://github.com/cainstudio/cain42-superorganism-v7-recursive-evolution/blob/main/CORRECTION_2026-12-15.md)). V6 results reproduce. Includes a census of 911 public repositories |
| **[ASCENT-1 frozen study (15 Dec 2026)](https://github.com/cainstudio/cain42-ascent-1-frozen-study)** | Frozen plan, code and outside timestamp, published before the results. Does discovery gain from its own discoveries when compute is fixed? Result: further feedback rounds gave no meaningful gain; invented operators and a learned guide beat plain search |
| **Tools** | [Fast synthesis engine](https://github.com/cainstudio/cain42-fast-synthesis-engine) · [Governance attack suite](https://github.com/cainstudio/cain42-governance-attack-suite) · [Exact statistics](https://github.com/cainstudio/cain42-exact-statistics) |
| **[Superorganism V7 — Maximum Recursive Evolution (NEWEST, 15 Dec 2026)](https://github.com/cainstudio/cain42-superorganism-v7-recursive-evolution)** | Verified V6 reproduction (`15540aab`, `PYTHONHASHSEED` fixed), 9-role governed organism, 12-seed 14-arm 3-domain G0→G5 study (**18,144 dev evals** incl. unseen `GraphStateDSL`; fixes V6 bitvector regression `5/6` primary PASS (**corrected to `1/6`**, [notice](https://github.com/cainstudio/cain42-superorganism-v7-recursive-evolution/blob/main/CORRECTION_2026-12-15.md)); G2/G3 causal wins & `GraphStateDSL` `+0.0509` over `HAND` + honest G4/G5 plateau & null planner preserved), 20/20 adversarial, 8/8 verifier & 7/7 tamper (protected datasets untouched) |
| **[Superorganism V6 — Maximum Bounded Evolution (NEWEST, 15 Dec 2026)](https://github.com/cainstudio/cain42-superorganism-v6-maximum-evolution-2026-12-15)** | 911-repo census, Darla Brown forensic scope, fail-closed resource governor, 7-role governed organism, 16-seed 13-arm 2-domain G0→G3 study (9,984 dev evals; G1/G2 causal wins + G3 bitvector regression preserved & caught by rollback gate), DISCOP-2 soft yield-ordering bridge (`+0.0417` vs `B_HAND`, `0` losses), 17/17 adversarial suite, 8/8 offline verifier & 7/7 tamper suite (protected datasets untouched) |
| **[External KSR-81R Live Reproduction Record (15 Dec 2026, Class D)](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/external_reproductions/2026-12-15-darla-brown)** | **1 signed external live frozen-engine reproduction attestation verified (`11/11`)** — Darla Brown ([Zenodo `10.5281/zenodo.25246277`](https://zenodo.org/records/25246277), `REPRODUCED` 14/14 primary, 2/2 structural, 0 determinism mismatches, 6 disclosed null-control deviations, Android/Termux `aarch64`, `775.1 s`; raw seed bundle & logs pending Zenodo upload) + 1 earlier unsigned reported re-run ([2026-12-11](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/reported_runs/2026-12-11)). Frozen KSR-81R only (KSR-143R equal-compute correction preserved). |
| **[DISCOP-2 Successor Mission Qualification (NEWEST, 15 Dec 2026)](https://github.com/cainstudio/cain42-discop2-successor-qualification)** | DISCOP-1 forensic reconciliation, exactness-screened autonomous inverses, genuine recursive R2 (12/12 frozen seeds, $p_1=0.0002$), actual spent-ops parity (`0.923×` plain, `0.997×` hand), pre-launch RFC-3161 TSA, 7/7 tamper suite & Phase-III preregistration draft |
| **[DISCOP-1 Autonomous Discovery Qualification (15 Dec 2026, Historical)](https://github.com/cainstudio/cain42-discop1-qualification)** | Frozen 24-seed pilot (28,080 evals), 20-arm causal matrix, library-learning failure diagnosis, operator provenance, Gate A–H ledger & offline verifier |
| **[Central GitHub evidence hub](https://github.com/cainstudio/cain42-agi-rsi-evidence-2026-12-14/blob/main/AGI_RSI_EVIDENCE_HUB.md)** | Every major evidence surface, decisive study family, negative, verifier, replication kit, and qualification gate |
| **[Research headquarters](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14)** | 249 sealed RSI studies, current conclusions and offline verifiers |
| **[All 667 research repositories](EVIDENCE_INDEX.md)** | Every public evidence repository, grouped |
| **[Final report](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/FINAL_REPORT.md)** | Each main claim with its result, control and limits |
| **[Negative results](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/NEGATIVE_RESULTS.md)** | What did not work |
| **[Corrections](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/corrections-2026-12-15/README.md)** | What we got wrong and fixed |
| **[Test it yourself](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/corrections-2026-12-15/START_HERE.md)** | Starting point for outside replicators |
| **[RSI leadership qualification](https://github.com/cainstudio/cain42-agi-rsi-evidence-2026-12-14/blob/main/qualification-2026-12-15/README.md)** | NOT ACHIEVED · G1–G5/G8 `NOT_STARTED`, G6/G7 `PARTIAL` · internal assessment |

**What the evidence shows so far** (internal results on small constructed tasks, study RSI-SO-2)

- A system that updates its own discovery policy beat its first-order twin at about equal compute: **+0.040** [+0.011, +0.070].
- It beat compute-matched search by **+0.129** [+0.104, +0.154], using 0.807 times the operations.
- Gains did **not** compound across generations: **+0.023** [−0.021, +0.067].
- **Correction:** switching on every hand-written option, with no recursion, scored higher (0.964 against 0.921), and the recursive system used 6.6 times more operations. The gains above are partly rediscovery of the designers' settings. [Ninth correction](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/corrections-2026-12-15/all-options-on/README.md)

**Newest qualification record: DISCOP-2 Successor Mission** (15 December 2026 — frozen 12-seed 14-arm Phase-II validation, 24,864 evals, pre-launch Sectigo RFC-3161 TSA `14:51:16 GMT < exec start 14:53:27Z`, 7/7 tamper suite pass; development/validation families only, protected Phase III stopped pending external review & explicit authorization)

| Question (Phase-II Frozen Validation, 12 Fresh Seeds `2001..2012`) | Observed Effect (95% CI) | Actual Spent Ops Ratio | Honest Scientific Verdict |
|---|---|---:|---|
| Autonomous recursive `L_G2` vs operator-free `A_PLAIN`? | **+0.0962** cluster (`+0.0907` pooled), Holm $p=0.0004$ (12+/0−) | **`0.923`** | **PASS (7.7% LESS actual compute, zero hidden costs)** |
| `L_G2` vs `G_RANDOM_OPS` / `H_RANDOM_SEARCH` / `I_LIBLEARN` / `F_UNSCREENED_M1`? | **+0.0960** / **+0.1537** / **+0.1012** / **+0.0305** (all 12+/0−, $p \le 0.0007$) | `0.903` / `0.862` / `0.883` / `0.947` | **PASS — causal contribution of exactness-screened inventions established** |
| **Gate F Improver-Level:** Does R2 improve inverse discovery itself (`L_G2` vs `K_NO_REGS` / `M_NONREC`)? | **`8.00` vs `6.08` (+1.92, 12+/0−, $p_1=0.0002$)** / **`6.58` (+1.42, 10+/2 tie, $p_1=0.0010$)** | `32.7k` vs `45.6k` / `41.7k` ops/inv | **Internal Breakthrough (`24/26` R2 inverses directly used R1 regressions at lower ops/inv); external transfer pending** |
| `L_G2` vs frozen handwritten `B_HAND`? | **+0.0053** cluster `[-0.0174, +0.0274]`, Holm $p=0.945$ (8+/4−; `1D-ARC` `+5.1 pp`, FP `42` vs `46`) | **`0.997`** | **Compute parity achieved (`<= 1.00`), but `< 0.05` SESOI over `B_HAND` (not a Gate D confirmatory pass)** |
| Negative twin controls (`A_PLAIN_TWIN`, `B_HAND_TWIN`)? | `-0.0002` / `+0.0039` | `0.998` / `1.002` | **Controls PASS (Null)** |
| Domain-agnostic external transfer (`SyGuS PBE Strings` & `SRBench Equations`)? | Synthetic preflight sanity passed (`rot` via R1 `rev`; `sqrt` via R1 `mul`, `sq`/`abs` rejected) | — | **Gate E `NOT STARTED` — zero protected data accessed; stopped pending authorization** |

**Strict Gate A–H Progression (DISCOP-1 → DISCOP-2):** Gate A `PASSED` · Gate B `PARTIAL` · Gate C `PASSED` · Gate D `PARTIAL` (up from `FAILED`) · Gate E `NOT STARTED` · Gate F `PARTIAL` (up from `FAILED`) · Gate G `NOT STARTED` · Gate H `PARTIAL` (both freeze flaws resolved for validation; confirmatory pending) · **LIB-2 remains ON HOLD.**  
Verify offline in 3 seconds: `git clone https://github.com/cainstudio/cain42-discop2-successor-qualification.git && cd cain42-discop2-successor-qualification && python3 -I verify_successor_offline.py`  
[Successor Report](https://github.com/cainstudio/cain42-discop2-successor-qualification/blob/main/SUCCESSOR_QUALIFICATION_REPORT.md) · [DISCOP-1 Forensic Reconciliation](https://github.com/cainstudio/cain42-discop2-successor-qualification/blob/main/forensics/FORENSIC_RECONCILIATION_REPORT.md) · [Gate E Preflight](https://github.com/cainstudio/cain42-discop2-successor-qualification/blob/main/docs/EXTERNAL_TRANSFER_PREFLIGHT.md) · [Proposed Phase-III Preregistration](https://github.com/cainstudio/cain42-discop2-successor-qualification/blob/main/docs/PROPOSED_CONFIRMATORY_PREREGISTRATION.md) · [External Replication Kit](https://github.com/cainstudio/cain42-discop2-successor-qualification/blob/main/docs/EXTERNAL_REPLICATION_PROTOCOL.md)

**Prior historical record: DISCOP-1 Autonomous Discovery Qualification** (15 December 2026 — frozen 24-seed pilot + 10-seed 20-arm causal matrix + 4-seed library-learning failure diagnosis; development families only, zero protected tasks accessed)

Can CAIN-42 autonomously invent reusable discovery operators that improve discovery, beat strong compute-matched alternatives, and show second-order recursive self-improvement?

| Question | Observed Effect (95% CI) | Spent Ops Ratio | Honest Scientific Verdict |
|---|---|---:|---|
| Beats operator-free baseline from scratch (`N: G1 − STATIC`, 24 seeds)? | **+0.0476** `[+0.0233, +0.0741]`, Holm $p=0.0003$ (19+/2−) | `1.037` | **Real causal gain on `list` (+0.0507), near-zero on `1D-ARC` (+0.0046); ratio > 1.00** |
| Beats random operators (`N: G1 − SHUFFLED`) & lib-learning (`N: G1 − LIBLEARN`)? | **+0.0699** / **+0.0514** (both Holm $p \le 0.0003$) | `0.932` / `0.998` | **Yes — not explained by library size, randomness, or macro compression** |
| Beats strongest frozen handwritten baseline (`H: G1 − STATIC` / `N: G1 − H_STATIC`)? | **−0.0116** `[-0.0278, +0.0040]` / **−0.0441** | `1.095` / `1.122` | **No (FAIL) — earlier 148 vs 147 dev pilot was noise** |
| Second-order recursive improvement (`H: G2 − G0R2` / `N: G2 − G0R2`)? | **+0.0015** (13/24 identical) / **−0.0094** | `1.000` / `1.002` | **No (FAIL) — zero second-order RSI observed** |
| Causal slot ablation (`E_ONLY_SAME_SLOT_AS_HAND` vs `E_ONLY_OTHER_SLOTS`, 10 seeds)? | **+0.0805** (10+/0−) vs **−0.0104** (1+/8−) | — | **100% of gain comes from rediscovering exact `HAND`-slot inverses; non-injective padders hurt** |
| Autonomous left-inverse screen repair (`C_INVENTED_EXACT_ONLY − C_INVENTED`)? | **+0.0211** `[+0.0039, +0.0408]` (9+/0−) | lower eval ops | **Recovers 90.9% of `B_HAND` lift (0.3189 vs 0.3266); still does not beat `B_HAND`** |
| Why standard library learning (`LIBLEARN`) failed (`libdiag.py`, 4 seeds)? | **−0.0420** (20k) / **−0.0380** (80k) | `2.00–2.13×` lvl 4–5 | **Search-space expansion (~57%) + eval overhead (~43%); even oracle test macros lose** |
| Rebuilt positive control (`PC_ADMITTED − N_STATIC`) & negative twins? | **+0.0893** (24/24 seeds) · twins `-0.0015` / `+0.0019` | `0.951` | **Controls PASS** |

**Strict Gate A–H Status:** Gate A `PARTIAL` · Gate B `PARTIAL` · Gate C `PARTIAL` · Gate D `FAILED` · Gate E `NOT STARTED` · Gate F `FAILED` · Gate G `NOT STARTED` · Gate H `PARTIAL` · **LIB-2 remains ON HOLD.**  
Verify offline in 3 seconds: `git clone https://github.com/cainstudio/cain42-discop1-qualification.git && cd cain42-discop1-qualification && python3 verify_offline.py`  
[Full Qualification Report](https://github.com/cainstudio/cain42-discop1-qualification/blob/main/QUALIFICATION_REPORT.md) · [Operator Provenance](https://github.com/cainstudio/cain42-discop1-qualification/blob/main/OPERATOR_PROVENANCE.md) · [Causal Matrix & 24-Seed Stats](https://github.com/cainstudio/cain42-discop1-qualification/blob/main/CAUSAL_MATRIX_AND_STATS.md) · [Library Diagnosis](https://github.com/cainstudio/cain42-discop1-qualification/blob/main/LIBRARY_LEARNING_DIAGNOSIS.md) · [Transfer & Successor Protocols](https://github.com/cainstudio/cain42-discop1-qualification/blob/main/TRANSFER_AND_SUCCESSOR_PROTOCOL.md)

**Prior result: IGNITION-1, second pilot** (15 December 2026, 40 lineages)

Can an improver that has improved itself do better than the original, at the same cost?

| Question | Difference (95% interval) | Answer |
|---|---|---|
| Does the improved improver beat the weak original? | +0.217 (+0.190 to +0.243) | Yes |
| Does using its own improved improvers help a lineage? | +0.003 (−0.003 to +0.009) | No gain found |
| Do gains compound after the first improvement? | +0.001 (−0.021 to +0.029) | No gain found |
| Does it beat a simple human design (tuned annealing)? | −0.003 (−0.021 to +0.013) | No, about level |

Equal-cost, positive-control and negative-control checks passed. The first improved version already reached about the human level, so there was little room left for compounding to show. This is an internal development pilot on small constructed problems, not preregistered and not independently replicated. [Full results, data and limits](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/leadership-2026-12-15/ignition1/v2/README.md)

Sections below this point are older and kept as written. Where they say gains "compound", the headquarters gives the current position: compounding improvement is not established.

“AGI–RSI superorganism” names the research program and goal, not a demonstrated AGI classification. Failures and null results remain first-class evidence.
<!-- CAIN42-HEADQUARTERS:END -->

> ## 🧬 PINNED — CAIN-42 RSI-SO-4 (2026-12-12)
>
> **From identical empty-library starting conditions, CAIN's successor improver beats its predecessor: +0.2545 / +0.3045, at 0.69× / 0.67× operations, zero false positives.**
>
> - Compositional V5+V6 vs V5 alone: **+0.0818 / +0.1045**
> - Successor V5+V6 final: **0.8818 / 0.9182**; predecessor: **0.6273 / 0.6136**
> - All five primary gates pass on both salts with Holm correction.
> - **HO7 selector:** complexity penalty fixes HO6 capability (+0.1503) but costs 1.165× ops → **NOT_SUPPORTED** by the 1.10× gate.
> - **SO-3 third-order trigger selection: NOT SUPPORTED** (adaptive 3.6–3.8× compute, no gain).
> - Not AGI, not Level E, not independent external replication.
>
> [Evidence repo](https://github.com/cainstudio/cain-42-meta-evolution-2026-12-12) · [Release](https://github.com/cainstudio/cain-42-meta-evolution-2026-12-12/releases/tag/cain42-meta-2026-12-12) · [Dataset](https://huggingface.co/datasets/vicentenoriega/cain42-meta-evolution-2026-12-12) · [Space](https://huggingface.co/spaces/vicentenoriega/cain42-meta-evolution) · [Pinned disclosure](https://cainstudio.online/public-disclosure-2026-12-12-meta.html)
>
> AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Internal study



> ## 🧬 PINNED — CAIN-42 RSI mission (2026-12-12)
>
> **CAIN-42 beats the human-designed mechanism at equal nominal budget.** Two independent fresh drand seed sets: **+0.1389 / +0.1478**. It also beats the previous AI stream by **+0.0733 / +0.0733** while using **0.70×** the operations, with **zero false positives**.
>
> **Second-order RSI: NOT SUPPORTED** (+0.0175 / +0.0200, below the preregistered +0.05 SESOI). The failure is preserved.
>
> [Evidence repository](https://github.com/cainstudio/cain-42-rsi-mission-2026-12-12) · [Release](https://github.com/cainstudio/cain-42-rsi-mission-2026-12-12/releases/tag/cain42-rsi-2026-12-12) · [Dataset](https://huggingface.co/datasets/vicentenoriega/cain42-rsi-2026-12-12) · [Space](https://huggingface.co/spaces/vicentenoriega/cain42-rsi) · [Pinned disclosure](https://cainstudio.online/public-disclosure-2026-12-12.html)
>
> AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Internal study

<!-- CAIN42-HEADLINE-SOP-2026-12-09:BEGIN -->
> *"When tasks share hidden structure, CAIN-42's improver rewrites its own search procedure and beats the strongest fixed method — including one with 4× the compute — and the gain compounds. Sealed, preregistered, failures included."*

### Second-Order Search Procedure Series: `SOP-1` → `SOP-5` (`OMEGA-000002132` – `OMEGA-000002136`, 2026-12-09)
- **SOP-3 (`OMEGA-000002134 ALLOWED`) — `SECOND_ORDER_SUPPORTED_UNDER_SHARED_STRUCTURE`:** `SHARED` `LEARN = 0.999792` vs `FIRST_ORDER = 0.762596` (`+0.2372`), `BEST_FIXED_2X = 0.775243`, **`BEST_FIXED_4X = 0.798411` (`+0.2014`)**, `RANDLINK = 0.764822`; `DRIFT` `LEARN = 0.839288` vs `BEST_FIXED_4X = 0.806020` (`+0.0333`); `NULL` `0.763238` vs `0.761654`. *(Honest limitation preserved: the drift-memory update rule in SOP-3 was human-designed.)*
- **Published negatives preserved:** `SOP-1` (`OMEGA-000002132` `NOT_SUPPORTED`), `SOP-2` (`OMEGA-000002133` `NOT_SUPPORTED`), `SOP-4` (`OMEGA-000002135` `NOT_SUPPORTED` — autonomous rule rewrite lost to random search over 1,152 rules by `-0.012`), `SOP-5` (`OMEGA-000002136` `NOT_SUPPORTED` — real-model self-notes).

**Official Hugging Face Collection:** [https://huggingface.co/collections/vicentenoriega/cain-42-public-rsi-evidence-firme-ai-corporation-6b19138bffc91c94894c448f](https://huggingface.co/collections/vicentenoriega/cain-42-public-rsi-evidence-firme-ai-corporation-6b19138bffc91c94894c448f)
<!-- CAIN42-HEADLINE-SOP-2026-12-09:END -->

<!-- CAIN42-FLAGSHIP-HUBS:BEGIN -->
## Official Flagship Hubs — CAIN-42 (FIRME AI CORPORATION)

> **CAIN-42 is an AGI–RSI superorganism** — a governed collective intelligence running on a Byzantine trust fabric by **FIRME AI CORPORATION** (Vincent Noriega & co-founders).  
> **Mandatory Status:** **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification: [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (signed paid offline review, 165 checks across 100 repositories) · [Darla Brown](https://zenodo.org/records/25246277) (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; run output not public yet).**  
> **Qualifier:** Superorganism capability not supported by E155 (sealed, preregistered); E356 supports only governed collective correctness under Byzantine error (colonies vs single researchers, preregistered).

This GitHub account hosts 880+ historical sealed study repositories (retained permanently so cryptographic links never break). **Start with these 4 consolidated flagship hubs:**

| Hub | Purpose | Link |
|---|---|---|
| **1. Architecture & Master Index** | Canonical CAIN-42 overview, whitepapers, & governance architecture | [`CAIN-42-Superorganism`](https://github.com/cainstudio/CAIN-42-Superorganism) |
| **2. External Benchmarks & RSI Lab** | Standardized third-party benchmarks (**EXTBENCH-RSI-1 · `OMEGA-000002138`**, **E280**), notebooks & raw rows | [`cain-42-rsi-lab`](https://github.com/cainstudio/cain-42-rsi-lab) |
| **3. 60-Second Independent Verification** | Standalone zero-import offline verifiers, tamper suites & external auditor submission kit | [`cain-43-independent-reproduction`](https://github.com/cainstudio/cain-43-independent-reproduction) |
| **4. Technical Papers & Preprints** | Formal RSI preprints, published negative results & arXiv/OpenReview submission drafts | [`cain42-rsi-papers`](https://github.com/cainstudio/cain42-rsi-papers) |

**Live Public Surfaces:** [cainstudio.online](https://cainstudio.online/) (Runtime & Evidence Index) · [clawx.click/evidence/](https://clawx.click/evidence/) (ClawX Public Cryptographic Evidence Registry — 1,210+ bundles, 45,290+ SHA-256 files) · [mcpgate.online](https://mcpgate.online/) (Default-Deny MCP Execution Boundary) · [Hugging Face (`vicentenoriega`)](https://huggingface.co/vicentenoriega)

### Newest Standardized External Benchmark: `EXTBENCH-RSI-1` (`OMEGA-000002138 ALLOWED`)
- **6 canonical third-party public datasets** (UCI Breast Cancer, Digits, Wine, Iris, Diabetes + StatLib California Housing 4k), 3 fixed seeds, 24-eval budget/arm, preregistered hypotheses:
  - **H2 (CAIN-42 L1 vs Compute-Matched Random Search):** **SUPPORTED** (`+0.006209` mean delta, 4/6 datasets; California Housing `0.6237 → 0.7789 R²`)
  - **H1 (L1 vs Fixed Baseline):** **NOT_SUPPORTED** (`+0.022857` mean delta, 3/6 datasets; below preregistered 5/6 win bar)
  - **H3 (L2 Meta-RSI vs L1, same budget):** **META_NOT_SUPPORTED** (`+0.005718` mean delta, 2/6 datasets)
  - **H4 (MCPGate Single-Use Ed25519 Governance):** **PASS** (`864/864` evals + `71/71` promotions gated, `941`-record unbroken hash chain, `7/7` adversarial probes blocked, `0` unauthorized effects)
- **Verify offline in 10 seconds:** `python3 -I verify_cain42_external.py` (in [`cain-43-independent-reproduction`](https://github.com/cainstudio/cain-43-independent-reproduction)) · [Sealed Bundle on ClawX](https://clawx.click/evidence/extbench-rsi-1-canonical-ml-2026-12-09/)
<!-- CAIN42-FLAGSHIP-HUBS:END -->

<!-- AGI-RSI-PORTAL:BEGIN -->
## Live AGI–RSI evidence portal

**[Open the AGI–RSI Lab →](https://cainstudio.github.io/cain-42-agi-rsi-portal/lab/)** Every RSI study with its sealed verdict and OMEGA seal, newest seals first, charts by verdict and line of work, search across all studies, and an in-browser file-integrity verifier for every bundle. Negatives included. Rebuilt from the seal index every 6 hours. Repo: [cain-42-agi-rsi-portal](https://github.com/cainstudio/cain-42-agi-rsi-portal).

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED** · External verification: [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (signed paid offline review, 165 checks across 100 repositories) · [Darla Brown](https://zenodo.org/records/25246277) (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; run output not public yet)
<!-- AGI-RSI-PORTAL:END -->

<!-- RSI-COMPOUNDING-EVIDENCE:BEGIN -->
## Recursive intelligence compounding evidence · December 2026

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

CAIN-42 now has decision-grade evidence of **compounding adaptation** and **compounding synthesis** in constructed worlds. These KSR-47 to KSR-52 results are internal studies.

- **Evidence index:** https://github.com/cainstudio/cain-42-rsi-compounding
- **Live dashboard:** https://cainstudio.github.io/cain-42-rsi-compounding/
- **Strongest adaptation (KSR-47, HMM):** regret 2.279 → 0.353; trials 2.300 → 0.230; oracle-level.
- **Strongest synthesis (KSR-52):** +0.1375, 95% CI [0.1080, 0.1670], MDE 0.0416, 20/20 seeds.
- **Nulls preserved:** KSR-48/49/50/51 (four synthesis mechanisms that did not beat equal-compute uniform search).
- **External reproduction:** 1 signed and published, of the frozen KSR-81R engine, by [Darla Brown](https://zenodo.org/records/25246277); run output not public yet. A Merkle root proves record integrity, not scientific truth.
<!-- RSI-COMPOUNDING-EVIDENCE:END -->

# CAIN-42 — AGI–RSI research organism

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

CAIN-42 is a governed collective intelligence on a Byzantine trust fabric. It doesn't read prompts; it gates actions.

Every repository below is real evidence with a verifier, or the navigation to it. Negatives are kept. The seal index is the authority: DENIED and unsealed records are not published as evidence.

**Start with** [cain-42-rsi-evidence](https://github.com/cainstudio/cain-42-rsi-evidence) (688 sealed bundles + clean-copy auditor) and [cain-42-claim-verification-craft](https://github.com/cainstudio/cain-42-claim-verification-craft) (the audit of the audits).

## The map

### Start here

- **[cain-42-rsi-lab](https://github.com/cainstudio/cain-42-rsi-lab)** — The 8–14 hour lab: 696-bundle registry, paired rows, six notebooks that recompute the published statistics, exercises with expected answers.
- **[cain-42-always-no](https://github.com/cainstudio/cain-42-always-no)** — The gate demo: NO by default; prove the action and it says YES with a receipt you can verify offline.
- **[CAIN-42-Superorganism](https://github.com/cainstudio/CAIN-42-Superorganism)**
- **[cain-42-rsi-evidence](https://github.com/cainstudio/cain-42-rsi-evidence)** — The atlas: every sealed RSI bundle, 695 of them, with the clean-copy auditor.
- **[cain-42-verifier-kits](https://github.com/cainstudio/cain-42-verifier-kits)** — OMEGA seal index, offline verifiers and clean-copy reviewer kits.
- **[cain-42-claim-verification-craft](https://github.com/cainstudio/cain-42-claim-verification-craft)** — Audits the audit: mutation score of our statistics, a false-safe product gate, pilot-to-sealed flips.
- **[cain-42-operational-incidents](https://github.com/cainstudio/cain-42-operational-incidents)** — Our own PBFT safety incidents, quarantines and forensic audits, unedited.

### Verification wave — try to break the work

- **[cain-42-rsi-reanalysis](https://github.com/cainstudio/cain-42-rsi-reanalysis)** — Recomputes all 50 RSD-1 contrasts from the paired rows with scipy: 50/50, 0 mismatches.
- **[cain-42-verifier-redteam](https://github.com/cainstudio/cain-42-verifier-redteam)** — Flips one byte in eight published bundles and requires each verifier to reject: 8/8 rejected.
- **[cain-42-reproduce](https://github.com/cainstudio/cain-42-reproduce)** — One container, one command, the eight claim dossiers verified.
- **[cain-42-corpus-manifest](https://github.com/cainstudio/cain-42-corpus-manifest)** — Every OMEGA-ALLOWED bundle, seal and Merkle root in one hashed manifest.
- **[cain-42-claim-graph](https://github.com/cainstudio/cain-42-claim-graph)** — Claims, support and contradictions as a traversable graph.
- **[cain-42-external-review-ledger](https://github.com/cainstudio/cain-42-external-review-ledger)** — The external-review status as data: signed external reports so far, and what would count.
- **[cain-42-rsi-falsification](https://github.com/cainstudio/cain-42-rsi-falsification)** — Eight claims, eight falsifiers, eight commands.
- **[cain-42-rsi-preregistrations](https://github.com/cainstudio/cain-42-rsi-preregistrations)** — What was fixed before the run, per study.
- **[cain-42-rsi-corrections](https://github.com/cainstudio/cain-42-rsi-corrections)** — Every deviation, analysis correction and erratum, first-class.
- **[cain-42-rsi-limitations](https://github.com/cainstudio/cain-42-rsi-limitations)** — Every stated limit, in the study's own words.
- **[cain-42-rsi-tamper-suite](https://github.com/cainstudio/cain-42-rsi-tamper-suite)** — Every mutation the evidence was tested against.

### Claim dossiers — one claim, its support and its counter-evidence

- **[cain-42-claim-inheritance](https://github.com/cainstudio/cain-42-claim-inheritance)** — Tests the load-bearing claim: does an inherited improvement beat a cold search at equal budget? Publishes the negative cross-lineage result beside it.
- **[cain-42-claim-discovery-allocation](https://github.com/cainstudio/cain-42-claim-discovery-allocation)** — Prices the next experiment: SESOI, MDE, and the budget at which the method stops helping.
- **[cain-42-claim-governed-memory](https://github.com/cainstudio/cain-42-claim-governed-memory)** — Many agents, one memory: measures the content dividend and the equal-content null.
- **[cain-42-claim-poison-boundary](https://github.com/cainstudio/cain-42-claim-poison-boundary)** — Where a governed memory breaks under a liar, including what no quorum can fix.
- **[cain-42-claim-verification-craft](https://github.com/cainstudio/cain-42-claim-verification-craft)** — Audits the audit: mutation score of our statistics, a false-safe product gate, pilot-to-sealed flips.
- **[cain-42-claim-real-workloads](https://github.com/cainstudio/cain-42-claim-real-workloads)** — The answer to 'is any of this real?': real traffic, real source, real keys — with each limit stated.
- **[cain-42-claim-cross-host-durability](https://github.com/cainstudio/cain-42-claim-cross-host-durability)** — Remote-only proof, chained epochs, partition recovery — inside one administrative domain.
- **[cain-42-claim-model-proposed-rsi](https://github.com/cainstudio/cain-42-claim-model-proposed-rsi)** — A real model proposes; a separate verifier decides. The model is never the judge.

### Deep dossiers — reading, operations, real workloads

- **[cain-42-rsi-papers](https://github.com/cainstudio/cain-42-rsi-papers)** — Every final report and PDF, indexed to its bundle and seal, for reading.
- **[cain-42-operational-incidents](https://github.com/cainstudio/cain-42-operational-incidents)** — Our own PBFT safety incidents, quarantines and forensic audits, unedited.
- **[cain-42-real-workloads](https://github.com/cainstudio/cain-42-real-workloads)**
- **[cain-42-model-backed-rsi](https://github.com/cainstudio/cain-42-model-backed-rsi)**
- **[cain-42-governed-memory-rsi](https://github.com/cainstudio/cain-42-governed-memory-rsi)**
- **[cain-42-retrieval-trust-line](https://github.com/cainstudio/cain-42-retrieval-trust-line)**

### RSI lines

- **[cain-42-ksr-early-rsi](https://github.com/cainstudio/cain-42-ksr-early-rsi)**
- **[cain-42-ksr-open-ended-rsi](https://github.com/cainstudio/cain-42-ksr-open-ended-rsi)**
- **[cain-42-ksr-governed-memory-rsi](https://github.com/cainstudio/cain-42-ksr-governed-memory-rsi)**
- **[cain-42-rsi-rungs](https://github.com/cainstudio/cain-42-rsi-rungs)**
- **[cain-42-rsi-depth-series](https://github.com/cainstudio/cain-42-rsi-depth-series)**
- **[cain-42-level-e-program](https://github.com/cainstudio/cain-42-level-e-program)**
- **[cain-42-ace-cognition](https://github.com/cainstudio/cain-42-ace-cognition)**
- **[cain-42-arc-object-centric](https://github.com/cainstudio/cain-42-arc-object-centric)**
- **[cain-42-rsi-lineage-tests](https://github.com/cainstudio/cain-42-rsi-lineage-tests)**
- **[cain-42-rsi-decidability](https://github.com/cainstudio/cain-42-rsi-decidability)**
- **[cain-42-meta-research-labs](https://github.com/cainstudio/cain-42-meta-research-labs)**
- **[cain-42-inheritance-organisms](https://github.com/cainstudio/cain-42-inheritance-organisms)**
- **[cain-42-sia-discovery-science](https://github.com/cainstudio/cain-42-sia-discovery-science)**

### Sealed milestone slices

- **[cain-42-rsi-milestones-e100-e199](https://github.com/cainstudio/cain-42-rsi-milestones-e100-e199)**
- **[cain-42-rsi-milestones-e200-e299](https://github.com/cainstudio/cain-42-rsi-milestones-e200-e299)**
- **[cain-42-rsi-milestones-e300-e349](https://github.com/cainstudio/cain-42-rsi-milestones-e300-e349)**
- **[cain-42-rsi-milestones-e350-e399](https://github.com/cainstudio/cain-42-rsi-milestones-e350-e399)**
- **[cain-42-rsi-milestones-e400-e449](https://github.com/cainstudio/cain-42-rsi-milestones-e400-e449)**
- **[cain-42-rsi-milestones-e450-e499](https://github.com/cainstudio/cain-42-rsi-milestones-e450-e499)**
- **[cain-42-rsi-milestones-e500-plus](https://github.com/cainstudio/cain-42-rsi-milestones-e500-plus)**
- **[cain-42-rsi-certificates](https://github.com/cainstudio/cain-42-rsi-certificates)**
- **[cain-42-conformal-forecast-line](https://github.com/cainstudio/cain-42-conformal-forecast-line)**
- **[cain-42-experiment-governance](https://github.com/cainstudio/cain-42-experiment-governance)**
- **[cain-42-approval-and-triage](https://github.com/cainstudio/cain-42-approval-and-triage)**
- **[cain-42-surface-verifiers](https://github.com/cainstudio/cain-42-surface-verifiers)**
- **[cain-42-rsi-negative-results](https://github.com/cainstudio/cain-42-rsi-negative-results)** — 216 negative and partial results, labelled exactly as sealed.

### Executed experiments — new evidence, 60,000 runs

- **[cain-42-rsi-exp-001](https://github.com/cainstudio/cain-42-rsi-exp-001)** — EXP-1: verified inheritance beats cold, random and double compute; uncurated growth loses to frozen (H4 failed). 20,000 runs.
- **[cain-42-rsi-exp-002](https://github.com/cainstudio/cain-42-rsi-exp-002)** — EXP-2: usage-count curation does not recover the frozen library and does not beat double compute. Retention is the bottleneck. 20,000 runs.
- **[cain-42-rsi-exp-003](https://github.com/cainstudio/cain-42-rsi-exp-003)** — EXP-3: held-out admission repairs an incomplete library to 1.000 without an oracle, beating growth, curation and double compute. FALSEWORK REAL; witness audited. 20,000 runs.

### Competitive landscape and depth evidence

- **[cain-42-competitive-landscape](https://github.com/cainstudio/cain-42-competitive-landscape)** — Sourced side-by-side comparison with MCP gateways, agent security, governance, memory, RSI labs and BFT — including where CAIN is behind.
- **[cain-42-benchmark-memory-sanitizer](https://github.com/cainstudio/cain-42-benchmark-memory-sanitizer)** — External benchmark on deepset/prompt-injections: recall 0.333, precision 1.000, FPR 0.000.
- **[cain-42-benchmark-trust-kernel](https://github.com/cainstudio/cain-42-benchmark-trust-kernel)** — 1,800 evaluations; p50 33.5 ms; 46,800 checks; benign reads denied 279/300 (published).
- **[cain-42-formal-verification](https://github.com/cainstudio/cain-42-formal-verification)** — TLA+ specs and raw TLC results: two bounded VALID, three incomplete at 900 s — not proofs.
- **[cain-42-rsi-reanalysis](https://github.com/cainstudio/cain-42-rsi-reanalysis)** — Recomputes all 50 RSD-1 contrasts from the paired rows with scipy: 50/50, 0 mismatches.
- **[cain-42-verifier-redteam](https://github.com/cainstudio/cain-42-verifier-redteam)** — Flips one byte in eight published bundles and requires each verifier to reject: 8/8 rejected.

### Verified services — recorded local test runs

- **[cain-42-service-trust-state-engine](https://github.com/cainstudio/cain-42-service-trust-state-engine)** — Verified service — 62 tests pass; source withheld; API and limits stated.
- **[cain-42-service-shadow-agent-scanner](https://github.com/cainstudio/cain-42-service-shadow-agent-scanner)**
- **[cain-42-service-tee-verifier](https://github.com/cainstudio/cain-42-service-tee-verifier)**
- **[cain-42-service-mcts-engine](https://github.com/cainstudio/cain-42-service-mcts-engine)**
- **[cain-42-service-decision-intelligence](https://github.com/cainstudio/cain-42-service-decision-intelligence)**
- **[cain-42-service-swarm-orchestrator](https://github.com/cainstudio/cain-42-service-swarm-orchestrator)**
- **[cain-42-service-adversarial-fuzzer](https://github.com/cainstudio/cain-42-service-adversarial-fuzzer)**
- **[cain-42-service-crucible](https://github.com/cainstudio/cain-42-service-crucible)**
- **[cain-42-service-memorymesh](https://github.com/cainstudio/cain-42-service-memorymesh)**

### Verified tools — recorded local test runs

- **[cain-42-tool-vericoding-gate](https://github.com/cainstudio/cain-42-tool-vericoding-gate)**
- **[cain-42-tool-derivation-copilot](https://github.com/cainstudio/cain-42-tool-derivation-copilot)**
- **[cain-42-tool-pii-redactor](https://github.com/cainstudio/cain-42-tool-pii-redactor)**
- **[cain-42-tool-content-provenance](https://github.com/cainstudio/cain-42-tool-content-provenance)**
- **[cain-42-tool-guardian-scorecard](https://github.com/cainstudio/cain-42-tool-guardian-scorecard)**
- **[cain-42-tool-multi-agent-failure-tracer](https://github.com/cainstudio/cain-42-tool-multi-agent-failure-tracer)**
- **[cain-42-tool-actionproof](https://github.com/cainstudio/cain-42-tool-actionproof)**
- **[cain-42-tool-agent-id](https://github.com/cainstudio/cain-42-tool-agent-id)**
- **[cain-42-tool-agent-marketplace](https://github.com/cainstudio/cain-42-tool-agent-marketplace)**

### Catalogue products — self-tested

- **[cain-42-product-governance-receipts](https://github.com/cainstudio/cain-42-product-governance-receipts)**
- **[cain-42-product-verify](https://github.com/cainstudio/cain-42-product-verify)**
- **[cain-42-product-governance-proof](https://github.com/cainstudio/cain-42-product-governance-proof)**
- **[cain-42-product-evidence-cloud](https://github.com/cainstudio/cain-42-product-evidence-cloud)**
- **[cain-42-product-proof-exchange](https://github.com/cainstudio/cain-42-product-proof-exchange)**
- **[cain-42-product-enterprise-verification](https://github.com/cainstudio/cain-42-product-enterprise-verification)**
- **[cain-42-product-governance-certificates](https://github.com/cainstudio/cain-42-product-governance-certificates)**
- **[cain-42-audit-product-insurance-brief](https://github.com/cainstudio/cain-42-audit-product-insurance-brief)**
- **[cain-42-audit-product-safety-pack](https://github.com/cainstudio/cain-42-audit-product-safety-pack)**
- **[cain-42-audit-product-fleet-passport](https://github.com/cainstudio/cain-42-audit-product-fleet-passport)**
- **[cain-42-audit-product-policy-redteam](https://github.com/cainstudio/cain-42-audit-product-policy-redteam)**
- **[cain-42-audit-product-black-box](https://github.com/cainstudio/cain-42-audit-product-black-box)**
- **[cain-42-audit-product-fix-prove](https://github.com/cainstudio/cain-42-audit-product-fix-prove)**
- **[cain-42-audit-product-mcp-review](https://github.com/cainstudio/cain-42-audit-product-mcp-review)**

### Trust fabric, products and evidence

- **[cain-42-pbft-cluster](https://github.com/cainstudio/cain-42-pbft-cluster)**
- **[cain-42-omega-seal](https://github.com/cainstudio/cain-42-omega-seal)**
- **[cain-42-omega-seal-and-pbft-anchoring](https://github.com/cainstudio/cain-42-omega-seal-and-pbft-anchoring)**
- **[cain-42-governed-organism](https://github.com/cainstudio/cain-42-governed-organism)**
- **[cain-42-proof-carrying-agency](https://github.com/cainstudio/cain-42-proof-carrying-agency)**
- **[cain-42-formal-assurance](https://github.com/cainstudio/cain-42-formal-assurance)**
- **[cain-42-vagi-agents](https://github.com/cainstudio/cain-42-vagi-agents)**
- **[cain-42-agentic-75](https://github.com/cainstudio/cain-42-agentic-75)** — Index of 75 Agentic-75 products; each SKU has its own repo with a signed sample and published rules.
- **[cain-42-mcpgate](https://github.com/cainstudio/cain-42-mcpgate)**
- **[cain-42-keystone](https://github.com/cainstudio/cain-42-keystone)**
- **[cain-42-falsework](https://github.com/cainstudio/cain-42-falsework)**
- **[cain-42-proofloop](https://github.com/cainstudio/cain-42-proofloop)**
- **[cain-42-swarm-workforce](https://github.com/cainstudio/cain-42-swarm-workforce)**
- **[cain-42-nullius-verifiers](https://github.com/cainstudio/cain-42-nullius-verifiers)**
- **[cain-42-trust-fabric-evidence](https://github.com/cainstudio/cain-42-trust-fabric-evidence)**
- **[cain-42-real-workloads](https://github.com/cainstudio/cain-42-real-workloads)**
- **[cain-42-early-rsi-e129-e300](https://github.com/cainstudio/cain-42-early-rsi-e129-e300)**
- **[cain-42-frontier-research-lines](https://github.com/cainstudio/cain-42-frontier-research-lines)**
- **[cain-42-governed-shared-memory](https://github.com/cainstudio/cain-42-governed-shared-memory)**
- **[cain-42-superorganism-quorum-laws](https://github.com/cainstudio/cain-42-superorganism-quorum-laws)** — 344 sealed bundles for the superorganism claim, with SUPERORGANISM.md: seven conditions, seven falsifiers, negatives kept.

## Honesty rules

- A seal certifies that CAIN-42 re-ran a bundle's own verifier and the IP guard. It is not proof the claim is true.
- Constructed microcosms are labelled as such; real workloads say they are our own data, not a customer's.
- Signed external reports: **2**: one paid scoped review (independence not established) and one external reproduction of KSR-81R by [Darla Brown](https://zenodo.org/records/25246277) (run output not public yet). No full third-party audit. No AGI. RSI stays experimental.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

<!-- PORTFOLIO-AUDIT:BEGIN -->
## Repository packaging

Every public repository is checked for a license, a disclosure path, topics,
CI, a test, a verifier and a clean mirror. The per-repository result and the
reproduction commands are in **[PORTFOLIO.md](PORTFOLIO.md)**.

This is a packaging grade, not a security audit or a scientific review.
<!-- PORTFOLIO-AUDIT:END -->
