---
type: epic
project: '[[QR Platform]]'
key: QRP-E15
title: Scan analytics
milestone: M2
status: Backlog
points: 17
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E15 · Scan analytics

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2 · **Size** 17 points · **Design** [[QR Platform - DD-004 Scan Analytics and Privacy|DD-004]]

## Goal

Owners see how their codes are used; scanners stay anonymous.

## Requirements covered

[[QR Platform - PRD#5.6 Analytics (M2)|FR-060]] · [[QR Platform - PRD#5.6 Analytics (M2)|FR-062]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-006]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E15"'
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
    name: E15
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
