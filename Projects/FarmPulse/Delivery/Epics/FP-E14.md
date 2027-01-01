---
type: epic
project: '[[FarmPulse]]'
key: FP-E14
title: Administration console
milestone: M3
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E14 · Administration console

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M3

## Goal

The platform can be run and farmers helped without opening their private figures.

## Requirements covered

FR-078, FR-079, FR-080, FR-081, FR-121, NFR-012, NFR-013, NFR-023 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E14"'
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
    name: E14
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

- [ ] Every Must story of this epic is Done (5 of 8 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M3 that link to this epic's stories are met: [[FarmPulse - Roadmap#M3 · Farm team and business|Roadmap, M3]]
