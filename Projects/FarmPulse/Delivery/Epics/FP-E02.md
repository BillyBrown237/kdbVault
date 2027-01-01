---
type: epic
project: '[[FarmPulse]]'
key: FP-E02
title: Production engine and packs
milestone: M0
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E02 · Production engine and packs

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M0

## Goal

One engine describes any farm activity, and packs and settings decide how it behaves.

## Requirements covered

FR-011, FR-012, FR-013, FR-014, FR-015, NFR-020, NFR-021 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E02"'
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
    name: E02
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
