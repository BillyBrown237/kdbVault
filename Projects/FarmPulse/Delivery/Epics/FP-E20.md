---
type: epic
project: '[[FarmPulse]]'
key: FP-E20
title: Crops, trees and processing
milestone: M5
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E20 · Crops, trees and processing

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M5

## Goal

Crops, trees and processing run on the same engine, and a mixed farm sees its whole profit.

## Requirements covered

FR-073, FR-074, FR-076, FR-077 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E20"'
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
    name: E20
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
- [ ] The exit criteria of M5 that link to this epic's stories are met: [[FarmPulse - Roadmap#M5 · Other farm activities|Roadmap, M5]]
