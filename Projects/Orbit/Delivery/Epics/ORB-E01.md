---
type: epic
project: '[[Orbit]]'
key: ORB-E01
title: Foundations
milestone: M1
status: Backlog
created: 2026-11-14
tags:
- orbit
- epic
---

# ORB-E01 · Foundations

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

The extension exists, loads in Chrome, opens on a new tab, and stores data in a migrated local database whose model was chosen in a spike.

## Requirements covered

FR-001, FR-002, FR-003, NFR-004, NFR-005, NFR-006 ([[Orbit - PRD]])

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Orbit/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E01"'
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
    name: E01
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
