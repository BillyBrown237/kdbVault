---
type: backlog
project: "[[Anti-Theft App]]"
created: 2026-10-29
tags: [anti-theft, backlog]
---
# Anti-Theft App - Backlog

Every feature is its own note in `Features/` (for example [[AT-D1|D1]]), with its dependencies and what it unlocks. These tables are built live from those notes: change Status, Phase or any column in the table or in the feature note, and every view updates. To move a feature to another phase, change its `phase`; to reorder within a phase, change its `order`. Back to [[Anti-Theft App]] · [[Anti-Theft App - Research]].

Status: ⚪ Planned · 🔵 In progress · ✅ Shipped · ⛔ Dropped. Change it in the **Set status** column (Obsidian suggests the existing values as you type) or in the feature note.

## In progress

```base
filters:
  and:
    - file.inFolder("Projects/Anti-Theft App/Features")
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
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## P1a Launch · Jan to Apr 2027

The first Play Store release: catch a failed unlock, photograph it, and get the evidence off the phone reliably. Nothing else.

```base
filters:
  and:
    - file.inFolder("Projects/Anti-Theft App/Features")
    - type == "feature"
    - 'phase == "P1a"'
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
    name: P1a
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## P1b Polish · May to Jun 2027

The first few updates: trust, onboarding and the feedback loop, shipped one per release.

```base
filters:
  and:
    - file.inFolder("Projects/Anti-Theft App/Features")
    - type == "feature"
    - 'phase == "P1b"'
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
    name: P1b
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## P2 Retention · Jul to Dec 2027

The biggest phase and the one most likely to spill into 2028: rows are in priority order, so work top-down. The web dashboard (A9) unlocks most remote features.

```base
filters:
  and:
    - file.inFolder("Projects/Anti-Theft App/Features")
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
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## P3 Stand out · 2028

What competitors don't do well: owner face recognition, snatch detection, and Mobile Money protection and payments.

```base
filters:
  and:
    - file.inFolder("Projects/Anti-Theft App/Features")
    - type == "feature"
    - 'phase == "P3"'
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
    name: P3
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## P4 Ecosystem · 2029 to 2030

One install becomes many: families, businesses, a stolen-phone registry and wearables.

```base
filters:
  and:
    - file.inFolder("Projects/Anti-Theft App/Features")
    - type == "feature"
    - 'phase == "P4"'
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
    name: P4
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## P5 Moonshots · 2030+

Research-heavy or policy-sensitive ideas; some may need a sideload build or partners.

```base
filters:
  and:
    - file.inFolder("Projects/Anti-Theft App/Features")
    - type == "feature"
    - 'phase == "P5"'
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
    name: P5
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - effort
      - impact
      - depends_on
      - flags
      - status
    sort:
      - property: order
        direction: ASC
```

## Status board

All features grouped by status, in priority order.

```base
filters:
  and:
    - file.inFolder("Projects/Anti-Theft App/Features")
    - type == "feature"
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
    name: By status
    order:
      - formula.ID
      - formula.Badge
      - feature
      - summary
      - effort
      - impact
      - depends_on
      - flags
      - status
    groupBy:
      property: status
      direction: ASC
    groupOrder:
      - In progress
      - Planned
      - Shipped
      - Dropped
    sort:
      - property: order
        direction: ASC
```
