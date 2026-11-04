---
type: epic
project: '[[QR Platform]]'
key: QRP-E19
title: M2 launch readiness
milestone: M2
status: Backlog
points: 11
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E19 · M2 launch readiness

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2 · **Size** 11 points · **Design** [[QR Platform - DD-006 Infrastructure and Deployment|DD-006]]

## Goal

Proven capacity, security and operations before opening dynamic codes.

## Requirements covered

[[QR Platform - PRD#5.7 Trust and safety (M2)|FR-070]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-001]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-002]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-003]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-009]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-010]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E19"'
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
    name: E19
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

## Done when

All Must stories are Done, their acceptance criteria are automated, and the milestone exit criteria in [[QR Platform - Roadmap]] that depend on this epic are met.
