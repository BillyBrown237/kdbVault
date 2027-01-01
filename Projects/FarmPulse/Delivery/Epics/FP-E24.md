---
type: epic
project: '[[FarmPulse]]'
key: FP-E24
title: Insight and comparison
milestone: M7
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E24 · Insight and comparison

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M7

## Goal

Records turn into indicators, comparisons and forecasts, without exposing any farmer.

## Requirements covered

FR-106, FR-107, FR-108, FR-109, FR-110 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E24"'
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
    name: E24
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

- [ ] Every Must story of this epic is Done (1 of 5 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M7 that link to this epic's stories are met: [[FarmPulse - Roadmap#M7 · Insight, voice and new countries|Roadmap, M7]]
