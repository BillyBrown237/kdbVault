---
type: epic
project: '[[Mboa Safe]]'
key: MBS-E09
title: Firebase and privacy
milestone: M1
status: Backlog
created: 2026-11-13
tags:
- mboa-safe
- epic
---

# MBS-E09 · Firebase and privacy

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal
Crashes and basic usage are visible in Firebase for users who agreed, a wrong entry or number can be withdrawn remotely, and the privacy obligations are met.

## Requirements covered
FR-011, FR-012, NFR-002, NFR-009. Defined in [[Mboa Safe - Brief#3. Requirements|Brief §3]]. Size: 18 points (sum of the stories' estimates on 2026-11-13).

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Mboa Safe/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E09"'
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
    name: E09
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
