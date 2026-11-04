---
type: backlog
project: "[[QR Platform]]"
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, backlog]
---
# QR Platform - Backlog

| | |
| --- | --- |
| **Owner** | Aniki |
| **Structure** | Milestone → epic (`Delivery/Epics`) → story (`Delivery/Stories`) |
| **Plan** | [[QR Platform - Roadmap]] |
| **Rules** | Stories enter *Ready* only when they meet the [[QR Platform - Engineering Standards#5. Definition of Ready (story)\|Definition of Ready]]; *Done* means the [[QR Platform - Engineering Standards#6. Definition of Done\|Definition of Done]] |

Every table below is a live view over the story notes: change a status here or in the story and everything updates. Points use the Fibonacci scale (1, 2, 3, 5, 8, 13); a story above 8 is split before it becomes Ready.

Status: ⚪ Backlog · 🟢 Ready · 🔵 In progress · 🟣 In review · ✅ Done · ⛔ Dropped.

## Now

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - or:
        - status == "Ready"
        - status == "In progress"
        - status == "In review"

formulas:
  Key: 'file.asLink(key)'
  Badge: 'if(status == "Done", "✅ Done", if(status == "In progress", "🔵 In progress", if(status == "In review", "🟣 In review", if(status == "Ready", "🟢 Ready", if(status == "Dropped", "⛔ Dropped", "⚪ Backlog")))))'
properties:
  formula.Key:
    displayName: Key
  formula.Badge:
    displayName: Status
  title:
    displayName: Story
  priority:
    displayName: Priority
  points:
    displayName: Points
  requirements:
    displayName: Requirements
  depends_on:
    displayName: Depends on
  story_type:
    displayName: Type
  status:
    displayName: Set status
views:
  - type: table
    name: Now
    order:
      - formula.Key
      - formula.Badge
      - title
      - priority
      - points
      - requirements
      - depends_on
      - story_type
      - status
    sort:
      - property: key
        direction: ASC
```

## M0

Foundations: repositories, stacks, pipelines, backups, monitoring. Epics: [[QRP-E01|E01 Backend foundation]] · [[QRP-E02|E02 Frontend foundation]] · [[QRP-E03|E03 Edge and server]] · [[QRP-E04|E04 Delivery pipelines]] · [[QRP-E05|E05 Backups and observability]]

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'milestone == "M0"'
formulas:
  Key: 'file.asLink(key)'
  Badge: 'if(status == "Done", "✅ Done", if(status == "In progress", "🔵 In progress", if(status == "In review", "🟣 In review", if(status == "Ready", "🟢 Ready", if(status == "Dropped", "⛔ Dropped", "⚪ Backlog")))))'
properties:
  formula.Key:
    displayName: Key
  formula.Badge:
    displayName: Status
  title:
    displayName: Story
  epic:
    displayName: Epic
  priority:
    displayName: Priority
  points:
    displayName: Points
  depends_on:
    displayName: Depends on
  status:
    displayName: Set status
views:
  - type: table
    name: M0
    order:
      - formula.Key
      - formula.Badge
      - title
      - epic
      - priority
      - points
      - depends_on
      - status
    sort:
      - property: key
        direction: ASC
```

## M1

Public tools: generator, scanner, website, support and legal pages. No account needed. Epics: [[QRP-E06|E06 QR engine]] · [[QRP-E07|E07 Generator experience]] · [[QRP-E08|E08 Scanner]] · [[QRP-E09|E09 Public website and SEO]] · [[QRP-E10|E10 Sustainability and legal]]

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'milestone == "M1"'
formulas:
  Key: 'file.asLink(key)'
  Badge: 'if(status == "Done", "✅ Done", if(status == "In progress", "🔵 In progress", if(status == "In review", "🟣 In review", if(status == "Ready", "🟢 Ready", if(status == "Dropped", "⛔ Dropped", "⚪ Backlog")))))'
properties:
  formula.Key:
    displayName: Key
  formula.Badge:
    displayName: Status
  title:
    displayName: Story
  epic:
    displayName: Epic
  priority:
    displayName: Priority
  points:
    displayName: Points
  depends_on:
    displayName: Depends on
  status:
    displayName: Set status
views:
  - type: table
    name: M1
    order:
      - formula.Key
      - formula.Badge
      - title
      - epic
      - priority
      - points
      - depends_on
      - status
    sort:
      - property: key
        direction: ASC
```

## M2

Accounts, dynamic codes, link-in-bio pages, analytics, trust and safety, data rights. Epics: [[QRP-E11|E11 Identity and workspaces]] · [[QRP-E12|E12 Code library]] · [[QRP-E13|E13 Dynamic codes and routing]] · [[QRP-E14|E14 Redirect service]] · [[QRP-E15|E15 Scan analytics]] · [[QRP-E16|E16 Link-in-bio pages]] · [[QRP-E17|E17 Trust and safety]] · [[QRP-E18|E18 Data rights]] · [[QRP-E19|E19 M2 launch readiness]]

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'milestone == "M2"'
formulas:
  Key: 'file.asLink(key)'
  Badge: 'if(status == "Done", "✅ Done", if(status == "In progress", "🔵 In progress", if(status == "In review", "🟣 In review", if(status == "Ready", "🟢 Ready", if(status == "Dropped", "⛔ Dropped", "⚪ Backlog")))))'
properties:
  formula.Key:
    displayName: Key
  formula.Badge:
    displayName: Status
  title:
    displayName: Story
  epic:
    displayName: Epic
  priority:
    displayName: Priority
  points:
    displayName: Points
  depends_on:
    displayName: Depends on
  status:
    displayName: Set status
views:
  - type: table
    name: M2
    order:
      - formula.Key
      - formula.Badge
      - title
      - epic
      - priority
      - points
      - depends_on
      - status
    sort:
      - property: key
        direction: ASC
```

## Traceability

Every PRD requirement maps to at least one story. Sorted by requirement so gaps are easy to spot; the matrix is regenerated and checked by script when stories change.

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"

formulas:
  Key: 'file.asLink(key)'
  Badge: 'if(status == "Done", "✅ Done", if(status == "In progress", "🔵 In progress", if(status == "In review", "🟣 In review", if(status == "Ready", "🟢 Ready", if(status == "Dropped", "⛔ Dropped", "⚪ Backlog")))))'
properties:
  formula.Key:
    displayName: Key
  title:
    displayName: Story
  requirements:
    displayName: Requirements
  milestone:
    displayName: Milestone
  status:
    displayName: Set status
views:
  - type: table
    name: Traceability
    order:
      - formula.Key
      - title
      - requirements
      - milestone
      - status
    sort:
      - property: requirements
        direction: ASC
```
