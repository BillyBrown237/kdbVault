---
type: epic
project: '[[FarmPulse]]'
key: FP-E04
title: Phone database and sync
milestone: M0
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E04 · Phone database and sync

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M0

## Goal

Everything works without internet and reaches the server later without losing a record.

## Requirements covered

FR-059, FR-060, FR-061, FR-063, NFR-004, NFR-005, NFR-009, NFR-010, NFR-019 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E04"'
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
    name: E04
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

- [ ] Every Must story of this epic is Done (7 of 8 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M0 that link to this epic's stories are met: [[FarmPulse - Roadmap#M0 · Foundations|Roadmap, M0]]
