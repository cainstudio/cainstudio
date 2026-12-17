# CAIN-42: identity and architecture

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## In one paragraph
CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION: an evidence-producing platform for building, evaluating, and advancing general intelligence and recursive self-improvement. It is pursuing AGI and has not achieved it. Its engines search for programs, learn from what they find and pass it on. Its long-term goal is a "superorganism": many engines that share checked discoveries and improve together. The goal has not been reached.

## Words we use carefully

| Word | What we mean | What we do not mean |
|---|---|---|
| **Superorganism** | The goal, tested through [eight conditions](../README.md#11-collective-intelligence-and-shared-memory) | Several agents sharing a memory |
| **Recursive self-improvement** | An improved version makes the next improvement better, at equal compute | Any system that learns |
| **Supported** | The exact sentence passed its test, in the setting tested | Proven, or true everywhere |
| **Internal** | Checked by us, including by a second AI session | Independently confirmed |
| **External reproduction** | An outside person reran our code | A replication with new code or data |
| **Signed or sealed** | We can show who published a file and that it has not changed | The claim in the file is true |

## The five layers

| Layer | Job | It is not |
|---|---|---|
| **A. Research organism** | Chooses questions, writes plans, sets pass marks | Automatic: people and AI agents do most of it |
| **B. Intelligence and discovery engine** | Searches for programs, learns, invents reusable parts | One always-on mind; each study is its own program |
| **C. Collective organism** | Lets engines share and inherit checked finds | An established superorganism |
| **D. Trust and execution fabric** | Designed to permit or block actions and co-sign records | Evidence of intelligence or truth |
| **E. Scientific memory and evidence** | Keeps plans, data, failures and corrections | A list of successes only |

## Diagrams

### Discovery loop
```mermaid
flowchart LR
  A[Problem] --> B[Hypothesis] --> C[Search] --> D[Find]
  D --> E[Test at equal compute] --> F[Keep or reject] --> G[Inherit]
  G -.->|next generation| A
```
People and AI agents carry out much of this loop today.

### Self-improvement across generations
```mermaid
flowchart LR
  G0[Starting engine] -->|finds| G1[Generation 1] -->|finds| G2[Generation 2] -->|finds| G3[Generation 3]
  G3 -.->|no measurable gain in V12| G8[Generation 8]
  G0 -->|same compute, direct search| X[Rival: solved more in V12]
```

### Shared memory and exchange
```mermaid
flowchart TB
  L1[Lineage 1] -->|claims a find| K{Recompute it}
  L2[Lineage 2] -->|claims a find| K
  K -->|matches| M[(Signed shared memory)]
  K -->|does not match| X[Refused]
  M --> L1
  M --> L2
  P[Entry later found false] --> R[Rebuild everything that used it]
  R --> M
```

### Trust fabric (the design)
```mermaid
flowchart LR
  A[AI agent] -->|tool call| G{MCPGate: authorized?}
  G -->|no| B[Blocked, with a signed refusal]
  G -->|yes, once| T[Tool runs]
  S[Four servers co-sign] --> G
  T --> L[Signed record]
```

### Checking a claim
```mermaid
flowchart LR
  P[Published plan] --> R[Raw results] --> C[Our checker] --> I[Second AI session, still internal]
  I --> O[Outside person reruns our code]
  O --> N[Outside person uses new code or data]
```
One engine, KSR-81R, has reached the fifth step. No study has reached the last.
