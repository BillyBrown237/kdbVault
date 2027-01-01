---
type: epic
project: '[[FarmPulse]]'
key: FP-E06
title: Feed and expenses
milestone: M1
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E06 · Feed and expenses

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

A farmer knows what each batch eats and costs.

## Requirements covered

FR-027, FR-028, FR-029, FR-030, FR-043, FR-046 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E06"'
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
    name: E06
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

- [ ] Every Must story of this epic is Done (4 of 6 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M1 that link to this epic's stories are met: [[FarmPulse - Roadmap#M1 · Broilers|Roadmap, M1]]
