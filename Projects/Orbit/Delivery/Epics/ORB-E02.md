---
type: epic
project: '[[Orbit]]'
key: ORB-E02
title: Spaces, collections and bookmarks
milestone: M1
status: Backlog
created: 2026-11-14
tags:
- orbit
- epic
---

# ORB-E02 · Spaces, collections and bookmarks

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

Aniki organizes bookmarks in spaces and collections and sees them on every new tab.

## Requirements covered

FR-004, FR-005, FR-006, FR-007, FR-017, NFR-001, NFR-007 ([[Orbit - PRD]])

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Orbit/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E02"'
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
    name: E02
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
