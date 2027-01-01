---
type: epic
project: '[[FarmPulse]]'
key: FP-E15
title: Plans and subscription
milestone: M3
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E15 · Plans and subscription

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M3

## Goal

Farms pay for the plan that fits them with Mobile Money, and never lose their data.

## Requirements covered

FR-082, FR-083 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E15"'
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
    name: E15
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

- [ ] Every Must story of this epic is Done (3 of 4 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M3 that link to this epic's stories are met: [[FarmPulse - Roadmap#M3 · Farm team and business|Roadmap, M3]]
