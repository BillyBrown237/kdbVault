---
type: epic
project: '[[Mboa Safe]]'
key: MBS-E07
title: iOS
milestone: M1
status: Backlog
created: 2026-11-13
tags:
- mboa-safe
- epic
---

# MBS-E07 · iOS

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal
The same app runs, is tested, reports crashes and is distributable on iOS. All of this epic waits for the MacBook.

## Requirements covered
FR-004, NFR-001, NFR-002, NFR-004, NFR-007, NFR-008. Defined in [[Mboa Safe - Brief#3. Requirements|Brief §3]]. Size: 17 points (sum of the stories' estimates on 2026-11-13).

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Mboa Safe/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E07"'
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
    name: E07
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
