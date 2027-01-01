---
type: epic
project: '[[FarmPulse]]'
key: FP-E22
title: Traceability, contracts and partners
milestone: M6
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E22 · Traceability, contracts and partners

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M6

## Goal

A product can be traced and proven, and records open doors to buyers, lenders and insurers.

## Requirements covered

FR-096, FR-097, FR-098, FR-099, FR-100 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E22"'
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
    name: E22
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

- [ ] Every Must story of this epic is Done (3 of 6 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M6 that link to this epic's stories are met: [[FarmPulse - Roadmap#M6 · Large farms and partners|Roadmap, M6]]
