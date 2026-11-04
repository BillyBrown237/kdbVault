---
type: epic
project: '[[QR Platform]]'
key: QRP-E10
title: Sustainability and legal
milestone: M1
status: Backlog
points: 5
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E10 · Sustainability and legal

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1 · **Size** 5 points · **Design** [[QR Platform - DD-001 System Architecture|DD-001]]

## Goal

Support, costs and legal pages live from the first release.

## Requirements covered

[[QR Platform - PRD#5.1 Public tools (M1)|FR-013]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-014]] · [[QR Platform - PRD#5.1 Public tools (M1)|FR-015]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-011]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E10"'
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
    name: E10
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
