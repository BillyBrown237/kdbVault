---
type: epic
project: '[[Orbit]]'
key: ORB-E04
title: Sessions
milestone: M1
status: Backlog
created: 2026-11-14
tags:
- orbit
- epic
---

# ORB-E04 · Sessions

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

Aniki clears a window by saving it as a session and gets it back later.

## Requirements covered

FR-013, FR-014 ([[Orbit - PRD]])

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Orbit/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E04"'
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
    name: E04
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
