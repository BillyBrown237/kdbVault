---
type: epic
project: '[[FarmPulse]]'
key: FP-E25
title: Voice, languages and new countries
milestone: M7
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E25 · Voice, languages and new countries

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M7

## Goal

Farmers who do not read can use the app, and a second country opens without new code.

## Requirements covered

FR-111, FR-112, FR-113, NFR-014, NFR-021 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E25"'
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
    name: E25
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

- [ ] Every Must story of this epic is Done (2 of 5 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M7 that link to this epic's stories are met: [[FarmPulse - Roadmap#M7 · Insight, voice and new countries|Roadmap, M7]]
