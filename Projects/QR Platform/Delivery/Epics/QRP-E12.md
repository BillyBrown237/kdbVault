---
type: epic
project: '[[QR Platform]]'
key: QRP-E12
title: Code library
milestone: M2
status: Backlog
points: 8
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E12 · Code library

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2 · **Size** 8 points · **Design** [[QR Platform - DD-001 System Architecture|DD-001]]

## Goal

Saved codes, organized and editable.

## Requirements covered

[[QR Platform - PRD#5.3 Code library (M2)|FR-030]] · [[QR Platform - PRD#5.3 Code library (M2)|FR-031]] · [[QR Platform - PRD#5.3 Code library (M2)|FR-032]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E12"'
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
    name: E12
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
