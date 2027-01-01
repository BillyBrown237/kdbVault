---
type: epic
project: '[[FarmPulse]]'
key: FP-E23
title: Public API and integrations
milestone: M6
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E23 · Public API and integrations

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M6

## Goal

Other systems connect safely, and the platform holds under load.

## Requirements covered

FR-101, FR-102, FR-103, FR-104, NFR-003, NFR-024 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E23"'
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
    name: E23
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
