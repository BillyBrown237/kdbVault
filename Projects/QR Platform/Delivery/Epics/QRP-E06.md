---
type: epic
project: '[[QR Platform]]'
key: QRP-E06
title: QR engine
milestone: M1
status: Backlog
points: 21
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E06 · QR engine

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1 · **Size** 21 points · **Design** [[QR Platform - DD-003 Web Client and QR Engine|DD-003]]

## Goal

A tested package that encodes, renders, checks and decodes codes.

## Requirements covered

[[QR Platform - PRD#5.1 Public tools (M1)|FR-001]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-002]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-003]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-004]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-007]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-009]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E06"'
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
    name: E06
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
