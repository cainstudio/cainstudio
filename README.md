# CAIN STUDIO

Building practical security and governance infrastructure for AI agents.

## START HERE: MCPGATE CORE

[MCPGate](https://github.com/cainstudio/cain42-mcpgate-core) is a deny-by-default policy gate for AI agent tool calls.

**AGENT PROPOSES → MCPGATE EVALUATES → POLICY DECIDES → SYSTEM EXECUTES → RECEIPT RECORDS**

Install it, run the deterministic demo, inspect the `ALLOW` or `DENY` decision, and verify the JSONL receipt:

```bash
# After the first approved package release:
python3 -m pip install cain42-mcpgate-core
mcpgate demo
```

The package is currently a release candidate and has **not** been published to PyPI. Use the [local wheel installation instructions](https://github.com/cainstudio/cain42-mcpgate-core/blob/main/MCPGATE_INSTALLATION.md) until publication is approved.

| Start | Resource |
|---|---|
| Source code | [MCPGate Core](https://github.com/cainstudio/cain42-mcpgate-core) |
| Quickstart | [Installation and demo](https://github.com/cainstudio/cain42-mcpgate-core/blob/main/MCPGATE_INSTALLATION.md) |
| Security model | [Threat model](https://github.com/cainstudio/cain42-mcpgate-core/blob/main/MCPGATE_THREAT_MODEL.md) |
| Live product site | [mcpgate.online](https://mcpgate.online) |

MCPGate is a local policy engine and MCP-style stdio filter, not a complete MCP transport implementation or universal security boundary. Only requests routed through its proxy are evaluated. **NO AUTHORIZATION → NO EXECUTION.**

### Supporting ecosystem

- [Action Receipts](https://github.com/cainstudio/cain42-action-receipts) — verifiable execution evidence.
- [FALSEWORK](./developer-proof-loop/) — deterministic engineering checks.
- [Keystone](./developer-proof-loop/KEYSTONE_GUIDE.md) — approval-gated remediation workflow.
- [Proofloop](./developer-proof-loop/) — baseline, repair, and independent verification.
- [Policy and verification tools](#the-18-products) — additional CAIN-42 developer infrastructure.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**

## CAIN-42 RSI RESEARCH: EVIDENCE FRONT DOOR

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · BOUNDED RSI: NOT ESTABLISHED**

CAIN-42 studies whether a system can improve the mechanisms that produce its own improvements. Every experiment below was preregistered before it ran, and **failures are published alongside successes**.

```
LSD ENGINE ──► HEARTFORGE ──► CRYPTON ──► RSI-X          (conceptual flow — no tested
 discovery      improver of    evidence    coordination    integration between the
 & invention    improvers      integrity                   four exists yet)
```

| Component | What exists in public code today | Latest evidence | Status |
|---|---|---|---|
| **LSD ENGINE**: discovery and invention | [cain42-lsd-large-scale-discovery](https://github.com/cainstudio/cain42-lsd-large-scale-discovery) ([final report](https://github.com/cainstudio/cain42-lsd-large-scale-discovery/blob/main/FINAL_REPORT.md)) | On a new 60-task bank its hand-written candidate generator solves 3/60 where plain brute force solves 27/60. A replacement search (G1) beats frozen LSD by +0.40 but **loses to brute force at equal compute** (−0.04). Inherited library hurts unseen families (−0.43). [EVB-1](https://github.com/cainstudio/cain43-rsi-improver-001/blob/la-evb1-580070/RESULTS.md) · [EXP-1](https://github.com/cainstudio/cain43-rsi-improver-001/blob/la-evb1-580070/RESULTS_EXP1.md) | L1 solid. L4–L6 not established. Repository has no LICENSE; reuse rights are not granted |
| **HEARTFORGE**: improving the improver | Gate improvers v1 and v2 (FailureMemory, transfer-first, uncertainty deferral), frozen copies in [IMPROVER-CMP-1](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-cmp1-580070/frozen) | **IMPROVER-CMP-1 (confirmatory, preregistered, 200 campaigns, held-out classes): v2 is worse than v1**: −0.325 valid accepted improvements per campaign [−0.41, −0.24]. FailureMemory and deferral are harmful; transfer-first +0.025. [Report](https://github.com/cainstudio/cain43-rsi-improver-001/blob/la-cmp1-580070/IMPROVER_CMP_1_REPORT.md). **Next, in progress: [HF-1](https://github.com/cainstudio/cain43-rsi-improver-001/blob/la-hf1-580070/hf1/STATUS.md)**, the same improvers, plus a CMP-2 and a diagnosis arm, choosing G1 search policies on *real* EVB-1 tasks. Design published before any result; held-out pool generated only after the preregistration freeze | Improver improvement **not established** |
| **CRYPTON**: evidence integrity | [c42ev](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-c42ev-580070): one stdlib file, hash-chained generation ledger, 10/10 + 3 tamper tests | [Verifier audit](https://github.com/cainstudio/cain43-rsi-improver-001/blob/la-c42ev-580070/VERIFIER_AUDIT_2026-12-20.md): an earlier manifest verifier accepted 10/10 forged packages. Fixed by anchoring heads in public commits | Integrity only, which **is not scientific validity** |
| **RSI-X**: coordination and experiments | [cain-42-rsi-x](https://github.com/cainstudio/cain-42-rsi-x) (G0–G10 harness) | [LIB-1](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-lib1-90ab58): inheritance effect explained by compute. [PGATE-1](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-pgate1-90ab58): the cost-aware gate removes harm, but its effect is explained by compute | Recursive improvement **not established** |

**Verify it yourself** (Python 3, stdlib only, offline after clone):

```bash
git clone -b la-cmp1-580070 https://github.com/cainstudio/cain43-rsi-improver-001 cmp1 && cd cmp1
python3 evidence/c42ev.py verify evidence/ledger.jsonl .   # integrity of results (seconds)
python3 tests/test_cmp1.py                                 # harness + frozen-input tests
python3 code/run_confirm.py                                # full re-run of the experiment (~2 min)
```

Independent external replication: **none yet.** Every result above was run internally.

<details><summary><b>All published RSI evidence branches</b> (repository <a href="https://github.com/cainstudio/cain43-rsi-improver-001">cain43-rsi-improver-001</a>)</summary>

| Branch | Contents | Status |
|---|---|---|
| [`la-evb1-580070`](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-evb1-580070) | EVB-1 60-task bank, calibration (rejected), EXP-1 (G1 vs LSD vs brute force) | Confirmatory, complete |
| [`la-cmp1-580070`](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-cmp1-580070) | IMPROVER-CMP-1: v1 vs v2 + ablations (simulated environment) | Confirmatory, complete. v2 worse |
| [`la-hf1-580070`](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-hf1-580070) | HF-1: real-task improver comparison | **In progress**, no results yet |
| [`la-c42ev-580070`](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-c42ev-580070) | Hash-chained evidence ledger, tamper tests, verifier audit | Tool + audit |
| [`la-lib1-90ab58`](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-lib1-90ab58) · [`la-pgate1-90ab58`](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-pgate1-90ab58) | LIB-1 inheritance, PGATE-1 cost-aware gate | Confirmatory, complete. Effects explained by compute |
| [`la-rsix-evolution-phase1-4`](https://github.com/cainstudio/cain43-rsi-improver-001/tree/la-rsix-evolution-phase1-4) | Promotion gate v2, gate improvers v1/v2 and tests, PGATE-1 failure analysis, CMP-1 draft | Development only |

</details>

## CAIN-42 Open-Core Product Portfolio

**Ten independent open-core agent-safety products. One shared mission: make AI agent actions governed, observable, constrained, and verifiable.**

**Operating principle:** `NO AUTHORIZATION → NO EXECUTION`

The open-core editions are publicly available through GitHub (source code + install instructions in each repository). Pro/Team and Enterprise offerings below are **proposed** (not active subscriptions/billing unless explicitly stated in a product repository).

| Product | Open Core | Pro / Team (Proposed) | Enterprise (Proposed) | Repository |
|---|---:|---:|---:|---|
| Action Gate Core (A75-024) | Free | $49/mo | $499/mo + SSO/audit exports | [cain42-action-gate-core](https://github.com/cainstudio/cain42-action-gate-core) |
| Containment Core (A75-019/020/062) | Free | $49/mo | $499/mo | [cain42-containment-core](https://github.com/cainstudio/cain42-containment-core) |
| CredScope Core (A75-021) | Free | $39/mo | $399/mo | [cain42-credscope-core](https://github.com/cainstudio/cain42-credscope-core) |
| Context Guard Core (A75-014/015/016) | Free | $49/mo | $499/mo | [cain42-context-guard-core](https://github.com/cainstudio/cain42-context-guard-core) |
| ToolDef Review Core (A75-049) | Free | $39/mo | $399/mo | [cain42-tooldef-review-core](https://github.com/cainstudio/cain42-tooldef-review-core) |
| Agent Lease Core (A75-027/071) | Free | $39/mo | $399/mo | Repository publication pending |
| Chat Approval Core (A75-063) | Free | $49/mo | $499/mo | Repository publication pending |
| Agent Inventory Core (A75-064) | Free | $29/mo | $299/mo | Repository publication pending |
| Wallet/Mandate Core (A75-022/048) | Free | $79/mo | $799/mo | Repository publication pending |
| Vuln-to-Patch Proof Core (A75-023) | Free | $59/mo | $599/mo | Repository publication pending |

*Pricing is proposed, not a validated rate and not an active commercial offer. Enterprise features (SSO/audit exports/managed hosting) are proposed unless verified in a product repository.*

### CAIN Agent Safety Core Pack (Proposed Bundle)

| Offering | Proposed Price |
|---|---:|
| Team Bundle — all 10 products | $199/month |
| Enterprise Bundle — all 10 products | $1,990/month |

*Proposed bundle only; not an active subscription product.*

### Integration and Assessment Services (Proposed)

Proposed engagement range: **$2,500–$7,500 per engagement** (scope, deliverables, availability, and pricing require an agreed engagement).

### What “Open Core” means

- Public source code is available under each repository’s stated license (Apache-2.0 where noted).
- Users can inspect, install, and evaluate the published software.
- Each published product includes installation instructions and stated limitations.
- Proposed commercial tiers do **not** imply paid features already exist.
- Enterprise features must be treated as **proposed/planned** unless verified as implemented in the repository.

**Status note:** Repositories marked “Repository publication pending” are planned/open-core candidates, not released software. No unverified security certification, customer deployment, or production SLA is claimed.


---

# CAIN-42

## GOVERNED AI INFRASTRUCTURE

### 18 OPEN-CORE PRODUCTS

CAIN-42 builds governed infrastructure for AI agents, multi-agent systems, enterprise memory, authorization, execution evidence, and operational trust.

> **AGENT PROPOSES**
> → **CAIN DECIDES**
> → **MCPGATE ENFORCES**
> → **SYSTEM EXECUTES**
> → **EVIDENCE REMEMBERS**

## NO AUTHORIZATION → NO EXECUTION

The catalog below is the single authoritative directory of CAIN-42's open-core MVP products. Repository mappings were verified against the `cainstudio` organization on 19 December 2026.

## The 18 Products

### A. Governed Memory

| # | Product | What it does | Implementation |
|---:|---|---|---|
| **01** | **Memory Mesh** | Provenance-aware agent memory with write policies, version chains, conflict detection, and an audit log. | [cain42-governed-memory](https://github.com/cainstudio/cain42-governed-memory) |
| **02** | **MCC** | Shared governed-memory and conformance rules for consistent memory-control behavior; it has no standalone repository. | **SHARED IMPLEMENTATION** — [governed-memory](https://github.com/cainstudio/cain42-governed-memory) |
| **03** | **State Reconciliation** | Reconciliation capability represented by the 2027 product demo; it has no standalone repository. | **DEMO REPRESENTATION** — no separate repository verified |

### B. Memory Security and Efficiency

| # | Product | What it does | Implementation |
|---:|---|---|---|
| **04** | **Memory Poison IR** | Deterministically evaluates chain integrity, unsigned writes, authority grants, replays, overwrites, tenant leaks, containment, and timeline ordering. | [cain42-memory-poison-ir](https://github.com/cainstudio/cain42-memory-poison-ir) |
| **05** | **Superorganism Efficiency** | Compares collective, isolated, fixed, and single-generalist baselines with efficiency and poison-governance checks. | [cain42-superorganism-efficiency](https://github.com/cainstudio/cain42-superorganism-efficiency) |
| **06** | **Quorum Law Audit** | Evaluates whether agent actions are allowed, denied, or require approvals from specified roles. | [cain42-quorum-audit](https://github.com/cainstudio/cain42-quorum-audit) |

### C. Agent Execution and Trust

| # | Product | What it does | Implementation |
|---:|---|---|---|
| **07** | **Action Receipts API** | Creates hash-chained, verifiable receipts for agent actions with an offline verifier and manifest checks. | [cain42-action-receipts](https://github.com/cainstudio/cain42-action-receipts) |
| **08** | **Swarm Circuit Breaker** | Detects repeat loops, cost and depth ceiling trips, and missing halt or evidence conditions. | [cain42-swarm-circuit-breaker](https://github.com/cainstudio/cain42-swarm-circuit-breaker) |
| **09** | **Multi-Agent Regression Lab** | Runs deterministic baseline-versus-candidate evaluation on aligned scenario outcomes with an exact McNemar-style test. | [cain42-multi-agent-regression-lab](https://github.com/cainstudio/cain42-multi-agent-regression-lab) |

### D. Testing and Enterprise Assurance

| # | Product | What it does | Implementation |
|---:|---|---|---|
| **10** | **Vendor Due Diligence** | Scores vendor evidence across authority, evidence, containment, memory, and exit domains. | [cain42-vendor-due-diligence](https://github.com/cainstudio/cain42-vendor-due-diligence) |
| **11** | **EU AI Act Evidence** | Produces technical evidence-readiness and evidence-gap signals mapped to selected EU AI Act articles; it is not legal compliance. | [cain42-eu-ai-act-evidence](https://github.com/cainstudio/cain42-eu-ai-act-evidence) |
| **12** | **Underwriting API** | Produces a technical agent-risk score and tier from supplied metrics; it is not a binder, quote, or coverage decision. | [cain42-underwriting-api](https://github.com/cainstudio/cain42-underwriting-api) |

### E. Governance and Financial Systems

| # | Product | What it does | Implementation |
|---:|---|---|---|
| **13** | **Sovereign Trust Fabric** | Evaluates air-gap, BYOK, quorum, residency, offline verification, SBOM, update ceremony, latency, and cloud-dependency readiness. | [cain42-sovereign-trust-fabric](https://github.com/cainstudio/cain42-sovereign-trust-fabric) |
| **14** | **Board Governance Pack** | Provides a deterministic evaluator for board-level agent governance controls. | [cain42-board-governance-pack](https://github.com/cainstudio/cain42-board-governance-pack) |
| **15** | **Proof-Working AI Employee** | Provides a deterministic evaluator for proof-working AI employee workflows. | [cain42-proof-working-ai-employee](https://github.com/cainstudio/cain42-proof-working-ai-employee) |

### F. Provenance and Agent Applications

| # | Product | What it does | Implementation |
|---:|---|---|---|
| **16** | **Creator Provenance Studio** | Provides an evaluator for creator and content provenance workflows; it is not legal copyright advice. | [cain42-creator-provenance-studio](https://github.com/cainstudio/cain42-creator-provenance-studio) |
| **17** | **OneMemory Vault** | Provides a privacy evaluator for the vault product concept. | [cain42-onememory-vault](https://github.com/cainstudio/cain42-onememory-vault) |
| **18** | **AgentScam Shield** | Produces risk signals for agent-scam scenarios; it is not fraud adjudication or a guarantee. | [cain42-agentscam-shield](https://github.com/cainstudio/cain42-agentscam-shield) |

## How Open Core Works

- Selected CAIN-42 components are available for public inspection, testing, and development.
- Each standalone repository governs its own license and contribution terms. Read the repository's current `LICENSE` before reuse; no blanket license is applied to this catalog.
- Hosted or managed services may provide capabilities beyond the public repositories.
- Proprietary research engines, private infrastructure, and unreleased research implementations remain outside the public product catalog unless explicitly authorized.
- Public scientific evidence and verification packages do not automatically disclose proprietary implementation details.

## CAIN-42 Ecosystem

- [CAIN Studio](https://cainstudio.online) — CAIN-42's platform and product home.
- [MCPGate](https://mcpgate.online) — policy enforcement and governed tool execution.
- [ClawX](https://clawx.click) — agent interface, approvals, and evidence-oriented workflows.
- [CAIN-42 on Hugging Face](https://huggingface.co/spaces/vicentenoriega/CAIN-42) — the public CAIN-42 Space.

## Architecture and Governance

CAIN-42 separates proposal, decision, enforcement, execution, and evidence. Agents may propose work, but policy gates determine whether actions are authorized. Governed memory records provenance and state transitions; execution controls constrain tools and workflows; action receipts and audit trails preserve what happened; multi-agent governance provides quorum, regression, and circuit-breaker checks.

The retained research architecture below documents the five-layer model, the research loop, trust boundaries, and the distinction between engineering capability and scientific evidence.

## 1. Identity and mission
CAIN-42 builds systems that search for programs, learn from what they find and pass it on. It then tests whether that really helped, against fair rivals, and publishes the answer either way.

The public identity is **CAIN-42: Governed AI Research and Experimental Recursive
Self-Improvement System** — "governed" because changes run through an approval gate,
"experimental" because RSI is the hypothesis under test, not a demonstrated ability.
Open-source and proprietary are separated: research evidence, benchmarks and verifiers
are public; product code for MCPGate and the trust fabric is private, with its evidence
and checkers public.

"AGI–RSI Super Organism" is the name of the goal, not a measured ability. [Our own audit of the name](https://github.com/cainstudio/cain-42-agi-rsi-claim-audit) found that the evidence does not support it as a claim. [More on the identity](docs/IDENTITY.md).

## 2. Where the science stands

| Question | Answer today |
|---|---|
| Is it general intelligence? | Not established. Its best engine solved 10 of 400 and 0 of 120 public reasoning puzzles ([ledger](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/evolution/capabilities/README.md#outside-tests-run-with-no-language-model), [audit](CLAIMS.md#name-agi)) |
| Is it recursive self-improvement? | Experimental. None of our 452 study entries counted as verified RSI, and 4 as partly verified ([census](CLAIMS.md#rsi-census)) |
| Do its gains keep compounding? | Not shown. They level off after a few rounds ([V12](CLAIMS.md#v12-p2)) |
| Is the superorganism real? | Not established. Parts of it work in small puzzles we built ([section 11](#11-collective-intelligence-and-shared-memory)) |
| Has anyone outside checked? | In part. [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of one engine, KSR-81R (14 of 14 main checks; run output not public yet). [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of published files in 100 repositories |

All other results here are internal studies.

## 3. The superorganism vision
The goal is a group of engines in which each discovery is checked, recorded and reused by the others, so that the group learns faster than any member. It should survive losing members, reject false contributions and improve its own way of doing research.

Agents sharing a memory would not be enough to show that. We set [eight testable conditions](#11-collective-intelligence-and-shared-memory), and each one can fail.

## 4. Five layers
```mermaid
flowchart TB
  A["A. Research: asks questions, plans tests"] --> B["B. Discovery engine: searches, learns, invents parts"]
  B --> C["C. Collective: engines share checked finds"]
  C --> E["E. Scientific memory: plans, data, failures, corrections"]
  E -->|next question| A
  D["D. Trust and execution: permits, signs, blocks"] -.-> B
  D -.-> C
  D -.-> E
```

| Layer | What exists today | What is missing |
|---|---|---|
| **A. Research** | People and AI agents, mainly Claude, choose the questions and write the plans | An engine that does this itself |
| **B. Discovery engine** | Program-search engines that learn and find reusable parts | Gains that keep compounding or carry over widely |
| **C. Collective** | Small studies of shared memory and exchange | Tests outside puzzles we built |
| **D. Trust and execution** | [MCPGate](https://github.com/cainstudio/cain-42-mcpgate) and [a design for servers that co-sign records](https://github.com/cainstudio/cain-42-pbft-cluster) | An outside security review |
| **E. Scientific memory** | Public plans, raw data, failures and corrections | Outside checks of most studies |

Not every study uses every layer. MERT-3, V12, SEQREC-1 and ONJOB-1 ran as standalone programs, without MCPGate. [More diagrams](docs/IDENTITY.md#diagrams).

## 5. How the research loop works
```mermaid
flowchart LR
  P[Problem] --> H[Plan and pass mark] --> S[Engine searches] --> F[Finds]
  F --> T[Fair test at equal compute] --> V[Recheck] --> R[Publish, pass or fail]
  F -.->|learned parts| S
  R -.->|next question| P
```

- **Plan first.** For our main recent studies, the plan was public before the final run. Where it was not, the [claim record](CLAIMS.md) says so.
- **Fair rivals.** New methods face frozen earlier versions, and increasingly a rival given the same compute to search directly.
- **Credit where due.** AI agents, mainly Claude, design and run much of this research and write the engines. That is their work, not proof of CAIN-42's ability. We credit CAIN-42 only with what its engines find.

**Core operating model**

```text
AGENT PROPOSES
  → CAIN DECIDES
    → MCPGATE ENFORCES
      → SYSTEM EXECUTES
        → EVIDENCE REMEMBERS
```

**Principle:** `NO AUTHORIZATION → NO EXECUTION`

## The 18 Open-Core Product Portfolio

CAIN-42's 2027 portfolio is presented as 18 product entries. **16 have verified standalone public repositories** in this organization. **2 are shared-implementation/demo entries** (no standalone repo). Each product is an MVP/demo-rule evaluator or open-core component — **not claimed as production-certified**. See each repository's README/tests for verified scope.

### A. Governed Memory

| # | Product | Purpose (verified scope) | Repository / Status |
|---:|---|---|---|
| 01 | **Memory Mesh** | Deterministic evaluator for governed shared-memory checks (shared store, signed/hash-chained writes, isolation, poison refusal, revocation, visibility). | [cain42-governed-memory](https://github.com/cainstudio/cain42-governed-memory) · `MVP` |
| 02 | **MCC** (Memory Conformance Certificate) | Conformance/certification concept represented by governed-memory + conformance rules. | **SHARED IMPLEMENTATION / DEMO** (no standalone repo) |
| 03 | **State Reconciliation** | Merge/conflict-reconciliation concept represented by the 2027 product demo. | **SHARED IMPLEMENTATION / DEMO** (no standalone repo) |

### B. Memory Security & Efficiency

| # | Product | Purpose (verified scope) | Repository / Status |
|---:|---|---|---|
| 04 | **Memory Poison IR** | Deterministic incident evaluator for memory-poison signals (unsigned writes, authority grants, replays, overwrites, tenant leaks, containment). | [cain42-memory-poison-ir](https://github.com/cainstudio/cain42-memory-poison-ir) · `MVP` |
| 05 | **Superorganism Efficiency** | Deterministic evaluator comparing collective vs isolated/fixed/single baselines with efficiency/poison-governance checks. | [cain42-superorganism-efficiency](https://github.com/cainstudio/cain42-superorganism-efficiency) · `MVP` |
| 17 | **OneMemory Vault** | Deterministic privacy evaluator for owner control, consent, minimization, expiry, forget, export, and memory-authority boundaries. | [cain42-onememory-vault](https://github.com/cainstudio/cain42-onememory-vault) · `MVP` |

### C. Agent Execution & Trust

| # | Product | Purpose (verified scope) | Repository / Status |
|---:|---|---|---|
| 06 | **Quorum Law Audit** | Deterministic quorum evaluator (n>2m, independence, sample size, audit quorum, portfolio coverage). | [cain42-quorum-audit](https://github.com/cainstudio/cain42-quorum-audit) · `MVP` |
| 07 | **Action Receipts API** | Hash-chained action receipts + offline verification, plus C42-2027-07 demo-rule evaluator. | [cain42-action-receipts](https://github.com/cainstudio/cain42-action-receipts) · `MVP` |
| 08 | **Swarm Circuit Breaker** | Deterministic evaluator for repeat loops, cost/depth ceilings, halt budget, and evidence preservation. | [cain42-swarm-circuit-breaker](https://github.com/cainstudio/cain42-swarm-circuit-breaker) · `MVP` |

### D. Testing & Enterprise Assurance

| # | Product | Purpose (verified scope) | Repository / Status |
|---:|---|---|---|
| 09 | **Multi-Agent Regression Lab** | Deterministic baseline-vs-candidate evaluator with aligned scenarios and exact McNemar-style p-value. | [cain42-multi-agent-regression-lab](https://github.com/cainstudio/cain42-multi-agent-regression-lab) · `MVP` |
| 10 | **Vendor Due Diligence** | Deterministic vendor evidence evaluator across authority/evidence/containment/memory/exit domains. | [cain42-vendor-due-diligence](https://github.com/cainstudio/cain42-vendor-due-diligence) · `MVP` |
| 11 | **EU AI Act Evidence** | Deterministic **evidence-readiness** evaluator (Art. 12/14/72 mapping). Not legal compliance/certification. | [cain42-eu-ai-act-evidence](https://github.com/cainstudio/cain42-eu-ai-act-evidence) · `MVP` |

### E. Governance & Financial Systems

| # | Product | Purpose (verified scope) | Repository / Status |
|---:|---|---|---|
| 12 | **Underwriting API** | Deterministic technical risk score/tier evaluator from supplied metrics. Not a binder/quote/coverage decision. | [cain42-underwriting-api](https://github.com/cainstudio/cain42-underwriting-api) · `MVP` |
| 13 | **Sovereign Trust Fabric** | Deterministic readiness evaluator (air-gap, BYOK, quorum, residency, offline verifier, SBOM, latency, no-cloud dependency). | [cain42-sovereign-trust-fabric](https://github.com/cainstudio/cain42-sovereign-trust-fabric) · `MVP` |
| 14 | **Board Governance Pack** | Deterministic governance/attestation evaluator for agent inventory, ownership, evidence coverage, high-risk gating. | [cain42-board-governance-pack](https://github.com/cainstudio/cain42-board-governance-pack) · `MVP` |

### F. Provenance & Agent Applications

| # | Product | Purpose (verified scope) | Repository / Status |
|---:|---|---|---|
| 15 | **Proof-Working AI Employee** | Deterministic evaluator for proofed tasks, approvals, cost/value, and human review controls. | [cain42-proof-working-ai-employee](https://github.com/cainstudio/cain42-proof-working-ai-employee) · `MVP` |
| 16 | **Creator Provenance Studio** | Deterministic provenance evaluator (source hashes, disclosure, human contribution ratio, chain/license). | [cain42-creator-provenance-studio](https://github.com/cainstudio/cain42-creator-provenance-studio) · `MVP` |
| 18 | **AgentScam Shield** | Deterministic risk-signal evaluator (identity, authority escalation, payment, domain mismatch, urgency). Not fraud adjudication. | [cain42-agentscam-shield](https://github.com/cainstudio/cain42-agentscam-shield) · `MVP` |

<details>
<summary><strong>Quick links: all 16 standalone repositories</strong></summary>

1. [cain42-governed-memory](https://github.com/cainstudio/cain42-governed-memory)
2. [cain42-memory-poison-ir](https://github.com/cainstudio/cain42-memory-poison-ir)
3. [cain42-superorganism-efficiency](https://github.com/cainstudio/cain42-superorganism-efficiency)
4. [cain42-quorum-audit](https://github.com/cainstudio/cain42-quorum-audit)
5. [cain42-action-receipts](https://github.com/cainstudio/cain42-action-receipts)
6. [cain42-swarm-circuit-breaker](https://github.com/cainstudio/cain42-swarm-circuit-breaker)
7. [cain42-multi-agent-regression-lab](https://github.com/cainstudio/cain42-multi-agent-regression-lab)
8. [cain42-vendor-due-diligence](https://github.com/cainstudio/cain42-vendor-due-diligence)
9. [cain42-eu-ai-act-evidence](https://github.com/cainstudio/cain42-eu-ai-act-evidence)
10. [cain42-underwriting-api](https://github.com/cainstudio/cain42-underwriting-api)
11. [cain42-sovereign-trust-fabric](https://github.com/cainstudio/cain42-sovereign-trust-fabric)
12. [cain42-board-governance-pack](https://github.com/cainstudio/cain42-board-governance-pack)
13. [cain42-proof-working-ai-employee](https://github.com/cainstudio/cain42-proof-working-ai-employee)
14. [cain42-creator-provenance-studio](https://github.com/cainstudio/cain42-creator-provenance-studio)
15. [cain42-onememory-vault](https://github.com/cainstudio/cain42-onememory-vault)
16. [cain42-agentscam-shield](https://github.com/cainstudio/cain42-agentscam-shield)

</details>

## What Open Core Means

- **Selected CAIN-42 components are available for public inspection and development.** The 16 repositories above are public open-core MVPs.
- **Product-specific licensing is governed by each repository's LICENSE file.** Do not assume one blanket license applies to every CAIN-42 repository.
- **Open-core availability does not mean all CAIN-42 systems are open source.** Proprietary research engines, private infrastructure, and unreleased research implementations remain outside this public product catalog unless explicitly authorized.
- **Public verification evidence does not automatically disclose proprietary implementation details.**

## Ecosystem Links

- [CAIN Studio](https://cainstudio.online) — hosted control plane / product surface for CAIN-42.
- [MCPGate](https://mcpgate.online) — enforcement boundary for MCP tool calls (authorization before execution).
- [ClawX](https://clawx.click) — public evidence/agent security surface and verifiable records.
- [CAIN-42 Hugging Face Space](https://huggingface.co/spaces/vicentenoriega/CAIN-42) — public demo/research space.

## Explore, Test, Contribute

- Pick a repo, read its README, run its local tests (`pytest -q` in most repos), and open issues/PRs.
- Report security issues privately via [SECURITY.md](SECURITY.md) / security@cainstudio.online.
- Product status labels in this README are portfolio-level (`MVP`, `SHARED IMPLEMENTATION / DEMO`) and not production/security/compliance certifications.

---
## RSI-X: CAN THE IMPROVER IMPROVE ITS OWN IMPROVEMENT? (current research priority)

**Question:** can CAIN's improver make itself better at producing improvements, then use that to improve again, across generations G0 → G5, under equal-compute controls, on held-out task families it never trained on? **Where it stands, 18 December 2026:** the machinery is built and tested. **No level of the six-level ladder has been tested yet.** **[RSI-X evidence index →](https://github.com/cainstudio/cain43-rsi-improver-001/blob/rsi-x-full-scale/RSI_X_EVIDENCE_INDEX.md)**

**New development, 18 December 2026 — [LSD-ENGINE](https://github.com/cainstudio/cain42-lsd-large-scale-discovery) (development, not the RSI-X improver engine):** a sibling engine that breaks the small-program limit with a *measured* L1–L4 complexity ladder, a discovery memory, and a three-level improver. **L1 solver improvement via learning is demonstrated** (library arms solve 0.52–0.57 of held-out tasks vs 0.00–0.14 without the library, at equal compute). **L2 improver improvement: PARTIAL** — an improver that validates on hard (L4) tasks discovers the high-value lever 7/8 seeds vs 1–2/8 for the frozen improver (held-out 0.554 vs 0.482 vs 0.143). **L3 second-order: PARTIAL** — the meta-improver adopts the better improver strategy ~25–38% of seeds vs 0% control. **B5 candidate-generation invention: PARTIAL** — the generator is now a modifiable *recipe*; a recipe-mutable improver discovers the `library_reuse` rule in 3/8 seeds vs 0/8 for parameter tuning. **B6 discovery-mechanism evolution: PASS on B5's three bottlenecks** — structural-first selection makes `library_reuse` discovery reliable (8/8 vs 3/8) and a predictive cheap pre-screen halves improver compute (108k→50.5k ops) at equal held-out (0.571), causal vs 2× extra search. Still selects human-designed rules; no autonomous operator invention (levels 4–6 not tested). **B7 autonomous invention of the improvement engine: NULL / NOT-IMPROVED (honest)** — the predictor was parameterized and searched, but the config space is flat (no config beats the human default); the 29-task bank is saturated, so genuine invention needs a harder/different distribution (the L6 gap). **L4/L5/L6: NOT ESTABLISHED.** [Full report](https://github.com/cainstudio/cain42-lsd-large-scale-discovery/blob/main/REPORT.md) · [B6 results](https://github.com/cainstudio/cain42-lsd-large-scale-discovery/blob/main/B6_RESULTS.md) · [B7 results](https://github.com/cainstudio/cain42-lsd-large-scale-discovery/blob/main/B7_RESULTS.md) · [bottlenecks](https://github.com/cainstudio/cain42-lsd-large-scale-discovery/blob/main/BOTTLENECK_REPORT.md) · [atlas R-15](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/research/RSI_EVIDENCE_REGISTER.md).

| Research claim | Current status |
|---|---|
| RSI-X engineering: improver, self-modification, promotion gate, generation snapshots and change records, capability metrics | Implemented ([source](https://github.com/cainstudio/cain43-rsi-improver-001/tree/rsi-x-full-scale/engine)) |
| Campaign, export, metric and split-gate tests | 40/40, 10/10, 17/17, 22/22: rerun by two of our sessions on a fresh clone of [`9726055`](https://github.com/cainstudio/cain43-rsi-improver-001/commit/972605590cddb4adb08142110f53d8137fd247e7). Internal checks, not evidence for RSI |
| Evidence verifier vs forged evidence | Round 1: v1 let 23 of 24 forged packages pass; v2 ([`d4afe4c`](https://github.com/cainstudio/cain43-rsi-improver-001/commit/d4afe4cfed1ff623affb2f6a98deb05ea1079059)) detects all 24. Round 2: **14 of 24 new forgeries detected, 10 still pass** (listed). A verifier PASS cannot yet tell invented raw data from real raw data ([details](https://github.com/cainstudio/cain43-rsi-improver-001/blob/rsi-x-full-scale/reviews/VERIFIER_V2_CHANGES_0aa395.md)) |
| Preregistration | **DRAFT, not frozen.** Amendments A1–A3 approved by the owner ([folder](https://github.com/cainstudio/cain43-rsi-improver-001/tree/rsi-x-full-scale/preregistration)) |
| Sealed held-out sets | RSX-2 final set sealed: 40 tasks, 37 families, rule published before probing ([commitment](https://github.com/cainstudio/cain43-rsi-improver-001/blob/rsi-x-full-scale/heldout/rsx2/COMMITMENT.md)). Gate batches for G1–G5: being built |
| Development pilot | Small pilot stopped: 0 accepted changes, yield 0 ([record](https://github.com/cainstudio/cain43-rsi-improver-001/tree/rsi-x-full-scale/results/pilot_dev)). Full-scale pilot: **not run yet** |
| Cloud server | **Not deployed yet.** Deployment tooling published ([cloud/](https://github.com/cainstudio/cain43-rsi-improver-001/tree/rsi-x-full-scale/cloud)); nothing has run on it |
| L1 solver · L2 improver · L3 second-order · L4 generational · L5 compounding · L6 transfer | **NOT TESTED** (all six) |
| AGI | **NOT ESTABLISHED** |
| RSI | **EXPERIMENTAL** |
| Second-order RSI | **NOT ESTABLISHED** |
| Multi-generational compounding | **NOT ESTABLISHED** |
| Independent scientific replication of an RSI result | **None yet**, open to anyone |

Kinds of evidence, never mixed: engineering (exists) · development pilot (not run at full scale) · confirmatory results (none) · outside reproduction of RSI-X (none) · independent scientific replication (none yet). Check it yourself: `git clone -b rsi-x-full-scale https://github.com/cainstudio/cain43-rsi-improver-001 && cd cain43-rsi-improver-001 && python3 -I tools/verify_rsi_evidence.py --expect-commit <commit from this page>`. Stronger: run a verifier copy you trust against the clone (`python3 -I /path/to/your/copy/verify_rsi_evidence.py --root <clone> --expect-commit <sha>`); the package's own copy could have been replaced. Current branch head: [`ee0078d`](https://github.com/cainstudio/cain43-rsi-improver-001/commit/ee0078d3c538d079d0f35ac64b509bed106720c6).

## START HERE — INDEPENDENT VERIFICATION OF CAIN

**In plain English:** CAIN-42 is a research system that searches for small programs, learns from what it found, and tests whether that learning really made it better. **CAIN-43** is the public package that lets anyone rerun one CAIN-42 experiment, KSR-81R, on their own computer. You do not have to trust us: every step below runs offline on your machine.

| Status | Today |
|---|---|
| AGI | **NOT ESTABLISHED** |
| RSI (recursive self-improvement) | **EXPERIMENTAL**: a hypothesis under test |
| Second-order RSI (the improver improving how it improves) | **NOT ESTABLISHED** ([KSR-143R](CLAIMS.md#ksr143r), [IMPROVER-1](CLAIMS.md#improver1)) |
| Multi-generational compounding | **NOT ESTABLISHED** ([V12](CLAIMS.md#v12-p2)) |
| Level E | **NOT ESTABLISHED** |
| Independent scientific replication of an RSI result | **None yet**, open to anyone ([how](https://github.com/cainstudio/cain-43-independent-reproduction/blob/main/docs/EXTERNAL_SUBMISSION.md)) |
| Outside checks so far | [Darla Brown](https://zenodo.org/records/25246277): signed, self-declared independent rerun of the frozen KSR-81R engine, 14 of 14 main checks (run output not public yet) · [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger): signed paid offline review of published files |

**Inspect the source → Build CAIN → Run CAIN → Reproduce the evidence → Challenge the results**

| Step | Where | What it shows |
|---|---|---|
| 1. Inspect | [`cain/ksr81r/`](https://github.com/cainstudio/cain-43-independent-reproduction/tree/35a17207661d6e18af79e689064a7734bc06286b/cain/ksr81r): the frozen KSR-81R engine, six pure-Python files, no dependencies, no GPU, no network | Its hashes match the KSR-81R plan. Open source under Apache-2.0 since 18 December 2026 (before that, a non-commercial licence). The production engine is private ([notice](https://github.com/cainstudio/cain-43-independent-reproduction/blob/main/NOTICE.md)) |
| 2. Quick check, about 10 seconds | `./VERIFY_QUICK.sh --expect-commit <sha>` | Engine, sealed record and every shipped file match their SHA-256 hashes; missing, changed or added files fail; the checkout must equal the commit you name. **Integrity only, not a reproduction** |
| 3. Build and run, 12 to 14 minutes on 2 CPUs | `./VERIFY_FULL.sh` (standard library only; a [Dockerfile](https://github.com/cainstudio/cain-43-independent-reproduction/blob/main/environment/Dockerfile) is included) | Your machine regenerates all 40 seeds and an evaluator rescores them; verdict `REPRODUCED` needs 14 of 14 main claims. Our own clean-room Docker runs on 18 December (no network, 2 CPUs): `REPRODUCED`, 14/14 and 2/2, in 727 s and 841 s; on the current main's code (commit `738f7f8`): `REPRODUCED` in 866 s |
| 4. Challenge | [Claims with the evidence against them](CLAIMS.md) · [verification status](VERIFICATION_STATUS.md) · [limits](https://github.com/cainstudio/cain-42-rsi-limitations) · [corrections](https://github.com/cainstudio/cain-42-rsi-corrections) · [bring your own target](docs/EXTERNAL_TARGET_PROTOCOL.md) | What would prove each claim wrong; tests on problems we did not write |

```bash
git clone https://github.com/cainstudio/cain-43-independent-reproduction && cd cain-43-independent-reproduction
./VERIFY_QUICK.sh --expect-commit 35a17207661d6e18af79e689064a7734bc06286b
# expected last line: QUICK INTEGRITY CHECK: PASS (8/8 steps) — anchored to the expected value(s) you supplied; integrity only; ...
```
Take the commit from somewhere other than the repository itself, such as this page or a paper that cites it. Without `--expect-commit`, the check compares the package only with its own manifest and says `UNANCHORED`: someone who edits a file and its manifest line together would still pass.
Last checked by us: **18 December 2026**, commit [`35a1720`](https://github.com/cainstudio/cain-43-independent-reproduction/commit/35a17207661d6e18af79e689064a7734bc06286b), fresh clone, network blocked, Python 3.14, Linux x86_64, 2 CPUs: 8 of 8 in 10.9 s (earlier commit `c3337e1`: 7 of 7 in 9.2 s; that version missed an edit made together with its manifest line, fixed in [PR #9](https://github.com/cainstudio/cain-43-independent-reproduction/pull/9)). `python3 -I tools/tamper_matrix.py` damages 10 clones in different ways, after checking that an undamaged clone passes; all 10 are rejected (exit code 1). Step-by-step guide: [RESEARCHER_START_HERE.md](https://github.com/cainstudio/cain-43-independent-reproduction/blob/main/RESEARCHER_START_HERE.md). That was our own check, not an outside one. **What the rerun proves:** the code repeats its own numbers. Those numbers, after the [15 December correction](CLAIMS.md#ksr143r), show **no second-order gain at equal compute**.

**Every claim, rechecked:** on 18 December 2026 we reran the checkers of 37 of the 45 claims on this page, each from a clean copy of its exact commit; all 37 passed (internal check; 8 claims have no runnable checker). Results, times and output: [verification status](VERIFICATION_STATUS.md).

**Evidence:** [RSI evidence atlas](https://github.com/cainstudio/cain42-rsi-evidence-atlas) (every RSI claim, classified) · [Red-team kit](https://github.com/cainstudio/cain-42-verifier-redteam) (tampers with published bundles; their verifiers must reject) · [Outside review ledger](https://github.com/cainstudio/cain-42-external-review-ledger). **Report a finding:** [open an issue](https://github.com/cainstudio/cain-43-independent-reproduction/issues/new?template=external-reproduction-audit.md); security problems privately to security@cainstudio.online.


| In 30 seconds | |
|---|---|
| **What is it?** | One platform to develop intelligent systems, test whether they really improved, and control what they may do |
| **Why does it matter?** | AI teams often cannot tell real improvement from more compute or luck, or prove what their agents were allowed to do |
| **What makes it different?** | Learning, inheritance, fair testing and controlled execution in one design, with failures published beside gains |
| **What exists today?** | Research engines, public experiments, [a live decision service](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW/blob/main/DEMOS.md#1-ask-the-live-decision-service), and [demos you can run](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW/blob/main/DEMOS.md) |
| **Where is it going?** | [Seven measurable milestones in 12 months](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW/blob/main/MILESTONES.md), then a platform that AI teams pay for |

### [Investors and reviewers: start here](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW)
**[Run the demos](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW/blob/main/DEMOS.md) · [Business case](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW/blob/main/BUSINESS_CASE.md) · [12-month milestones](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW/blob/main/MILESTONES.md) · [Architecture](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW/blob/main/ARCHITECTURE.md) · [Our own audit](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW/blob/main/AUDIT.md)**

### [RSI evidence atlas: start here](https://github.com/cainstudio/cain42-rsi-evidence-atlas)
Every candidate CAIN-42 RSI claim (757, from 956 public repositories; 57 duplicate rows kept but not counted) in one registry, each linked to its source and commit and placed in one of 7 classes (atlas v1.3.4, 18 Dec 2026).

**New (v1.3.0):** [RSI evidence dashboard](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/RSI_EVIDENCE_DASHBOARD.md) · [Start here: independent researcher guide](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/INDEPENDENT_RESEARCHER_START_HERE.md) · [Master evidence register](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/research/RSI_EVIDENCE_REGISTER.md) · [Research index](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/research/index.md) · [Corrections](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/SCIENTIFIC_CORRECTIONS.md)

| | |
|---|---|
| Verified bounded RSI | **none** |
| Partially verified | 2, after a blind second reading lowered three others ([why](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/SECOND_READING.md)). Strongest: [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test), an evolved improver better at improving solvers, +4.4 points; not self-caused and not repeated |
| Failed or contradicted | 185, all kept (latest: [IMPROVER-2](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/research/IMPROVER-2/PUBLICATION_NOTE.md): self-directed edits changed nothing, every successor fell back to the baseline, no compounding; before it [GENESIS-INF-1](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/blob/f886221f08445a07a221d2654d826ab9ae6da0fe/inf1/RESULTS.md), no gate passed) |
| Latest results | [KSR-154](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/research/KSR-154/): second-order RSI not supported — a self-modified improver matched an original improver given the same edits. [KSR-153](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/research/KSR-153/): an engine rediscovers a reusable primitive, held-out solve 0.625 → 1.000 at ~11× less compute (human-placed composite). [KSR-151](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/research/KSR-151/): no estimator is both valid and powered at C≈100 clusters; the earlier "Bayesian valid" claim is retracted as a grid artifact. [Stream V2](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/research/reruns/stream-v2-2026-12-17/): +0.1500 solve rate (95% CI +0.1307 to +0.1693) at 0.6728× the human design's operations, re-run 90/90 identical; first-order only, same task families |
| Outside verification | Darla Brown: signed reproduction of the frozen KSR-81R engine (14/14 main checks) · Amanda: signed paid offline review (165 checks, 100 repositories) · no independent scientific replication of an RSI result yet |
| Check it yourself | `python3 -I tools/check_atlas.py`, then follow the [start-here guide](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/INDEPENDENT_RESEARCHER_START_HERE.md) or reproduce IMPROVER-1 with `./verify.sh rerun 5001` ([guide](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/SCIENTIST_REPRODUCTION_GUIDE.md)). Automated checks are written but not yet switched on ([ci/README.md](https://github.com/cainstudio/cain42-rsi-evidence-atlas/blob/main/ci/README.md)) |

![Diagram: research engines feed fair tests, what passes is inherited and feeds the engines. Supported by CAIN Studio, MCPGate, ClawX and public evidence](assets/cain42-platform-diagram.svg)

| Research highlight | Result | The catch |
|---|---|---|
| [Inheriting knowledge across generations](https://github.com/cainstudio/cain42-cie-1-inheritance-study) | +12.9 points, cost repaid | Only while the world stays the same |
| [The whole loop in one small demo](https://github.com/cainstudio/cain42-unified-loop-demo) | 31.9% before, 66.9% after, same limit | Made-up puzzles. The whole did not beat its best part |
| [Generations compared on two axes](https://cainstudio.github.io/CAIN42-GENERATIONAL-RSI/) | Solving: 13.1% to 30.4% in eight generations | Growth slowed. Improving is measured in IMPROVER-1 only |
| [An improver that improves itself](https://github.com/cainstudio/cain42-improver-1-self-improvement-test) | Better at improving solvers: +4.4 and +5.1 points in two scorings | Improving itself was not the reason. The main test, making better improvers, narrowly failed |

<br>

### The science in short
- **Where it stands:** [five scientific and commercial goals and their state](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/PLATFORM.md), and [a ledger of 20 general abilities](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/evolution/capabilities/README.md). Seven are demonstrated, all in narrow settings.
- **What it is trying to become:** many research engines that share verified discoveries and improve together, a "superorganism".
- **What it has shown:** in our own tests, engines that learn from their own finds solve more tasks than the same engines without that learning. Whether that repays the compute spent learning depends on the setting: it did in three studies and did not in four ([section 9](#9-what-is-holding-it-back)).
- **What is unproven:** gains that keep compounding, general intelligence, and the superorganism itself.
- **How to check:** [rerun a result in seconds](#13-check-a-result-yourself), or read [every claim with the evidence against it](CLAIMS.md).

**[Research](RESEARCH_INDEX.md) · [RSI](RESEARCH_INDEX.md#rsi) · [Collective intelligence](RESEARCH_INDEX.md#collective-intelligence) · [Trust and safety](RESEARCH_INDEX.md#trust-and-safety) · [Scientific evidence](CLAIMS.md) · [Take part](RESEARCHERS.md)**


## 6. What CAIN-42 can do today
- **Find programs** that fit examples: lists, text, grids, logic circuits and number sequences.
- **Learn from its own finished work** which steps to try first, which saves search.
- **Discover reusable parts**, such as small functions and ways to run an operation backwards.
- **Judge some of its own answers** better than by program length alone.
- **Block tool calls that are not authorized**, and keep signed records of what ran.

These are narrow abilities, mostly tested on artificial tasks.

## 7. Strongest findings
<!-- GEN:FINDINGS -->
| What we tested | Result | The catch |
|---|---|---|
| [Learning from its own finished work which operations to try first solves more tasks with fewer operations.](CLAIMS.md#onjob1-h) | **Supported.** +8.8 to +13.8 points | With tasks that share nothing, it cost 5.0 points on number sequences. |
| [Learning from practice which experiments to try first finds more physics laws within 400 measurements than a random order.](CLAIMS.md#sci1-t3) | **Supported.** +8.8 points [+3.8, +14.3] | The practice did not pay for itself: when random order also got its share of the practice measurements, the learned order was 3.8 points behind [-9.5, +1.0]. With 3,000 measurements the lead was 2.2 points. |
| [On Boolean circuits, a library of parts the engine found for itself improves search at equal compute.](CLAIMS.md#hiercomp2-lib) | **Supported.** +23.39 points | On two domains with richer starting operations the library made things worse (-5.89 points on number sequences). Counting task families instead of seeds, none of the ten planned tests passes. |
| [At equal compute steps, seven self-training updates beat one on sealed OEIS sequences.](CLAIMS.md#seqrec1-h1) | **Supported.** 43% higher score [37%, 49%] | The best version still solved only 2.8% of the sequences. One update came after only 1/8 of practice, so timing may explain part of the gain. Other CAIN-42 studies (ASCENT-1, RECUR-8, HIERCOMP-1, HIERCOMP-2) found no benefit from extra rounds. |
| [With 4,000 practice tasks, learning from its own finds each round beats not doing so.](CLAIMS.md#mert3-p2) | **Supported.** +2.02 points [+1.68, +2.37] | Spending the practice work directly on the test beat it at every size, by 12 to 41 points. With 80 practice tasks, feedback did not help. |
| [On list programs, letting each new version teach the next solves more tasks than improving once.](CLAIMS.md#v12-p1) | **Supported.** +1.06 points [+0.76, +1.36] | The starting engine, given the same practice compute directly, solved more (43.3% against 41.8%). A handwritten library also did better. |
| [While its world stays the same, an engine that inherits what earlier generations found solves more new tasks than the same engine starting fresh, and repays its cost.](CLAIMS.md#cie1-t1) | **Supported.** +12.9 points [+11.6, +14.3] | With one block changing each generation the advantage was gone by generation 5. When every block changed, inheriting hurt. Where tasks share nothing it did 2.9 points worse than never learning. |
| [MCPGate blocks tool calls that are not authorized.](CLAIMS.md#trust-gate) | **Supported.** 12 of 12 attacks blocked | The test covers the attacks we chose. No outside security review has been done. |
<!-- /GEN:FINDINGS -->

## 8. What failed, or only partly worked
<!-- GEN:FAILED -->
| What we tested | Result | What happened |
|---|---|---|
| [The gains keep compounding after generation 3.](CLAIMS.md#v12-p2) | **Not supported.** +0.07 points [-0.17, +0.31] | No measurable gain from generation 3 to 8. |
| [Feeding its own improvements back in beats a teacher that never improves.](CLAIMS.md#onjob1-r1) | **Not supported.** -1.3 points [-2.4, -0.2] | It did slightly worse. |
| [A search strategy can be inherited and improved across generations.](CLAIMS.md#lineage3) | **Not supported.** +0.11 points [-0.76, +0.95] | Random search with two or four times the compute beat the inherited lineage by 0.75 and 1.37 points. |
| [The recursive KSR engine beats a frozen improver at equal compute.](CLAIMS.md#ksr143r) | **Not supported.** +0.0433 [+0.0208, +0.0659] | That is below the study's 0.05 bar, and with a slightly larger budget the lead vanished (-0.0067 [-0.0325, +0.0191]). |
| [V13's gains hold against a baseline that also removes duplicate programs.](CLAIMS.md#v13-audit) | **Partially supported.** 1 of 4 planned tests | The text gains vanished (-0.6 and -0.1). At equal total operations the grid result reversed (-6.9 [-14.8, +1.0], exploratory). |
| [Experiments the engine builds for itself find more physics laws than the ones it was given.](CLAIMS.md#sci1-t1) | **Not supported.** -3.6 points [-5.5, -1.9] | 39.1% against 42.8%: 1 law up, 17 down, corrected p 0.0004. Building on its own inventions did not help either (-1.6 points [-2.9, -0.2], corrected p 0.13). |
| [A new bit-packed search and a new evaluator solve more LogicCirc puzzles than the baseline.](CLAIMS.md#rse2-h1) | **Not supported.** 9.1% against 9.3% | 9.1% against 9.3% at about twice the operations |
| [Working backwards from the answer, saving partial results and a learned evaluator solve at least 10 points more logic puzzles.](CLAIMS.md#rse3) | **Not supported.** +2.27 points | Wrong answers rose by 3.18 points. The learned evaluator changed nothing and did not carry over to grids (+0.68, p 0.25, at 2.7 times the operations). The whole gain came from saving partial results: that version alone solved the same 10 of 440, so working backwards added nothing. |
| [An exact search over program outputs solves at least 10 points more logic puzzles and carries over to text.](CLAIMS.md#rse4) | **Not supported.** -2.05 points | Logic puzzles -2.05 points at 7.74 times the operations; text -18.58 points. |
| [Learning which gates are common helps pick the right circuit on unfamiliar puzzle families.](CLAIMS.md#chooser-1) | **Not supported.** 11.6% against 12.0% | 11.6% with learning, 12.0% without, 9.8% for smallest circuit |
| [Keeping more different candidate programs, and judging them with a learned evaluator, solves more logic puzzles.](CLAIMS.md#targetpool) | **Not supported.** 0.0 points | Nothing more was solved and nothing less was overfitted: 12 of 220 in every improved arm, at 49% more operations. Calibration found no informative pools, so the evaluator fell back to its starting weights. |
| [Five generations of practice help it simplify unfamiliar formulas better than blind search.](CLAIMS.md#proofopt1-t1) | **Not supported.** -5.1 points [-7.8, -2.5] | It did worse: 87.9% against 92.9% for blind search with the same work. Repeating the cycle added 0.28 points. |
| [Inheriting how far each learning method was trusted makes the next generation learn better.](CLAIMS.md#cie1-t9) | **Not supported.** +0.28 points [-0.06, +0.62] | Below the bar of 1 point, and the interval includes zero. |
<!-- /GEN:FAILED -->

More: [negative results](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/NEGATIVE_RESULTS.md) · [corrections](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/corrections-2026-12-15/README.md) · [dropped ideas](https://github.com/cainstudio/cain42-mert3-dropped-ideas-devlog)

## 9. What is holding it back
1. **Learning repays its cost only in some settings.** It did in [SEQREC-1](CLAIMS.md#seqrec1-h1): at equal total steps, practice included, the learning engine scored 3.9 times as high as an engine with hand-set starting odds that never learns. It did in [ONJOB-1](CLAIMS.md#onjob1-h), which learns from work it was doing anyway, but there it made things worse on number sequences that share nothing. It did in [CIE-1](CLAIMS.md#cie1-t1) while its world stayed the same. It did not in [V12](CLAIMS.md#v12-p1), [PROOFOPT-1](CLAIMS.md#proofopt1-t1), [MERT-3](CLAIMS.md#mert3-p2) or [SCI-1](CLAIMS.md#sci1-t3). Corrected 16 December: this page briefly said that learning did not repay its cost in our main tests.
2. **Later rounds add little.** Gains level off, and we do not yet know why.
3. **It finds right answers it cannot recognize.** In logic puzzles with ten times the search, the right circuit was found in 62% of cases and picked in 9% to 16% ([record](CLAIMS.md#rse2-fu1)).
4. **Finds do not travel well.** Parts that help in one field often slow the search in another.
5. **Few outside checks.** Most results have only been checked by us.

## 10. Experiments on self-improvement
"Self-improvement" covers very different things, so we count them separately.

<!-- GEN:RSI-KINDS -->
| Kind of improvement | Where it stands | Evidence |
|---|---|---|
| Learning from its own work | 4 supported; 1 not supported | [ONJOB-1 (H1 to H3)](CLAIMS.md#onjob1-h), [SCI-1 final test](CLAIMS.md#sci1-t3), [MERT-3](CLAIMS.md#mert3-p2), [SEQREC-1 (H1, H1b)](CLAIMS.md#seqrec1-h1), [PROOFOPT-1](CLAIMS.md#proofopt1-t1) |
| Inventing reusable parts or experiments | 1 supported; 1 not supported | [HIERCOMP-2 (H4 to H6)](CLAIMS.md#hiercomp2-lib), [SCI-1 final test](CLAIMS.md#sci1-t1) |
| An improved version teaching the next | 2 supported; 2 not supported | [V12 (P1, P3)](CLAIMS.md#v12-p1), [CIE-1 (T1, T3, T4)](CLAIMS.md#cie1-t1), [ONJOB-1 (R1)](CLAIMS.md#onjob1-r1), [RSI-LINEAGE-2](CLAIMS.md#lineage2) |
| Gains that keep compounding | 4 not supported | [V12 (P2)](CLAIMS.md#v12-p2), [ASCENT-1 (P2)](CLAIMS.md#ascent1-p2), [HIERCOMP-2 (H10)](CLAIMS.md#hiercomp2-h10), [SEQREC-1 (H2)](CLAIMS.md#seqrec1-h2) |
| Improving the way it improves | 4 not supported | [RSI-LINEAGE-3](CLAIMS.md#lineage3), [KSR-143R](CLAIMS.md#ksr143r), [CIE-1 (T9)](CLAIMS.md#cie1-t9), [IMPROVER-1](CLAIMS.md#improver1) |
| Judging its own answers | 1 supported; 3 not supported | [V14](CLAIMS.md#v14-p1), [Circuit chooser](CLAIMS.md#chooser-1), [Target-pool pilot (RSE cycle 1)](CLAIMS.md#targetpool), [RSE-3](CLAIMS.md#rse3) |
<!-- /GEN:RSI-KINDS -->

**The newest result, 17 December 2026:** in [CIE-1](CLAIMS.md#cie1-t1), handing finds to later generations helped a lot while the world stayed the same, and stopped helping when it changed. Improving the way the engine learns did not help. In [IMPROVER-1](CLAIMS.md#improver1), an improver got better at improving solvers, but improving itself was not the reason. [Full report](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/evolution/growth/GENERATIONAL_EVIDENCE_REPORT.md).

**The cycle before it, 16 December, was negative.** Keeping more candidate answers made the pool larger (0.49 to 2.18 per puzzle) but solved nothing more. The learned evaluator had no informative examples to learn from, so it fell back to its starting weights. Three follow-ups ([RSE-2](CLAIMS.md#rse2-h1), [RSE-3](CLAIMS.md#rse3), [RSE-4](CLAIMS.md#rse4)) did not fix it. The next step needs new experiments, not a new reading of these.

<details>
<summary><b>Every recent study, with limits and exact commits</b></summary>

<!-- CAIN42-HEADQUARTERS:BEGIN -->
<!-- PINNED-EVIDENCE:BEGIN -->
## 📌 Pinned: newest CAIN-42 AGI–RSI superorganism evidence (17 December 2026)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification: [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (signed paid offline review, 165 checks across 100 repositories) · [Darla Brown](https://zenodo.org/records/25246277) (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; run output not public yet)**

| Study | What it found | Commit |
|---|---|---|
| **[CIE-1: does it pay to inherit what earlier generations found?](https://github.com/cainstudio/cain42-cie-1-inheritance-study)** | **9 of 13 planned tests supported; the second-order test was not.** An engine that inherits solved 12.9 points more puzzles than the same engine starting fresh and repaid its full cost, while its world stayed the same. With one block changing each generation the advantage was gone by generation 5. Improving the way it learns added 0.28 points (pass mark 1). | [`9c32558`](https://github.com/cainstudio/cain42-cie-1-inheritance-study/tree/9c325586505c6f3e0a73f303c389846ba9795660) |
| **[IMPROVER-1: does an improver that improves itself become a better improver?](https://github.com/cainstudio/cain42-improver-1-self-improvement-test)** | **Not shown: the improver got better at improving solvers, but improving itself was not the reason.** After eight rounds it solved 4.1 to 5.1 more tasks per 100 than the original improver, also on three sealed kinds. The original making the same rounds of edits did as well. The main test narrowly failed: +0.9992 and +1.31 points in two scorings, pass mark 1.0 in both. | [`e3a298f`](https://github.com/cainstudio/cain42-improver-1-self-improvement-test/tree/e3a298f2c0ca1c85c83fdb3740bd4047d5261433) |
| **[HIERCOMP-2: inverse-guided bidirectional discovery & causal library ablation](https://github.com/cainstudio/cain42-hiercomp-2-inverse-rsi)** | **3 of 10 planned tests supported** on 20 fresh seeds (`201..220`, 74,880 evals; 45,682 programs clean-room re-executed, 0 mismatches). On `BOOL4`, `G4_INV_HIER` beat unconfounded OE-ON `OE_EQ_LEDGER` by **+23.91pp** (52.6% vs 28.6%, 20/20 seeds, Holm p=0.00001) at **0.846× ops and 0.927× CPU**, beat `G1_INV_EQ_LEDGER` (inverse search without library) by **+23.39pp** at **0.985× ops and 0.999× CPU**, beat `RANDOM_LIB` (+25.47pp) and `HAND_BASELINE` (+4.79pp). Autonomous G1 unary-inverse expansion (`G1_INV`) beat `G0_OE` on **19/20 `REG8` seeds** (+4.69pp, 0.835× ops) and **20/20 `SEQ1D` seeds** (+4.11pp, 0.909× ops, 0.927× CPU; below +5pp bar), recovering `G6` by +9.3pp (`REG8`) and +4.4pp (`SEQ1D`) vs HIERCOMP-1, with transferred `w*` beating negated `w*` on unseen `REG8` (+1.35pp, 15+/2-, p=0.0012). **Honest failures:** 14-op library discovery still trailed `G1_INV_EQ_LEDGER` (`SEQ1D` -5.89pp) and Round-2 compounding remained flat (-0.21pp). **Separate check:** scores reproduce and 16,855 Boolean programs reran with 0 mismatches, but counting task families instead of seeds (stricter, unplanned), none of the ten tests passes after correction. Transfer did not beat the fair baseline, and a second round added nothing. | [`33013f0`](https://github.com/cainstudio/cain42-hiercomp-2-inverse-rsi/tree/33013f09d90c8bfe539893e081b22204faf7045a) |
| **[External reproduction by Darla Brown](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/external_reproductions/2026-12-15-darla-brown)** | **An outside person ran a CAIN engine and reports the same result.** On 15 December 2026 Darla Brown published a signed statement that they ran the frozen KSR-81R engine on their own Android device: 14 of 14 main checks reproduced, with 6 secondary differences disclosed. The signature is valid. The run logs and raw output are not public yet, so others cannot check the run itself. It covers KSR-81R only, not V6-V14, AGI or RSI. | [Zenodo 25246277](https://zenodo.org/records/25246277) |
| **[External review by Amanda](https://github.com/cainstudio/cain-42-external-review-ledger)** | **An outside reviewer ran the public checks and signed a PASS.** On 8 December 2026 Amanda (`1amanda-ctrl`) reported 165 offline checks passing across 100 public CAIN-42 repositories. The signature is valid. This was a paid review ($500), and independence is not established. It covers file integrity and published statistics, not whether the scientific claims are true. | [Signed report](https://github.com/cainstudio/cain-42-external-review-ledger/blob/main/ATTESTATION_1AMANDA_2026-12-08.json) |
| **[ONJOB-1: learning on the job works; the recursive loop does not add to it](https://github.com/cainstudio/cain42-onjob-1-learning-study)** | **3 of 4 planned tests supported; recursion reversed.** On 20 fresh seeds, learning from its own finished work which operations to try first solved more tasks with fewer operations: text +13.8 points, grids +12.7, number sequences (a new domain) +8.8. **The recursive loop gave no benefit:** -1.3 points [-2.4, -0.2] against the same learner taught by a solver that never improves. Learning can hurt when tasks share nothing (-5.0 on sequences). Synthetic tasks; first-order learning, not evidence of RSI. The plan was published first; all 270,000 results replayed with 0 mismatches. | [`41aee07`](https://github.com/cainstudio/cain42-onjob-1-learning-study/tree/41aee07f6873789cd6ab8fbb39165c4961b9e423) |
| **[Audit of MERT-2 and HIERCOMP-1: fair baselines](https://github.com/cainstudio/cain42-mert2-hiercomp-fair-baseline-audit)** | **1 of 8 planned tests supported.** On 20 fresh seeds, MERT-2 beat a fair baseline on logic circuits (19.4% vs 0.0%). Text showed no gain. Six other gains of 10 to 23 points missed the strict test, which counts task families. In MERT-2 the discovered algebra did the work: without the learned library it scored about the same, and better on arithmetic (67.5% vs 56.7%). Internal audit; the plan was published first. | [`f1c12b6`](https://github.com/cainstudio/cain42-mert2-hiercomp-fair-baseline-audit/tree/f1c12b6d1867b57b057078e0c44f5d31841ebdc7) |
| **[MERT-3: feedback needs plenty of practice](https://github.com/cainstudio/cain42-mert-3-feedback-study)** | **All 5 planned tests supported, but learning was not worth its cost.** On 100 new artificial worlds, learning from its own finds each round did not help with 80 practice tasks and did with 4,000 (+2.0 points), even at equal total practice work. Spending the practice work directly on the test beat it at every size, by 12 to 41 points. **Limits:** the gain over learning once was small (+0.63) and reversed in one of four search settings; the learner uses the same kind of table that generates the worlds. 130,665 saved answers were rerun blind by a second Claude session: 0 mismatches. | [`a659ba2`](https://github.com/cainstudio/cain42-mert-3-feedback-study/tree/a659ba261b917ee8dd82a37e8a5b4b5b9c7fd144) |
| **[MERT-3: two dropped ideas (development log)](https://github.com/cainstudio/cain42-mert3-dropped-ideas-devlog)** | **Neither recursive loop showed a clear gain, so both were dropped.** Building on its own finds did not clearly help CAIN-42 find more ways to undo operations (for example 179 without and 175 with feedback, and 162 and 164, over 40 worlds each), and it used more computing. Reusing discovered laws made finding laws cheaper but barely helped solve tasks. Unplanned development screens, not a confirmed result. | [`5a2a4a2`](https://github.com/cainstudio/cain42-mert3-dropped-ideas-devlog/tree/5a2a4a28e494dae243e027406c82e6c90b4cc9a8) |
| **[SCI-1: choosing and building experiments to find physics laws](https://github.com/cainstudio/cain42-sci-1-physics-law-study)** | **Final test: learning what to try first helped; inventing new experiments did not.** 1 of 4 planned tests supported, and the plan was published first. On 58 laws collected by others, with ten seeds and 1% measurement error, a learned order of experiments solved 34.7% within 400 measurements, against 25.9% for random order (+8.8 [+3.8, +14.3]). That did not repay the practice it took. Experiments the engine built for itself did worse than spending the same formula tries on search (-3.6 [-5.5, -1.9]), and building on its own inventions did not help. Not evidence of RSI. **Limits:** known laws only; Claude wrote the experiments and the building kit. An earlier development gain was corrected on 16 December. | [`949dad8`](https://github.com/cainstudio/cain42-sci-1-physics-law-study/tree/949dad8b98542c99afe1664e61dc50cfddca70c8) |
| **[Circuit chooser: can CAIN-42 learn which answer to pick?](https://github.com/cainstudio/cain42-rse-2-logiccirc-study/blob/main/followup/chooser/REPORT.md)** | **Negative result.** Many circuits fit each logic puzzle, so the engine tried to learn which kinds of gate right answers use. On puzzle families it had not practised on, it picked the right circuit in 11.6% of puzzles, against 12.0% for the same rule without learning and 9.8% for picking a smallest circuit. Claude designed the rules; the engine learned the weights. Development only: no plan was published beforehand. **Limits:** the ten splits reuse the same 20 puzzle families, and only one kind of learning was tested. | [`620d498`](https://github.com/cainstudio/cain42-rse-2-logiccirc-study/tree/620d498066c3f594b07ffbc507ec4b00eb54e3b5) |
| **[RSE-2: why better search does not solve LogicCirc](https://github.com/cainstudio/cain42-rse-2-logiccirc-study)** | **Negative result.** On ten seeds, a new bit-packed search solved no more logic puzzles than the baseline (9.1% against 9.3%) at twice the operations, and a new evaluator did not choose better. A simple rule carried over to grid puzzles made them worse (-3.2 points). **Follow-up:** each puzzle shows 8 of 16 truth-table rows, so 256 circuits fit. With ten times the search budget the right one is among the candidates in 62% of puzzles, but simple rules pick it in only 9% to 16%. (Corrected 16 December: an earlier version blamed missing information alone and gave 12.1% as the limit.) **Limits:** exploratory, because the plan was not published beforehand, and 24 puzzles repeat in every seed. All 3,080 rows were rerun with 0 differences. | [`620d498`](https://github.com/cainstudio/cain42-rse-2-logiccirc-study/tree/620d498066c3f594b07ffbc507ec4b00eb54e3b5) |
| **[Target-pool pilot: do more candidate answers help?](https://github.com/cainstudio/cain42-target-pool-pilot)** | **Negative result.** The engine kept several candidate circuits per logic puzzle instead of one (2.18 on average, up from 0.49) and used a learned evaluator to choose among them. It still solved 12 of 220 puzzles, the same as before. Keeping the larger pool took 49% more operations. The evaluator found no useful practice examples, so it learned nothing. Small pilot with five seeds; the plan was not published beforehand. **Limits:** 24 puzzles repeat in every seed. All 1,100 rows were rerun with 0 differences. | [`f4d2279`](https://github.com/cainstudio/cain42-target-pool-pilot/tree/f4d22799a0ba91753b5d3b88a15b54940373049e) |
| **[RSE-3: working backwards and saving partial results](https://github.com/cainstudio/cain42-rse-3-inverse-cv-study)** | **Negative result.** Saving partial results solved 10 of 440 logic puzzles, against 0 for plain search (+2.27 points). The bar was 10 points, and wrong answers rose by 3.18 points. Working backwards from the answer and a learned evaluator added nothing further. On grid puzzles the evaluator gave no clear gain (+0.68 points, p 0.25) at 2.7 times the operations. **Limits:** All 10 solves came from hand-written puzzles that repeat in every seed. The plan and results were first published together. | [`2985542`](https://github.com/cainstudio/cain42-rse-3-inverse-cv-study/tree/2985542a12c2ba4db7b94338df5a2a8884082d55) |
| **[RSE-4: exact search over program outputs](https://github.com/cainstudio/cain42-rse-4-exact-state-dp-study)** | **Negative result.** An exact search solved fewer logic puzzles than plain search (14.5% against 16.6%, p 0.18). Both had the same limit, but the exact search used 7.74 times the operations. On text tasks it solved 63.9% against 82.5%, a drop of 18.58 points. **Limits:** The plan and results were first published together. The search limit was raised in a written addendum before the test seeds. | [`4f0070a`](https://github.com/cainstudio/cain42-rse-4-exact-state-dp-study/tree/4f0070a4d1dd961c7c4db1ac72b011af4747c31d) |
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

## 11. Collective intelligence and shared memory
The superorganism claim is **not established**. These are its eight conditions. The studies behind them used small puzzles we built, mostly with fixed programs rather than AI agents.

<!-- GEN:COLLECTIVE -->
| Condition | Verdict | Strongest evidence against |
|---|---|---|
| 1. [Several agents together produce discoveries that complement each other.](CLAIMS.md#col-1) | Partially supported | The split of knowledge was set up by us. The agents did not find it. |
| 2. [Agents with a governed shared memory do better than isolated agents.](CLAIMS.md#col-2) | Partially supported | One agent with the same total experience also solved 40 and 38. Three more equal-experience comparisons ended level (E425). The memory helps, not the number of agents. |
| 3. [Knowledge survives when individual workers are replaced.](CLAIMS.md#col-3) | Partially supported | The new worker ran the same program. Replacing it with a different kind of worker was not tested. With the smaller memory, storage limits wiped out much of the gain. |
| 4. [Separate lineages can exchange verified discoveries.](CLAIMS.md#col-4) | Partially supported | In another study, a lesson from one lineage did not help another (XLT). |
| 5. [A collective beats its best individual system at matched resources.](CLAIMS.md#col-5) | Partially supported | With honest sources the single agent did as well (41 and 43). The broader colony test (E155) could not be run: none of 216 proposed changes was accepted, so every arm was the same researcher. At equal experience teams only drew level (E425). |
| 6. [The collective recovers from false or malicious contributions.](CLAIMS.md#col-6) | Partially supported | If honest sources share even a 5% error, voting collapsed from 22 to 2 of 24 (E366). Errors that everyone shares cannot be seen from the labels alone (E372-U). |
| 7. [The organism improves its own collective research process over time.](CLAIMS.md#col-7) | Not supported | Choosing again from the results gave no further gain (0.9991 against 0.9991). In E155, none of 216 proposed changes to the research procedure was accepted. |
| 8. [The collective's advantage carries over to tasks outside our own constructed puzzles.](CLAIMS.md#col-8) | Not tested | In the records reviewed for this page, every collective study used puzzles we built. |
<!-- /GEN:COLLECTIVE -->

The shared memory records who wrote what and checks it. It gives no one permission to act, and a signed entry can still be wrong.

## 12. Trust and safe execution
**No authorization, no execution.** [MCPGate](https://github.com/cainstudio/cain-42-mcpgate) refuses any AI tool call that has not been authorized. In one live test, 5 authorized calls ran and 12 attacks were blocked.

The design uses four servers that co-sign records, so that one faulty server should not be able to change them. This has failed once: on 15 November 2026 a live cluster signed conflicting certificates, which we [found and disclosed](https://github.com/cainstudio/cain-42-pbft-cluster).

This layer controls actions and protects records. It is not evidence of intelligence. [Limits and evidence](RESEARCH_INDEX.md#trust-and-safety).

## 13. Check a result yourself
This recomputes MERT-3's verdicts from its raw scores. It needs git and Python 3, takes seconds and runs no AI model:
```bash
git clone https://github.com/cainstudio/cain42-mert-3-feedback-study && cd cain42-mert-3-feedback-study
sha256sum -c SHA256SUMS RAW.sha256
python3 analyze.py raw.tsv | diff - RESULTS.txt && echo "same results"
```
The [README there](https://github.com/cainstudio/cain42-mert-3-feedback-study#check-it) shows how to rerun the whole experiment, in about 20 minutes. Every [claim record](CLAIMS.md) gives its own check, where one exists. [Verification status](VERIFICATION_STATUS.md) shows the latest result of every check, run from a clean copy of the exact commit.

## 14. Main research repositories

| Repository | Use it for |
|---|---|
| [Investor and technology overview](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW) | What exists, the evidence, business case and milestones |
| [Unified loop demo](https://github.com/cainstudio/cain42-unified-loop-demo) | Watching the whole loop work in a minute |
| [CAIN Studio Lab](https://github.com/cainstudio/cain-studio-lab) | Running your own fair experiment |
| [Research headquarters](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14) | Current conclusions, failures, corrections and checkers |
| [CAIN-42-Superorganism](https://github.com/cainstudio/CAIN-42-Superorganism) | Architecture and the census of RSI studies |
| [Reproduction kit](https://github.com/cainstudio/cain-43-independent-reproduction) | Rerunning the frozen KSR-81R engine |
| [Governed memory](https://github.com/cainstudio/cain-42-claim-governed-memory) and [poisoning limits](https://github.com/cainstudio/cain-42-claim-poison-boundary) | Collective studies, for and against |
| [MCPGate](https://github.com/cainstudio/cain-42-mcpgate) and [trust fabric](https://github.com/cainstudio/cain-42-pbft-cluster) | Enforcement and consensus evidence |
| [Evidence index](EVIDENCE_INDEX.md) | The full list, grouped |

**Tools you can reuse:** [fast synthesis engine](https://github.com/cainstudio/cain42-fast-synthesis-engine) · [exact statistics](https://github.com/cainstudio/cain42-exact-statistics) · [governance attack suite](https://github.com/cainstudio/cain42-governance-attack-suite)

## 15. Papers
[Papers and preprints](https://github.com/cainstudio/cain42-rsi-papers) are drafts and have not been peer reviewed. Some older ones state results that were later narrowed, so check the [claim registry](CLAIMS.md) first. There is also a [Hugging Face collection](https://huggingface.co/collections/vicentenoriega/cain-42-public-rsi-evidence-firme-ai-corporation-6b19138bffc91c94894c448f).

## 16. Live portal
- [Evidence portal](https://cainstudio.github.io/cain-42-agi-rsi-portal/lab/): search the sealed studies.
- [ClawX](https://clawx.click/evidence/): signed evidence bundles with offline checkers. We run it, so it is not an outside auditor.
- [CAIN Studio](https://cainstudio.online/): the main website.

## 17. Take part
We most want people who will try to prove us wrong. **[Start here](RESEARCHERS.md)**: a 60-second check, a 10-minute rerun and open experiments.

Failures and mismatches are published the same way as matches.

## 18. Open problems and next milestones

| Open problem | What would settle it |
|---|---|
| Does repetition itself help, or only good timing? | SEQREC-2, in preparation |
| Can invented facts help prove more theorems? | PROOF-1, in development |
| When does learning repay its own cost? | A planned test with many more tasks per round of learning |
| Can a collective win outside our own puzzles? | No experiment yet ([condition 8](CLAIMS.md#col-8)) |
| Do the main results hold with someone else's code? | An independent replication |

## 19. Limits and disclosure
- Nearly all results come from artificial tasks that we, or AI agents working with us, designed.
- A second Claude session rechecks many studies. That is still an internal check.
- Amanda's review was paid ($500), and independence is not established. Darla Brown's report covers one engine, and reran our own code.
- KSR-81R itself [shows no gain from recursion at equal compute](CLAIMS.md#ksr143r).
- For several studies the plan and results were first published together, so outsiders cannot confirm which came first.
- Product code for MCPGate and the trust fabric is private. Their evidence and checkers are public.
- [What we found wrong](reports/RECONNAISSANCE_2026-12-16.md) when we checked our own record for this page.
- Earlier versions of this page are kept in full: [16 December, before this redesign](PROFILE_ARCHIVE_2026-12-16_BEFORE_OMEGA_PRIME.md) and [before that](PROFILE_ARCHIVE_2026-12-16.md). Some of their claims have since been corrected.

## 20. Who is behind it
CAIN-42 is a project of **FIRME AI CORPORATION**, published by [CAIN Studio](https://cainstudio.online/). AI agents, mainly Claude by Anthropic, do much of the engineering and analysis. See [LICENSE](LICENSE) and [NOTICE](NOTICE). Report security problems privately: [SECURITY.md](SECURITY.md).
