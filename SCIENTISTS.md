# CAIN-42 RSI-X for scientists

**First-order improvement is measurable on our synthetic tasks. In our main engine it levels off after the first gain; in small built worlds up to six generations in a row improved. Second-order improvement is supported for one step in one test (E172) and not established in general.** [The tests, wins and losses](README.md#second-order-does-cain-get-better-at-improving). Data and check programs are public; the engine is not.

[Front page](README.md) · [Investor page](INVESTORS.md) · [All evidence](https://github.com/cainstudio/cain-42-public-evidence) · [Registry of every experiment](https://github.com/cainstudio/cain-42-public-evidence/blob/main/REGISTRY.md)

## 3,584 generations

| | |
|---|---|
| Different generations identified | 3,584; 3,472 linked to their parent by SHA-256 |
| With complete evidence | 1,792 |
| Improved on held-out tasks | 477 of 3,024 scored, control arms included; 114 of 744 in the complete system |
| Improved again after inheriting an improvement | 111; 26 in the complete system |
| Chance of an improvement per generation (Stage 13) | 0.476 [0.416, 0.546] before the first one, 0.054 [0.043, 0.066] after |
| Longest linked lineage | 8 generations |

The rates are exploratory: they were calculated after the runs. [Data, ledgers, method and limits](https://github.com/cainstudio/cain-42-public-evidence/blob/main/generation-history-2026-12-28/README.md)

## One closed loop, step by step

One recorded run, Stage 20.33, five generations on synthetic tasks (1 is the best possible score):

| Generation | Built on | Score | Decision |
|---|---|---|---|
| Start | | 0.692 | |
| 1 | start | 0.871 | adopted |
| 2 | generation 1 | 0.890 | adopted |
| 3 | generation 2 | 0.915 | adopted |
| 4 | generation 3 | 0.915 (unchanged) | candidate not adopted |
| 5 | generation 3 | 0.915 (unchanged) | candidate not adopted |

**The auditor repeated it 40 times with new random numbers:** all 40 runs improved, by 0.256 on average. Most of that came in generation 1. In 3 of 121 adoptions the score fell slightly. Verdict: **QUALIFIED**, because approver and witness ran on the same machine as the engine. [Signed certificate](https://github.com/cainstudio/cain-42-public-evidence/blob/main/audit-scan-13/ATTESTATION_R1_GOVERNED_LOOP_PR11.txt)

**Four different claims, not to be mixed:**

| Claim | Status |
|---|---|
| A. The system can run a complete governed cycle | shown on synthetic tasks; approver not independent |
| B. A candidate improves a measure fixed beforehand | shown on synthetic tasks |
| C. The system improves its own way of improving | one step supported in a separate small test (E172); **not shown in this engine** |
| D. Improvement goes on over generations and others can repeat it | **not established** |

## Does the improver get better at improving?

**One step in one test (E172); not established in general.** Tests of the main engine and the open program are below; [more tests are on the front page](README.md#second-order-does-cain-get-better-at-improving).

| Comparison | Difference | Reading |
|---|---|---|
| Learned search against the original, equal computing, new kinds of tasks | +0.0146 [+0.0104, +0.0187] | better |
| Same, against twice the computing | -0.0051 [-0.0092, -0.0009] | **worse** |
| Improver that improves itself against a fixed one, 16 runs | +0.0018 [-0.0008, +0.0044] | **not shown** |
| Separate open program: improved improver against the first one, twelve lines, plan fixed first | +0.147 points [+0.015, +0.280], p = 0.127 after correction | [**not shown**](https://github.com/cainstudio/cain-42-public-evidence/blob/main/improver-lines-2026-12-28/README.md) |
| Same program: twice the computing against the first improver | +0.657 points [+0.583, +0.730] | much better than the improved improver |
| First engine on a kind of task it had never seen | -0.0141 [-0.0257, -0.0025] | **worse** |

[Tables and calculation](https://github.com/cainstudio/cain-42-public-evidence#results). All tasks were made by us; there is no result on an outside benchmark. The run ledger itself is not public yet.

## How strong is the evidence?

These are different levels, and one does not imply the next.

| Result | Implemented | Tested | Numbers rechecked | Attacked | Repeated by outsiders | Proven over time |
|---|---|---|---|---|---|---|
| Closed loop, five generations | yes | yes | yes, by the auditor | yes, by us and the auditor | **no** | **no** |
| Learned search beats the original at equal computing | yes | yes | yes, by the auditor and by `check.py` | no | **no** | **no** |
| Improver gets better at improving | yes | yes, **not shown** | yes | no | **no** | **no** |

## How the system works

**The design:** agent proposes → CAIN decides → MCPGate enforces → worker executes → independent verifier evaluates → ClawX preserves the evidence.

```mermaid
flowchart LR
  A[Agent proposes<br/>EXPERIMENTAL] --> B[CAIN decides<br/>EXPERIMENTAL]
  B --> C[MCPGate enforces<br/>NOT CONNECTED YET]
  C --> D[Worker executes<br/>EXPERIMENTAL]
  D --> E[Independent verifier<br/>NOT YET INDEPENDENT]
  E --> F[ClawX keeps evidence<br/>NOT CONNECTED YET]
  F -.->|next generation, only after approval| A
```

**What runs today** is smaller: engine, approval ledger, limited worker, checker and chained record are all inside RSI-X, by one project and on one machine. MCPGate and ClawX are separate projects.

| Step | Today |
|---|---|
| Discover a weakness, state a hypothesis | people and AI assistants |
| Authorize | signed approval for exactly one change, on development branches |
| Implement | the engine writes the program; it runs within a fixed budget |
| Evaluate | exam on new tasks against the program before it; stored search memories had no exam |
| Verify | separate checker by the same project; an AI auditor commissioned by us |
| Preserve | every step in a chained record; changed copies are noticed |
| Advance or reject | only a clear gain replaces the old program |

The engine writes new search programs. The ledger demands a signed approval for each one. **In the recorded runs a program signed every approval automatically; no person decided.** An exam on new tasks decides whether it replaces the old program. The engine's source code is private; its results are [public](https://github.com/cainstudio/cain-42-public-evidence).

## Governance

| Self-improvement | Governed self-improvement |
|---|---|
| makes changes | makes only approved changes |
| judges itself | is judged by a separate check |
| reports success | keeps failures too |
| may change its own rules | cannot change the rules that judge it |

**How far we are:**
- **Approval:** checked by code on development branches. **The main version can still start a run without it.**
- **Separate check:** exists, written by the same project.
- **Independent approver:** missing. One owner and one machine have held all roles.
- **Governance that improves itself:** not shown. People and AI assistants made every repair.

## Known weaknesses

- The auditor found four ways around the approval check. All of them need control of the machine or an old or changed copy.
- In a run without a second checker, invented scores can still be adopted. This is known and not repaired.
- An owner's stolen key would look genuine.
- Findings from older audits, each with its state: [status](https://github.com/cainstudio/cain-42-public-evidence/blob/main/SUPERORGANISM_STATUS.md#known-audit-findings).
- Nobody outside the project has repeated an experiment with their own code and tasks.

## Repeat it, or prove us wrong

The commands are in the [one-minute check](README.md#check-it-or-prove-us-wrong). The [open archive study](https://github.com/cainstudio/cain-42-public-evidence/tree/main/archive-study-2026-12-28) contains its complete code and can be run again without us. **An independent repeat with your own code and tasks would be the most valuable result for us, whatever it shows.**

**Prove us wrong.** [Open an issue](https://github.com/cainstudio/cain-42-public-evidence/issues) if a number does not follow from its table, if our wording says more than the data, or if we missed earlier work. Tell us there too if you want to repeat an experiment or connect your own system. Please do not put details of a security hole into a public issue; ask there for a private contact.

## Related work

We are not the first to work on governed self-improvement, and others report results that we do not have.

| Work | Since | What it reports |
|---|---|---|
| [ASG-SI](https://arxiv.org/abs/2512.23760) | December 2025 | new skills are accepted only after a verifier's check |
| [OASG](https://github.com/kadubon/oasg) | May 2026 | ledgers, trials and rollback receipts for agent workflows |
| [Antahkarana](https://arxiv.org/abs/2607.13070) | July 2026 | a single-use signed permission for every action; only a person may loosen rules |
| [rsi-agent-lab](https://github.com/kenhuangus/rsi-agent-lab) | October 2026 | teaching code for governed self-improvement, with signed promotion |
| **[ClinEvolve](https://arxiv.org/abs/2612.41292)** | December 2026 | **a repair program that improved itself and then worked better in a fresh agent, 10.5 against 7.3 points. We have not shown such an effect** |

Read on 27 December 2026 from papers and project pages. We ran none of them.

Others published self-improvement loops from 2023 on: [dates and sources](https://github.com/cainstudio/cain-42-public-evidence/blob/main/PRIOR_WORK.md).
