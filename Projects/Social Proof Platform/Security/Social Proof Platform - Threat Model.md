---
type: threat-model
project: "[[Social Proof Platform]]"
status: draft
version: 0.1
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [social-proof-platform, threat-model]
---
# Social Proof Platform - Threat Model

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Method** | Data-flow diagram, trust boundaries, STRIDE per element, likelihood × impact |
| **Scope** |  |

## 1. Assets

| Asset | Why it matters |
| --- | --- |
| A1 | |

## 2. Actors

| Actor | Capability | Motivation |
| --- | --- | --- |
| | | |

## 3. Data flow and trust boundaries

```mermaid
flowchart LR
  subgraph TB0[Internet - untrusted]
    U[User]
  end
  subgraph TB1[Our system]
    S[Service]
  end
  U --> S
```

## 4. STRIDE analysis

| # | Element | Threat (STRIDE) | L | I | Mitigations | Residual |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | | | | | | |

## 5. Security requirements
- 

## 6. Accepted risks

| Risk | Why accepted | Revisit |
| --- | --- | --- |
| | | |

## 7. Review log

| Date | Scope | Outcome |
| --- | --- | --- |
| 2026-11-04 | Initial model | Draft |
