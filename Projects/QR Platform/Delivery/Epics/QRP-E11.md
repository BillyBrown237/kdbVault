---
type: epic
project: '[[QR Platform]]'
key: QRP-E11
title: Identity and workspaces
milestone: M2
status: Backlog
points: 25
created: 2026-11-04
tags:
- qr-platform
- epic
---

# QRP-E11 · Identity and workspaces

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2 · **Size** 25 points · **Design** [[QR Platform - DD-005 Identity and Access|DD-005]]

## Goal

Secure accounts with isolated workspaces.

## Requirements covered

[[QR Platform - PRD#5.2 Accounts and workspaces (M2)|FR-020]] · [[QR Platform - PRD#5.2 Accounts and workspaces (M2)|FR-021]] · [[QR Platform - PRD#5.2 Accounts and workspaces (M2)|FR-022]] · [[QR Platform - PRD#5.2 Accounts and workspaces (M2)|FR-023]] · [[QR Platform - PRD#5.3 Code library (M2)|FR-030]] · [[QR Platform - PRD#6. Non-functional requirements|NFR-009]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/QR Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E11"'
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
    name: E11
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
