---
type: epic
project: '[[FarmPulse]]'
key: FP-E11
title: Pig records
milestone: M2
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E11 · Pig records

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2

## Goal

A farmer follows fattening pigs as a batch and breeding pigs one by one.

## Requirements covered

FR-052, FR-053, FR-056, FR-058 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E11"'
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
    name: E11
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

- [ ] Every Must story of this epic is Done (4 of 6 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M2 that link to this epic's stories are met: [[FarmPulse - Roadmap#M2 · Pigs|Roadmap, M2]]
