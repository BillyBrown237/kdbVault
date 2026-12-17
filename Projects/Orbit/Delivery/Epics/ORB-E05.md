---
type: epic
project: '[[Orbit]]'
key: ORB-E05
title: Backup and import
milestone: M1
status: Backlog
created: 2026-11-14
tags:
- orbit
- epic
---

# ORB-E05 · Backup and import

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

Aniki's data can leave and re-enter Orbit, is backed up without his action, and starts from his existing Chrome bookmarks.

## Requirements covered

FR-010, FR-015, FR-016, NFR-001, NFR-002, NFR-003 ([[Orbit - PRD]])

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Orbit/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E05"'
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
    name: E05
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
