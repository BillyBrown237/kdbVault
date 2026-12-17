---
type: epic
project: '[[Mboa Safe]]'
key: MBS-E05
title: Trust and privacy
milestone: M1
status: Backlog
created: 2026-11-13
tags:
- mboa-safe
- epic
---

# MBS-E05 · Trust and privacy

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal
Users are told what the app is not, can see where its content comes from, and the app sends only what it declares.

## Requirements covered
FR-007, FR-008, NFR-001, NFR-002, NFR-009. Defined in [[Mboa Safe - Brief#3. Requirements|Brief §3]]. Size: 8 points (sum of the stories' estimates on 2026-11-13).

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Mboa Safe/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E05"'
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
    name: E05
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

All Must stories are Done and the milestone exit criteria that depend on this epic are met.
