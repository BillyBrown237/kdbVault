---
type: epic
project: '[[Mboa Safe]]'
key: MBS-E04
title: Languages and accessibility
milestone: M1
status: Backlog
created: 2026-11-13
tags:
- mboa-safe
- epic
---

# MBS-E04 · Languages and accessibility

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal
The app speaks French and English, is accessible, and is measured on a low-end phone.

## Requirements covered
FR-005, NFR-003, NFR-004, NFR-005. Defined in [[Mboa Safe - Brief#3. Requirements|Brief §3]]. Size: 13 points (sum of the stories' estimates on 2026-11-13).

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Mboa Safe/Delivery/Stories")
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

All Must stories are Done and the milestone exit criteria that depend on this epic are met.
