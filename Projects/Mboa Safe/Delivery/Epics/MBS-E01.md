---
type: epic
project: '[[Mboa Safe]]'
key: MBS-E01
title: Project foundation on Android
milestone: M1
status: Backlog
created: 2026-11-13
tags:
- mboa-safe
- epic
---

# MBS-E01 · Project foundation on Android

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal
An app that builds, starts and navigates on Android with the agreed structure, checks and theme.

## Requirements covered
FR-002, FR-010, NFR-003, NFR-007 (first Android part). Defined in [[Mboa Safe - Brief#3. Requirements|Brief §3]]. Size: 12 points (sum of the stories' estimates on 2026-11-13).

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Mboa Safe/Delivery/Stories")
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

All Must stories are Done and the milestone exit criteria that depend on this epic are met.
