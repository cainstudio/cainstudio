# Take part in CAIN-42

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

You need no account, permission or AI model to check our work. We publish failed checks the same way as successful ones.

## In 60 seconds
Recompute one study's verdicts from its raw scores:
```bash
git clone https://github.com/cainstudio/cain42-mert-3-feedback-study && cd cain42-mert-3-feedback-study
sha256sum -c SHA256SUMS RAW.sha256
python3 analyze.py raw.tsv | diff - RESULTS.txt && echo "same results"
```
**You need:** git, Python 3 and `sha256sum` (on a Mac, use `shasum -a 256`).

This shows that our files are intact and our arithmetic is right. It does not show that the experiment was fair.

## New to this?
- **Program search:** the engine is shown examples, such as `[3,1,2] → [1,2,3]`, and looks for a program that fits them.
- **Self-improvement:** the engine uses what it found earlier to search better later.
- **Equal compute:** a fair rival gets the same amount of work. Without this, "improvement" may only mean more work.
- **Baseline:** the rival a new method has to beat.

## Pick a level

| Level | What you do | What it shows | Time |
|---|---|---|---|
| 1. Check | Run a study's own checker | Files and arithmetic are right | Seconds to minutes |
| 2. Rerun | Run our code again | The result repeats | 10 minutes or more |
| 3. Replicate | Write your own code, or use new data | The result does not depend on us | Days |
| 4. Attack | Find an unfair comparison | The claim is weaker than we said | Any |

**For level 2, start with a null result:** [LINEAGE-3](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/corrections-2026-12-15/START_HERE.md) takes about 10 minutes. It needs Python 3.12 and no packages.

**Level 3 is the most useful.** No study has been replicated with independently written code yet.

## Replication challenge
Try to overturn one of these. Each links to what would prove it wrong.

1. [SEQREC-1](CLAIMS.md#seqrec1-h1): find a single, better-timed update that does as well as seven.
2. [V12](CLAIMS.md#v12-p1): show that improving once does as well on new lineages.
3. [ONJOB-1](CLAIMS.md#onjob1-h): find shared-structure tasks on which learning does not help.
4. [Shared memory](CLAIMS.md#col-2): build a team that beats one agent with the same experience and content. That would overturn our own negative finding.

## Open experiments

| Question | Why it matters | Status |
|---|---|---|
| Does a collective win on tasks we did not build? | [Condition 8](CLAIMS.md#col-8) of the superorganism claim | Not tried by us yet |
| Can a different kind of worker take over from the shared memory? | [Condition 3](CLAIMS.md#col-3) was tested only with the same program | Not tried by us yet |
| Can an engine pick the right answer among many that fit? | The [main block](CLAIMS.md#rse2-fu1) in logic puzzles | Two attempts failed |

## Report what you found
[Open an issue](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/issues/new), whether it matched or not, with:

- the repository and commit;
- your machine, system and Python version;
- the commands and their full output;
- anything you changed;
- any payment, job, family or other tie to FIRME AI CORPORATION.

We will not call a result independent if there is a tie. Please leave out passwords and private data. Report security problems privately: see [SECURITY.md](SECURITY.md).

Questions are welcome in the [discussions](https://github.com/cainstudio/CAIN-42-Superorganism/discussions).
