---
type: epic
project: '[[Orbit]]'
key: ORB-E07
title: Dashboard and organisation
milestone: M2
status: Backlog
created: 2026-11-16
tags:
- orbit
- epic
---

# ORB-E07 · Dashboard and organisation

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2

## Goal

Aniki finds and arranges everything from a sidebar and a column dashboard, with icons, colours, tab groups and shareable collections.

## Requirements covered

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Orbit/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E07"'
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
    name: E07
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
