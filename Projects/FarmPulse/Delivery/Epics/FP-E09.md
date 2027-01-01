---
type: epic
project: '[[FarmPulse]]'
key: FP-E09
title: Home screen and alerts
milestone: M1
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E09 · Home screen and alerts

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

Opening the app shows what needs doing today.

## Requirements covered

FR-049, FR-050, FR-051, FR-062, FR-114 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E09"'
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
    name: E09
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

- [ ] Every Must story of this epic is Done (2 of 5 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M1 that link to this epic's stories are met: [[FarmPulse - Roadmap#M1 · Broilers|Roadmap, M1]]
