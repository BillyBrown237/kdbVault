---
type: epic
project: '[[FarmPulse]]'
key: FP-E18
title: Basic phones, market and advice
milestone: M4
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E18 · Basic phones, market and advice

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M4

## Goal

Farmers without a smartphone can take part, and everyone gets prices, buyers and advice.

## Requirements covered

FR-050, FR-086, FR-087, FR-089, FR-090, FR-091, FR-118, FR-121 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E18"'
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
    name: E18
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

- [ ] Every Must story of this epic is Done (1 of 7 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M4 that link to this epic's stories are met: [[FarmPulse - Roadmap#M4 · Cooperatives and channels|Roadmap, M4]]
