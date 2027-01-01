---
type: epic
project: '[[FarmPulse]]'
key: FP-E05
title: Broiler batches
milestone: M1
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E05 · Broiler batches

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

A farmer follows a batch from arrival to the last bird, with a count that is always right.

## Requirements covered

FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E05"'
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
    name: E05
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

- [ ] Every Must story of this epic is Done (8 of 11 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M1 that link to this epic's stories are met: [[FarmPulse - Roadmap#M1 · Broilers|Roadmap, M1]]
