---
type: epic
project: '[[FarmPulse]]'
key: FP-E16
title: Inputs, planning and land
milestone: M3
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E16 · Inputs, planning and land

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M3

## Goal

A farmer plans a batch, its budget, its supplies and its land, then compares with what happened.

## Requirements covered

FR-031, FR-068, FR-069, FR-116 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E16"'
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
    name: E16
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
- [ ] The exit criteria of M3 that link to this epic's stories are met: [[FarmPulse - Roadmap#M3 · Farm team and business|Roadmap, M3]]
