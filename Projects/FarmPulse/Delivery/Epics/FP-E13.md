---
type: epic
project: '[[FarmPulse]]'
key: FP-E13
title: Farm team and daily work
milestone: M3
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E13 · Farm team and daily work

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M3

## Goal

Family, workers, agents and vets help with the records, each seeing only what they should.

## Requirements covered

FR-005, FR-006, FR-007, FR-008, FR-038, FR-064, FR-065, FR-066, FR-067, FR-115, FR-117, FR-120 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E13"'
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
    name: E13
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

- [ ] Every Must story of this epic is Done (4 of 12 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M3 that link to this epic's stories are met: [[FarmPulse - Roadmap#M3 · Farm team and business|Roadmap, M3]]
