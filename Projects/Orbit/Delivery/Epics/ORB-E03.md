---
type: epic
project: '[[Orbit]]'
key: ORB-E03
title: Save and find
milestone: M1
status: Backlog
created: 2026-11-14
tags:
- orbit
- epic
---

# ORB-E03 · Save and find

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

Aniki saves the page he is on in two clicks or one shortcut, and finds any saved item or open tab from one search box.

## Requirements covered

FR-011, FR-012, NFR-007 ([[Orbit - PRD]])

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Orbit/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E03"'
formulas:
  Key: 'file.asLink(key)'
properties:
  formula.Key:
    displayName: Key
  title:
    displayName: Story
  priority:
    displayName: Priority
  points:
    displayName: Points
  status:
    displayName: Status
views:
  - type: table
    name: E03
    order:
      - formula.Key
      - title
      - priority
      - points
      - status
    sort:
      - property: key
        direction: ASC
```

## Done when

All Must stories are Done and the milestone exit criteria that depend on this epic are met.
