---
type: epic
project: '[[Site Checker]]'
key: SCK-E02
title: Passive security checks
milestone: M1
status: Backlog
created: 2026-11-14
tags:
- site-checker
- epic
---

# SCK-E02 · Passive security checks

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

Each report also shows what a visitor's browser can see that it shouldn't: exposed keys, missing security headers, insecure content, source maps.

## Requirements covered

FR-006, NFR-002 in [[Site Checker - Brief#3. Requirements|the Brief]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Site Checker/Delivery/Stories")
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

All Must stories are Done and the milestone exit criteria that depend on this epic are met.
