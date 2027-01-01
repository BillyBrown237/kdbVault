---
type: epic
project: '[[FarmPulse]]'
key: FP-E17
title: Cooperatives and data sharing
milestone: M4
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E17 · Cooperatives and data sharing

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M4

## Goal

A cooperative works with its members' consented data, accounts, purchases and sales.

## Requirements covered

FR-084, FR-085, FR-088, FR-119 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E17"'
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
    name: E17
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

- [ ] Every Must story of this epic is Done (4 of 5 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M4 that link to this epic's stories are met: [[FarmPulse - Roadmap#M4 · Cooperatives and channels|Roadmap, M4]]
