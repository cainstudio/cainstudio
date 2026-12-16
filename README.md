<p align="center"><img src="assets/cain42-banner.svg" alt="CAIN-42, AGI–RSI Super Organism: an experimental research program by FIRME AI CORPORATION" width="100%"></p>

<p align="center">
<img alt="AGI: not established" src="https://img.shields.io/badge/AGI-NOT_ESTABLISHED-6b7280">
<img alt="RSI: experimental" src="https://img.shields.io/badge/RSI-EXPERIMENTAL-b45309">
<img alt="Level E: not established" src="https://img.shields.io/badge/LEVEL_E-NOT_ESTABLISHED-6b7280">
</p>

**CAIN-42 is an experimental research program on recursive self-improvement (RSI).** It builds systems that search for programs, learn from what they find, and try to get better at finding. Then it tests whether that really happened, against fair controls, and publishes the answer either way.

**Where it stands:** learning from its own discoveries works in several of our studies. Improvement that keeps compounding has not been shown.

**[Results](#what-the-evidence-shows) · [Check it yourself](#check-a-result-yourself) · [Take part](#take-part) · [All repositories](EVIDENCE_INDEX.md)**

## What CAIN-42 investigates
Can a computer system discover new algorithms, learn from its own discoveries, carry them into new fields, and improve the way it improves?

"AGI–RSI Super Organism" is the name of that goal, not a measured ability. [Our own audit of the name](https://github.com/cainstudio/cain-42-agi-rsi-claim-audit) found that the evidence does not support it as a claim.

```mermaid
flowchart LR
  A[Problem] --> B[Hypothesis] --> C[Discovery] --> D[Invention]
  D --> E[Implementation] --> F[Verification] --> G[Inheritance] --> H[Improvement]
  H -.->|next generation| A
```

Today, people and AI agents carry out much of this cycle. The engines do the searching, some of the inventing, and the learning from their own finds.

## The Super Organism, part by part

| Capability | Status | What exists today |
|---|---|---|
| Learning from its own discoveries | **Shown in internal studies** | Gains over not learning in [ONJOB-1](https://github.com/cainstudio/cain42-onjob-1-learning-study), [V12](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study) and [SEQREC-1](https://github.com/cainstudio/cain42-seqrec-1-self-training) |
| Evolutionary memory | **Shown, narrowly** | V12 turns solved programs into reusable functions and passes them on. A handwritten library still did better |
| Repeated rounds of improvement | **Experimental, mixed** | Helped in SEQREC-1; levelled off in V12; no benefit in ONJOB-1 |
| Transfer to new fields | **Experimental, mixed** | Some gains on unpractised tasks in SEQREC-1; no clear carry-over to outside tasks in V12 |
| Algorithm invention | **Experimental** | Engines find programs and reusable operations for puzzles. No find has been shown to be new to science |
| Evidence that shows tampering | **Working** | Published hashes, signatures and offline checkers. These prove a record is intact, not that a claim is true |
| Mathematics and formal proof | **In development** | No published proof results yet. Separately, [model checks](https://github.com/cainstudio/cain-42-formal-verification) cover parts of the trust design, within stated limits |
| Scientific discovery and choosing its own experiments | **In development** | In [SCI-1](https://github.com/cainstudio/cain42-sci-1-physics-law-study), an engine learned which experiments to try first, and built new ones from a kit of steps that Claude wrote. **Corrected 16 December:** after a flaw was fixed, the built experiments gave no reliable gain. Separately, a logic-puzzle solver that chose which evidence to ask for beat random choices, 57% against 49% with three extra rows ([RSE-2 follow-up](https://github.com/cainstudio/cain42-rse-2-logiccirc-study/blob/main/followup/REPORT.md)). An AI agent wrote that choosing rule |
| Compiler and systems engineering | **In development** | No published results yet from a learning engine |
| Improving its own improvement method | **Goal** | Not established. In SEQREC-1, V12, ONJOB-1 and MERT-3 the learning method was fixed |

## What the evidence shows
These are our newest controlled studies. All are internal. Each one's plan was published before its final run, except for RSE-2, SCI-1 and the circuit chooser.

| Study | Result | The catch |
|---|---|---|
| **[SEQREC-1](https://github.com/cainstudio/cain42-seqrec-1-self-training)**: number sequences from the public OEIS | Seven rounds of self-training scored **43% higher** than one early round, on all 10 seeds | A better-timed single round was not tested; a follow-up is running. Every version also retrains once more when practice ends. The best version solved 2.8% of sequences |
| **[V12](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study)**: list programs | Recursive teaching beat improving once by **1.06 tasks per 100** | Nothing measurable after generation 3. Spending the practice compute directly on the test solved more |
| **[MERT-3](https://github.com/cainstudio/cain42-mert-3-feedback-study)**: when does feedback help? | It helped with 4,000 practice tasks (**+2.0 points**), not with 80 | Direct search still won by 12 to 41 points |
| **[ONJOB-1](https://github.com/cainstudio/cain42-onjob-1-learning-study)**: learning while working | Learning added **9 to 14 points** | The recursive loop gave no benefit (-1.3 points) |
| **[SCI-1](https://github.com/cainstudio/cain42-sci-1-physics-law-study)**: finding known physics laws by experiment | **Corrected 16 December: no reliable gain.** The engine does build its own experiments, but they solved 78.5% of laws against 75.9% with the given ones, and 67.9% against 68.4% with a 1% measurement error | Our first figures were overstated, because a flaw held back the given experiments. Learning which experiments to try helped at some measurement budgets and hurt at another. Development only |
| **[RSE-2](https://github.com/cainstudio/cain42-rse-2-logiccirc-study)**: why do logic puzzles stay unsolved? | **Negative.** A new search and a new evaluator solved no more (about 9%). With ten times the search, the right circuit is found in 62% of puzzles but simple rules pick it in only 9% to 16% | Exploratory: its plan was not published beforehand |
| **[Circuit chooser](https://github.com/cainstudio/cain42-rse-2-logiccirc-study/blob/main/followup/chooser/REPORT.md)**: can the engine learn which answer to pick? | **Negative.** With learning, 11.6% right on unfamiliar puzzle families; without it, 12.0% | Development only. Claude designed the rules |

In December 2026 we sorted 452 of our own RSI study entries: **none counted as verified RSI**, and 4 as partly verified ([census](https://github.com/cainstudio/CAIN-42-Superorganism#rsi-census-and-ksr-81r-re-run-11-december-2026)).

**What did not work is published too:** [negative results](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/NEGATIVE_RESULTS.md) · [corrections](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/corrections-2026-12-15/README.md) · [dropped ideas](https://github.com/cainstudio/cain42-mert3-dropped-ideas-devlog)

<details>
<summary><b>Every recent study, with limits and exact commits</b></summary>

<!-- CAIN42-HEADQUARTERS:BEGIN -->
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
| **[SCI-1: choosing and building experiments to find physics laws](https://github.com/cainstudio/cain42-sci-1-physics-law-study)** | **Corrected: no reliable gain from experiments the engine built.** The first version reported 75.5% against 71.3%, but a flaw had held back the given experiments. After the fix, on 79 textbook laws and three seeds: 78.5% against 75.9% without measurement error (two laws), 75.1% against 74.3% with a 0.1% error, and 67.9% against 68.4% with a 1% error. Building on its own inventions added nothing without error. A learned order of experiments beat random order by 8 to 9 points within 400 measurements, but was no clear help with plenty, and within 200 was 17.7 and 13.5 points worse at 0.1% and 1% error. **Limits:** development only, known laws, no plan published beforehand. | [`21fe6d7`](https://github.com/cainstudio/cain42-sci-1-physics-law-study/tree/21fe6d7ea20cc76e4482f40a63bd81363c8f4ae4) |
| **[Circuit chooser: can CAIN-42 learn which answer to pick?](https://github.com/cainstudio/cain42-rse-2-logiccirc-study/blob/main/followup/chooser/REPORT.md)** | **Negative result.** Many circuits fit each logic puzzle, so the engine tried to learn which kinds of gate right answers use. On puzzle families it had not practised on, it picked the right circuit in 11.6% of puzzles, against 12.0% for the same rule without learning and 9.8% for picking a smallest circuit. Claude designed the rules; the engine learned the weights. Development only: no plan was published beforehand. **Limits:** the ten splits reuse the same 20 puzzle families, and only one kind of learning was tested. | [`620d498`](https://github.com/cainstudio/cain42-rse-2-logiccirc-study/tree/620d498066c3f594b07ffbc507ec4b00eb54e3b5) |
| **[RSE-2: why better search does not solve LogicCirc](https://github.com/cainstudio/cain42-rse-2-logiccirc-study)** | **Negative result.** On ten seeds, a new bit-packed search solved no more logic puzzles than the baseline (9.1% against 9.3%) at twice the operations, and a new evaluator did not choose better. A simple rule carried over to grid puzzles made them worse (-3.2 points). **Follow-up:** each puzzle shows 8 of 16 truth-table rows, so 256 circuits fit. With ten times the search budget the right one is among the candidates in 62% of puzzles, but simple rules pick it in only 9% to 16%. (Corrected 16 December: an earlier version blamed missing information alone and gave 12.1% as the limit.) **Limits:** exploratory, because the plan was not published beforehand, and 24 puzzles repeat in every seed. All 3,080 rows were rerun with 0 differences. | [`620d498`](https://github.com/cainstudio/cain42-rse-2-logiccirc-study/tree/620d498066c3f594b07ffbc507ec4b00eb54e3b5) |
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
<!-- CAIN42-HEADQUARTERS:END -->

</details>

## Who has checked it
These are three different kinds of evidence, and we keep them apart.

| Kind | What it means | So far |
|---|---|---|
| **Internal result** | We ran it. Some studies were also rescored by a second AI session, which is still internal | Every study above |
| **External attestation** | An outside person checks published files and statistics, and signs a report | **1 signed review:** [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger), 165 checks across 100 repositories. It was paid ($500), and independence is not established |
| **External reproduction** | An outside person reruns our code and compares the results | **1 signed:** [Darla Brown](https://zenodo.org/records/25246277), the frozen KSR-81R engine only, 14 of 14 main checks. Their run output is not public yet |

**Independent external replications:** the verified count is the one signed reproduction above, which reran our own code. A replication with independently written code or new data is still open, and so are all the studies in the results table. KSR-81R itself [shows no second-order gain at equal compute](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/corrections-2026-12-15/README.md#3-ksr-81r).

## Check a result yourself
This recomputes MERT-3's verdicts from its raw scores. It needs git and Python 3, takes seconds, and runs no AI model:
```bash
git clone https://github.com/cainstudio/cain42-mert-3-feedback-study && cd cain42-mert-3-feedback-study
sha256sum -c SHA256SUMS RAW.sha256
python3 analyze.py raw.tsv | diff - RESULTS.txt && echo "same results"
```
The [README there](https://github.com/cainstudio/cain42-mert-3-feedback-study#check-it) also shows how to rerun the whole experiment, in about 20 minutes.

## How the pieces fit

| Part | Role | What it is not |
|---|---|---|
| **CAIN-42 research engines** | Search for programs, learn from them, and run the controlled studies | Not one always-on mind. Each study is its own program |
| **[MCPGate](https://github.com/cainstudio/cain-42-mcpgate)** · [site](https://mcpgate.online/) | Blocks AI tool calls unless they are authorized. In [one live test](https://github.com/cainstudio/cain-42-mcpgate/tree/main/evidence/mcpgate-live-2026-09-27), 5 authorized calls ran and 12 attacks were blocked | Not a learning system. The product code is private; the evidence and checkers are public |
| **ClawX** · [evidence registry](https://clawx.click/evidence/) | Publishes signed evidence bundles with offline checkers | Not an outside auditor. We run it |
| **[CAIN Studio](https://cainstudio.online/)** | The main website, hosted services and evidence index | Not the research archive, which is on GitHub |
| **[Trust fabric](https://github.com/cainstudio/cain-42-pbft-cluster)** | Servers that co-sign records, designed to tolerate one faulty server in four | Agreement does not make a claim true |
| **GitHub and [Hugging Face](https://huggingface.co/vicentenoriega)** | Code, plans, raw data and results | |

```mermaid
flowchart TB
  P[Plan and code published] --> R[Research engines run the study]
  R --> V[Raw results, checks and corrections]
  V --> G[GitHub and Hugging Face]
  V -->|selected bundles, signed| C[ClawX registry]
  M[MCPGate] -.->|some governed experiments| R
```

MERT-3, V12, SEQREC-1 and ONJOB-1 ran as standalone programs, without MCPGate.

## How we work
- **Plan first.** Hypotheses, pass marks and test seeds are published before the final run.
- **Fair rivals.** New methods face frozen earlier versions, and increasingly direct search given the learning compute as well.
- **All of it counts.** Effect sizes, uncertainty, failures and corrections are published. Older studies vary in how well they meet this.
- **Credit where due.** AI agents, mainly Claude, design and run much of this research and write the engines. That is their work, not proof of CAIN-42's ability. We credit CAIN-42 only with what its engines find.

**Tools you can reuse:** [fast synthesis engine](https://github.com/cainstudio/cain42-fast-synthesis-engine) (C and Python) · [exact statistics](https://github.com/cainstudio/cain42-exact-statistics) · [governance attack suite](https://github.com/cainstudio/cain42-governance-attack-suite)

## Milestones
| 2026 | |
|---|---|
| 27 September | [MCPGate live test](https://github.com/cainstudio/cain-42-mcpgate/tree/main/evidence/mcpgate-live-2026-09-27): 5 authorized calls ran, 12 attacks blocked |
| 8 December | Amanda signs an [offline review](https://github.com/cainstudio/cain-42-external-review-ledger/blob/main/ATTESTATION_1AMANDA_2026-12-08.json) covering 100 repositories |
| 11 December | [Census](https://github.com/cainstudio/CAIN-42-Superorganism#rsi-census-and-ksr-81r-re-run-11-december-2026) of our own RSI studies: none counted as verified RSI |
| 15 December | Darla Brown signs a [reproduction](https://zenodo.org/records/25246277) of the frozen KSR-81R engine |
| 16 December | SEQREC-1, V12, MERT-3 and ONJOB-1 published, with their limits |
| In progress | Formal proofs, compiler optimization and scientific discovery |

## Take part
We most want people who will try to prove us wrong.

1. **Rerun a short study.** [Start with LINEAGE-3](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/corrections-2026-12-15/START_HERE.md): about 10 minutes, and it was a null result.
2. **Write your own version,** or use new data. This is the most useful check of all.
3. **Attack a control.** If a comparison looks unfair, tell us.

[Open an issue](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/issues/new) with your commit, machine, output and anything you changed. Please mention any tie to FIRME AI CORPORATION. Failures and mismatches are published the same way as matches. Report security problems privately: see [SECURITY.md](SECURITY.md).

## Find your way
- [Research headquarters](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14): current conclusions and checkers
- [Evidence index](EVIDENCE_INDEX.md): 667 research repositories, grouped
- [Evidence portal](https://cainstudio.github.io/cain-42-agi-rsi-portal/lab/): search the sealed studies
- [Papers and preprints](https://github.com/cainstudio/cain42-rsi-papers)
- [Hugging Face collection](https://huggingface.co/collections/vicentenoriega/cain-42-public-rsi-evidence-firme-ai-corporation-6b19138bffc91c94894c448f)
- [Earlier version of this page](PROFILE_ARCHIVE_2026-12-16.md), kept in full. Some of its older claims have since been corrected
