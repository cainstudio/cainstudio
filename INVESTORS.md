# FIRME AI for investors

**AI systems are beginning to change themselves. We build the controls and the proof: who approved a change, whether it really helped, and what happened.**

[Front page](README.md) · [Science page](SCIENTISTS.md) · [All evidence](https://github.com/cainstudio/cain-42-public-evidence)

## In 30 seconds

| | |
|---|---|
| **Problem** | Teams often cannot tell a real AI improvement from luck or more computing, or prove what an agent was allowed to do |
| **What we build** | Approval, enforcement, checking and records for AI agents, tested first on our own self-improving system |
| **What exists** | A working research engine (private), five open-source tools, and a public evidence repository with check programs |
| **What sets our record apart** | Failures are published with the successes, and outsiders can recalculate the numbers |
| **Stage** | Research and early products |
| **Revenue** | Not disclosed |
| **Customers** | No named customer, contract or partnership is claimed |

## What has been shown, and what has not

| Shown, on our own synthetic tasks | Not shown |
|---|---|
| A complete loop: proposal, approval, test, decision, next generation | Compounding in our main engine: it levels off after the first gain |
| 477 of 3,024 scored generations improved on tasks kept aside | Improvers that keep making better improvers (second-order compounding) |
| A learned search beats the original at equal computing | An advantage over simply doubling the computing: there it does worse |
| Published numbers that anyone can recalculate | Results on an outside benchmark |
| One step of [second-order improvement](README.md#second-order-does-cain-get-better-at-improving) (E172) and six improving generations in a row (E181), both in small worlds we built; five open-source tools | A repeat by an independent team |

**Audit.** **An outside AI auditor ran CAIN-42's public evidence again, and the published numbers hold.** In [Scan 22](https://github.com/cainstudio/cain-42-public-evidence#external-ai-audit-scan-22-30-december-2026) on December 30, 2026, Grokbot, an external AI auditor commissioned by us, gave a PASS to 4 of 7 areas: the open-core tools, the evidence checks with the KSR records and studies, the integrity of the files, and the live pages. Overall verdict: **QUALIFIED**, not a PASS, because some of our pages misquoted the audit before it, some still named an older one, our defect register called this corrected, and we pushed changes while the audit was running. In Scan 17 the auditor's own run with fresh seeds had confirmed the five-generation result: handing on what was learned helps, in one made-up world. Recursive self-improvement is not shown, and the engine, approval gate and firewall are private, so they were not tested. Library security and the overall release are not certified. Earlier certificates apply only to the releases audited at the time. RSI: experimental. AGI: not established. **Signed verifications: 3** (Amanda, paid review; Darla Brown, [signed engine run](https://zenodo.org/records/25246277), run output not public; Grokbot, commissioned AI audit). These checks were paid, commissioned or self-declared as unaffiliated, so none of them counts as an independent scientific replication (Class E): that is open; the auditor counts 0. On record is one external reproduction (Class D): KSR-81R, signed by Darla Brown on December 15, 2026, 14 of 14 primary results, independence self-declared.

## Products

| Project | What it does | Status | Look here |
|---|---|---|---|
| **CAIN-42 RSI-X** | research engine and approval ledger | EXPERIMENTAL, source private | [results](https://github.com/cainstudio/cain-42-public-evidence) |
| **FALSEWORK** | finds tests that always pass and faked checks | IMPLEMENTED, open source | [code](https://github.com/cainstudio/cain42-falsework) |
| **PROOFLOOP** | proves a fix: the test fails before and passes after | IMPLEMENTED, open source | [code](https://github.com/cainstudio/cain42-proofloop) |
| **Governance attack suite** | 37 tests that try to get around a small default-deny runner | IMPLEMENTED, code public; not the production system | [code](https://github.com/cainstudio/cain42-governance-attack-suite) |
| **Flight Recorder** | records and compares agent runs | IMPLEMENTED, open source | [code](https://github.com/cainstudio/cain42-flight-recorder) |
| **Quorum Audit** | rules for approvals by several parties | IMPLEMENTED, open source | [code](https://github.com/cainstudio/cain42-quorum-audit) |
| **Governed Memory** | agent memory with write rules and a log | IMPLEMENTED, open source | [code](https://github.com/cainstudio/cain42-governed-memory) |
| **AETHER-33** | hosted memory service that quarantines injected instructions | EXPERIMENTAL, source private | [15 checks from outside](https://github.com/cainstudio/cain-42-aether33-memory) |
| **MCPGate** | execution control for AI agents | EXPERIMENTAL, source private; not connected to RSI-X | [website](https://mcpgate.online/) |
| **ClawX** | public register of evidence files | EXPERIMENTAL; not connected to RSI-X | [website](https://clawx.click/) |
| **Governance core** | approvals, limits and lineage as a product of its own | IN DEVELOPMENT, unreleased | |
| **F-GRGS** | standard for governed self-improvement, levels C0 to C7 | IN DEVELOPMENT, unreleased | |
| **F-GRGB** | benchmark that others can run | PROPOSED | |
| **Research intelligence** | finds new papers and projects in this field | IN DEVELOPMENT, unreleased | |

## Main risks

- **Science:** self-improvement may stay on its present plateau. The five open-source tools do not depend on it.
- **Security:** known weaknesses are open ([list](SCIENTISTS.md#known-weaknesses)); keys, approver and checker still sit on one machine.
- **Integration:** MCPGate and ClawX are not yet connected to the engine.
- **Market:** demand has not been shown publicly, and larger companies sell agent gateways and monitoring.
- **Competition:** other groups have stronger results in several areas ([comparison](SCIENTISTS.md#related-work)).

## Milestones to judge us by

| Milestone | Status | What has to be shown |
|---|---|---|
| Closed loop with signed approvals | EXPERIMENTAL | done on synthetic tasks, [audited as QUALIFIED](https://github.com/cainstudio/cain-42-public-evidence/tree/main/audit-scan-13) |
| Approval required in the main version | IN DEVELOPMENT | no run starts without it, attacks refused |
| An improver that gets better at improving | IN DEVELOPMENT | better than a fixed improver at equal computing, in a test fixed beforehand |
| F-GRGS standard | IN DEVELOPMENT | reviewed by outsiders |
| F-GRGB benchmark | PROPOSED | others can run it without us |
| First outside system governed | PROPOSED | a working connection |
| First repetition by outsiders | NOT YET, 0 | their own code and tasks |

## Due diligence

1. Run the [one-minute check](README.md#check-it-or-prove-us-wrong).
2. Read the [scoreboard](https://github.com/cainstudio/cain-42-public-evidence/blob/main/SCOREBOARD.md): fifteen measures, each with its main limit.
3. Read the [failures](https://github.com/cainstudio/cain-42-public-evidence/blob/main/REGISTRY.md) and the [audit certificates](https://github.com/cainstudio/cain-42-public-evidence/tree/main/audit-scan-13).
4. Ask for a private technical review through the [website](https://cainstudio.online/). The engine's source code is not public.

*This page is information about research and products. It is not an offer to sell securities and not investment advice.*
