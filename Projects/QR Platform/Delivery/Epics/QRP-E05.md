---
type: epic
project: '[[QR Platform]]'
key: QRP-E05
title: Backups and observability
milestone: M0
status: Backlog
points: 10
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E05 · Backups and observability

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M0 · **Size** 10 points · **Design** [[QR Platform - DD-006 Infrastructure and Deployment|DD-006]]

## Goal

We can restore from nothing and we know when something breaks.

## Requirements covered

[[QR Platform - PRD#6. Non-functional requirements|NFR-001]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-002]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-006]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-010]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E05"'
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
    name: E05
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
