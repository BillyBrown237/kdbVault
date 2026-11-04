---
type: epic
project: '[[QR Platform]]'
key: QRP-E14
title: Redirect service
milestone: M2
status: Backlog
points: 14
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E14 · Redirect service

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2 · **Size** 14 points · **Design** [[QR Platform - DD-002 Redirect Service|DD-002]]

## Goal

Scans resolve fast and keep working through failures.

## Requirements covered

[[QR Platform - PRD#5.4 Dynamic codes (M2)|FR-040]] · [[QR Platform - PRD#5.4 Dynamic codes (M2)|FR-044]] · [[QR Platform - PRD#5.4 Dynamic codes (M2)|FR-045]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-001]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-002]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-003]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E14"'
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
    name: E14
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
