---
type: epic
project: '[[QR Platform]]'
key: QRP-E07
title: Generator experience
milestone: M1
status: Backlog
points: 28
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E07 · Generator experience

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1 · **Size** 28 points · **Design** [[QR Platform - DD-003 Web Client and QR Engine|DD-003]]

## Goal

Anyone can make a good-looking code that scans, on a phone, in under a minute.

## Requirements covered

[[QR Platform - PRD#5.1 Public tools (M1)|FR-001]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-003]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-004]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-005]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-006]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-007]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-008]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-004]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-012]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E07"'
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
    name: E07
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
