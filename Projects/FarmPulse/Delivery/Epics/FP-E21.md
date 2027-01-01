---
type: epic
project: '[[FarmPulse]]'
key: FP-E21
title: Large-farm operations
milestone: M6
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E21 · Large-farm operations

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M6

## Goal

Large farms run sites, roles, equipment, water, storage and transport in one place.

## Requirements covered

FR-092, FR-093, FR-094, FR-095, FR-105 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E21"'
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
    name: E21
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
- [ ] The exit criteria of M6 that link to this epic's stories are met: [[FarmPulse - Roadmap#M6 · Large farms and partners|Roadmap, M6]]
