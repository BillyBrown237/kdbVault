---
type: epic
project: '[[Mboa Safe]]'
key: MBS-E06
title: Version 1 content
milestone: M1
status: Backlog
created: 2026-11-13
tags:
- mboa-safe
- epic
---

# MBS-E06 · Version 1 content

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal
The 16 guide entries of version 1 are sourced, written, translated and reviewed, the offices are contacted, and the emergency numbers are confirmed.

## Requirements covered
FR-001, FR-003, FR-005, NFR-006. Defined in [[Mboa Safe - Brief#3. Requirements|Brief §3]]. Size: 37 points (sum of the stories' estimates on 2026-11-13).

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Mboa Safe/Delivery/Stories")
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

All Must stories are Done and the milestone exit criteria that depend on this epic are met.
