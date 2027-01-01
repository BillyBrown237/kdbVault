---
type: epic
project: '[[FarmPulse]]'
key: FP-E07
title: Health and reminders
milestone: M1
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E07 · Health and reminders

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

No vaccine is forgotten, steady deaths are noticed, and no treated bird is sold too early by mistake.

## Requirements covered

FR-032, FR-033, FR-034, FR-035, FR-036, FR-037 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E07"'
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
    name: E07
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

- [ ] Every Must story of this epic is Done (6 of 6 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M1 that link to this epic's stories are met: [[FarmPulse - Roadmap#M1 · Broilers|Roadmap, M1]]
