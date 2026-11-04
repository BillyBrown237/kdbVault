---
type: threat-model
project: "[[{{Project}}]]"
status: draft
version: 0.1
owner: {{owner}}
created: {{date}}
updated: {{date}}
tags: [{{tag}}, threat-model]
---
# {{Project}} - Threat Model

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | {{owner}} |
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
| {{date}} | Initial model | Draft |
