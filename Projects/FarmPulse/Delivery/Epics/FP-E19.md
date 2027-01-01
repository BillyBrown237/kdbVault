---
type: epic
project: '[[FarmPulse]]'
key: FP-E19
title: Other animals
milestone: M5
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E19 · Other animals

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M5

## Goal

Layers, hatcheries, ruminants, fish, bees and small livestock run on the same engine.

## Requirements covered

FR-070, FR-071, FR-072, FR-075 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E19"'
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
    name: E19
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

- [ ] Every Must story of this epic is Done (3 of 5 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M5 that link to this epic's stories are met: [[FarmPulse - Roadmap#M5 · Other farm activities|Roadmap, M5]]
