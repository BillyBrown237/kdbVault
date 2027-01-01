---
type: epic
project: '[[FarmPulse]]'
key: FP-E03
title: Accounts, farms and access
milestone: M0
status: Backlog
created: 2027-01-01
tags:
- farmpulse
- epic
---

# FP-E03 · Accounts, farms and access

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M0

## Goal

A farmer signs in with a phone number, creates farms, and their data stays theirs.

## Requirements covered

FR-001, FR-003, FR-004, FR-009, FR-010, NFR-009, NFR-011, NFR-012, NFR-014, NFR-015 in the [[FarmPulse - PRD]].

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/FarmPulse/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E03"'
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
    name: E03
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

- [ ] Every Must story of this epic is Done (6 of 7 stories)
- [ ] Should and Could stories are Done, or moved to a named milestone by Aniki
- [ ] The exit criteria of M0 that link to this epic's stories are met: [[FarmPulse - Roadmap#M0 · Foundations|Roadmap, M0]]
