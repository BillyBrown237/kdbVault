---
type: epic
project: '[[QR Platform]]'
key: QRP-E02
title: Frontend foundation
milestone: M0
status: Backlog
points: 7
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E02 · Frontend foundation

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M0 · **Size** 7 points · **Design** [[QR Platform - DD-003 Web Client and QR Engine|DD-003]]

## Goal

An empty but production-shaped frontend: workspace, design system, localization.

## Requirements covered

[[QR Platform - PRD#5.1 Public tools (M1)|FR-012]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-007]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-008]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E02"'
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
    name: E02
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
