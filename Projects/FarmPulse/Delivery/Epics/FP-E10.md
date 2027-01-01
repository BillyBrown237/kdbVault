---
type: epic
project: '[[FarmPulse]]'
key: FP-E10
title: Farmer pilot
milestone: M1
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E10 · Farmer pilot

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

Real farmers use the app through a full broiler batch and the rules are proven or corrected.

## Requirements covered

FR-018, FR-035, FR-036, FR-044, NFR-001, NFR-002, NFR-003, NFR-005, NFR-008, NFR-009, NFR-018, NFR-025 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E10"'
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
    name: E10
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

- [ ] Every Must story of this epic is Done (4 of 4 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M1 that link to this epic's stories are met: [[FarmPulse - Roadmap#M1 · Broilers|Roadmap, M1]]
