---
type: backlog
project: "[[QR Platform]]"
created: 2026-11-04
tags: [qr-platform, backlog]
---
# QR Platform - Backlog

Every feature is its own note in `Features/` (for example [[QR-DYN-004|DYN-004]]), with acceptance criteria, dependencies and what it unlocks. IDs follow the spec's registry format: domain code plus number ([[QR Platform v1 - Specification#6. Feature registry|Spec §6]]). These tables are built live from those notes: change Status, Phase or any column here or in the feature note and every view updates. To move a feature to another phase, change its `phase`; to reorder within a phase, change its `order`. Back to [[QR Platform]] · [[QR Platform v1 - Technical Architecture Specification]].

Status: ⚪ Planned · 🔵 In progress · ✅ Shipped · ⛔ Dropped. A feature is Shipped only when its acceptance criteria pass, it has tests and it's documented ([[QR Platform v1 - Specification#15. Quality|Spec §15]]).

## In progress

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Features")
    - type == "feature"
    - 'status == "In progress"'
formulas:
  ID: 'file.asLink(id)'
  Badge: 'if(status == "Shipped", "✅ Shipped", if(status == "In progress", "🔵 In progress", if(status == "Dropped", "⛔ Dropped", "⚪ Planned")))'
properties:
  formula.ID:
    displayName: ID
  formula.Badge:
    displayName: Status
  feature:
    displayName: Feature
  summary:
    displayName: What it does
  area:
    displayName: Area
  effort:
    displayName: Effort
  impact:
    displayName: Impact
  depends_on:
    displayName: Depends on
  flags:
    displayName: Flags
  status:
    displayName: Set status
views:
  - type: table
    name: In progress
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - area
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## P0 Foundations

Three repositories, three stacks, backups and monitoring. Nothing user-facing yet, but everything after depends on it.

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Features")
    - type == "feature"
    - 'phase == "P0"'
formulas:
  ID: 'file.asLink(id)'
  Badge: 'if(status == "Shipped", "✅ Shipped", if(status == "In progress", "🔵 In progress", if(status == "Dropped", "⛔ Dropped", "⚪ Planned")))'
properties:
  formula.ID:
    displayName: ID
  formula.Badge:
    displayName: Status
  feature:
    displayName: Feature
  summary:
    displayName: What it does
  area:
    displayName: Area
  effort:
    displayName: Effort
  impact:
    displayName: Impact
  depends_on:
    displayName: Depends on
  flags:
    displayName: Flags
  status:
    displayName: Set status
views:
  - type: table
    name: P0
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - area
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## P1 Public tools · first public release

Useful without an account: generate, design, download and scan, in English and French, with the Support and costs pages live from day one.

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Features")
    - type == "feature"
    - 'phase == "P1"'
formulas:
  ID: 'file.asLink(id)'
  Badge: 'if(status == "Shipped", "✅ Shipped", if(status == "In progress", "🔵 In progress", if(status == "Dropped", "⛔ Dropped", "⚪ Planned")))'
properties:
  formula.ID:
    displayName: ID
  formula.Badge:
    displayName: Status
  feature:
    displayName: Feature
  summary:
    displayName: What it does
  area:
    displayName: Area
  effort:
    displayName: Effort
  impact:
    displayName: Impact
  depends_on:
    displayName: Depends on
  flags:
    displayName: Flags
  status:
    displayName: Set status
views:
  - type: table
    name: P1
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - area
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## P2 Accounts, dynamic QR and link-in-bio

The release that fixes the original frustration: a free dynamic code and link-in-bio page that never stop working, with abuse protection shipping alongside.

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Features")
    - type == "feature"
    - 'phase == "P2"'
formulas:
  ID: 'file.asLink(id)'
  Badge: 'if(status == "Shipped", "✅ Shipped", if(status == "In progress", "🔵 In progress", if(status == "Dropped", "⛔ Dropped", "⚪ Planned")))'
properties:
  formula.ID:
    displayName: ID
  formula.Badge:
    displayName: Status
  feature:
    displayName: Feature
  summary:
    displayName: What it does
  area:
    displayName: Area
  effort:
    displayName: Effort
  impact:
    displayName: Impact
  depends_on:
    displayName: Depends on
  flags:
    displayName: Flags
  status:
    displayName: Set status
views:
  - type: table
    name: P2
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - area
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## Later phases

P3 to P8 features will be added from [[QR Platform v1 - Feature Catalog]] once P2 is under way.

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Features")
    - type == "feature"
    - 'phase != "P0"'
    - 'phase != "P1"'
    - 'phase != "P2"'
formulas:
  ID: 'file.asLink(id)'
  Badge: 'if(status == "Shipped", "✅ Shipped", if(status == "In progress", "🔵 In progress", if(status == "Dropped", "⛔ Dropped", "⚪ Planned")))'
properties:
  formula.ID:
    displayName: ID
  formula.Badge:
    displayName: Status
  feature:
    displayName: Feature
  summary:
    displayName: What it does
  area:
    displayName: Area
  effort:
    displayName: Effort
  impact:
    displayName: Impact
  depends_on:
    displayName: Depends on
  flags:
    displayName: Flags
  status:
    displayName: Set status
views:
  - type: table
    name: Later
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - area
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## Critical path to P2

```mermaid
flowchart LR
  FND1[FND-001 Backend repo] --> FND4[FND-004 Schemas]
  FND4 --> DYN3[DYN-003 Short IDs]
  DYN3 --> DYN4[DYN-004 Redirect]
  FND4 --> ACC1[ACC-001 Accounts]
  ACC1 --> ACC4[ACC-004 Workspaces]
  ACC4 --> DYN1[DYN-001 Library]
  DYN1 --> DYN2[DYN-002 Dynamic codes]
  DYN3 --> DYN2
  DYN2 --> SEC1[SEC-001 URL checks]
  DYN4 --> ANA1[ANA-001 Scan pipeline]
  ACC4 --> PAGE1[PAGE-001 Link-in-bio]
  PAGE1 --> PAGE2[PAGE-002 Page renderer]
  DYN4 --> PAGE2
```
