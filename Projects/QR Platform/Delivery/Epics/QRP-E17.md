---
type: epic
project: '[[QR Platform]]'
key: QRP-E17
title: Trust and safety
milestone: M2
status: Backlog
points: 22
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E17 · Trust and safety

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2 · **Size** 22 points · **Design** [[QR Platform - DD-007 Trust and Safety|DD-007]]

## Goal

Abuse is stopped before it endangers the short domain.

## Requirements covered

[[QR Platform - PRD#5.7 Trust and safety (M2)|FR-070]] · [[QR Platform - PRD#5.7 Trust and safety (M2)|FR-071]] · [[QR Platform - PRD#5.7 Trust and safety (M2)|FR-072]] · [[QR Platform - PRD#5.7 Trust and safety (M2)|FR-073]] · [[QR Platform - PRD#5.7 Trust and safety (M2)|FR-074]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-001]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E17"'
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
    name: E17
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
