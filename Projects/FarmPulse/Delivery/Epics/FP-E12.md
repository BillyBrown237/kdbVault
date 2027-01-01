---
type: epic
project: '[[FarmPulse]]'
key: FP-E12
title: Breeding and litters
milestone: M2
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E12 · Breeding and litters

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2

## Goal

A farmer knows when each sow will farrow and which sows earn money.

## Requirements covered

FR-044, FR-052, FR-054, FR-055, FR-056, FR-057 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E12"'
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
    name: E12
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

- [ ] Every Must story of this epic is Done (6 of 7 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M2 that link to this epic's stories are met: [[FarmPulse - Roadmap#M2 · Pigs|Roadmap, M2]]
