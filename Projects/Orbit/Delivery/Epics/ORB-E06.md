---
type: epic
project: '[[Orbit]]'
key: ORB-E06
title: Display and themes
milestone: M2
status: Backlog
created: 2026-11-14
tags:
- orbit
- epic
---

# ORB-E06 · Display and themes

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2

## Goal

Aniki chooses how collections are displayed and which theme Orbit uses.

## Requirements covered

FR-008, FR-009 ([[Orbit - PRD]])

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Orbit/Delivery/Stories")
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
