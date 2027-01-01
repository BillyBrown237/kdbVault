---
type: epic
project: '[[FarmPulse]]'
key: FP-E01
title: Project foundations
milestone: M0
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E01 · Project foundations

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M0

## Goal

A backend, a phone app and an automatic build exist, and a change can be deployed and undone safely.

## Requirements covered

FR-002, NFR-006, NFR-007, NFR-008, NFR-016, NFR-017, NFR-018, NFR-020, NFR-022, NFR-026 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E01"'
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
    name: E01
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

- [ ] Every Must story of this epic is Done (7 of 7 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M0 that link to this epic's stories are met: [[FarmPulse - Roadmap#M0 · Foundations|Roadmap, M0]]
