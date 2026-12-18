# External-target evaluation protocol (draft for the next milestone)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Status: **draft, 18 December 2026. No study has run under this protocol yet.** Written by the CAIN-42 team; we invite outside researchers to criticise it before anything is frozen.

## Why

So far, CAIN-42's team has chosen nearly every task, written nearly every grader and judged its own results. A reproduction of our code (such as the [KSR-81R rerun](https://github.com/cainstudio/cain-43-independent-reproduction)) shows that the code repeats its own numbers. It does not show that the tasks were fair or that the result holds anywhere else. The next milestone has to be tested on problems we did not write, scored by rules we cannot change after seeing results.

## Roles

| Role | Who | What they control |
|---|---|---|
| Target owner | An outside person or group, not paid by and not part of FIRME AI CORPORATION | Chooses the problems, writes or picks the grader, holds the sealed held-out set |
| Runner | CAIN-42 team, or the target owner | Runs every arm with the frozen code |
| Analyst | Preferably the target owner or a third party | Runs the frozen analysis script on the raw outputs |

The target owner may pick an existing public benchmark, write new problems, or both. CAIN-42 developers must not see the held-out problems before every arm's code and configuration is frozen and its hash published.

## Order of events

1. **Target owner publishes** the task specification, the grader and a SHA-256 commitment to the sealed held-out set. The development tasks may be public; the held-out tasks may not.
2. **CAIN-42 freezes** for every arm: the engine commit, configuration, seeds, compute budget in counted operations (not CPU time), and the analysis script. The freeze is published (git commit plus hash) before the held-out set is opened.
3. **Target owner releases** the held-out set; the runner runs all arms once, with the frozen seeds.
4. **All raw outputs are published,** including failures, crashes and timeouts.
5. **The analysis runs unchanged.** Any deviation is reported as a deviation, beside the frozen result, never instead of it.
6. **The result is published either way,** in the claim registry, with the target owner's statement of agreement or disagreement.

## Arms (all at equal counted compute unless stated)

| Arm | Purpose |
|---|---|
| Frozen baseline | The same engine with learning and self-modification turned off |
| Recursive arm | The engine under test, improving itself between rounds |
| Random-edit control | The same number of self-modifications, chosen at random; separates "changes happened" from "useful changes" |
| Extra-search control | The frozen baseline given the recursive arm's total compute, including everything spent on learning and self-modification |
| Swap test (for improver claims) | The original improver and the self-modified improver each start from the same frozen state with the same budget and the same edits available |
| Human-designed comparison, where one exists | A published, hand-written solver or library for the same tasks |

## What is measured: nine separate questions, never one score

Each is reported on its own, with its own pass mark fixed in advance. A pass on one says nothing about the others.

| Measure | Question | Evidence that it happened | Main trap |
|---|---|---|---|
| Primitive reuse | Does the engine reuse parts it was given? | Counts of given parts in held-out solutions | Mistaking reuse for invention |
| Structural abstraction | Does it build new parts out of given ones that solve more held-out tasks? | New parts appear in held-out solutions and removing them lowers the score | Parts that only fit development tasks |
| New executable mechanisms | Does it create an operation that the starting grammar could not express in the same number of steps? | A proof or a search showing the starting grammar's shortest form is longer | Renaming an existing composition |
| Grammar modification | Does it change its own search space (not only the ordering within it)? | Diff of the grammar before and after; held-out effect of the change alone | Reordering a fixed space |
| Capability expansion | Does it solve held-out task kinds that the frozen baseline cannot solve at any tested budget? | Tasks solved only by the recursive arm, checked against the extra-search control | More compute in disguise |
| Cross-domain transfer | Does the gain hold in task families never used in development? | Held-out families chosen by the target owner, checked by function, not only task ID | Different IDs, same underlying functions |
| Improver improvement | Is the modified improver better at improving solvers than the original? | Swap test at equal budget | A better solver mistaken for a better improver |
| Second-order improvement | Does the better improver produce a better successor improver? | Swap test repeated on the successor, at equal budget | One lucky round |
| Multi-generational compounding | Does the rate of improvement itself rise across at least three generations? | Per-generation gains with intervals, against the extra-search control | Gains that level off after round 2 |

## Statistics

- Unit of analysis: the independent task family or seed, as fixed in the plan; intervals and corrections fixed in advance.
- Every planned test is reported, passed or not. Holm correction across the planned tests.
- A result below its pass mark is reported as **not supported**, even if it points the right way.

## What a pass would and would not mean

A pass on the swap test under this protocol would be the first externally targeted evidence for improver improvement in CAIN-42. It would not establish AGI, Level E, or open-ended recursive self-improvement, and it would still need a second, independent replication.

## Take part

Want to be a target owner? Open an issue on [cain-43-independent-reproduction](https://github.com/cainstudio/cain-43-independent-reproduction/issues) with the subject "External target", or write to security@cainstudio.online for anything that must stay private before release. We will not publish your name without your permission.
