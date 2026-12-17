---
type: epic
project: '[[Site Checker]]'
key: SCK-E03
title: Authorized checks and monthly care
milestone: M2
status: Backlog
created: 2026-11-14
tags:
- site-checker
- epic
---

# SCK-E03 · Authorized checks and monthly care

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2

## Goal

For paying clients with a scope file: deeper security checks and scheduled re-checks feeding the monthly care report.

## Requirements covered

FR-010 in [[Site Checker - Brief#3. Requirements|the Brief]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Site Checker/Delivery/Stories")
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

All Must stories are Done and the milestone exit criteria that depend on this epic are met.
