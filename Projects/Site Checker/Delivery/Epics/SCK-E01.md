---
type: epic
project: '[[Site Checker]]'
key: SCK-E01
title: Prospect scan
milestone: M1
status: Backlog
created: 2026-11-14
tags:
- site-checker
- epic
---

# SCK-E01 · Prospect scan

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

Paste a list of URLs and get, for each site, the render gap, the basics, the contact routes, a qualified yes or no, a finding and a draft message.

## Requirements covered

FR-001, FR-002, FR-003, FR-004, FR-005, FR-007, FR-008, FR-009, NFR-001, NFR-003, NFR-004 in [[Site Checker - Brief#3. Requirements|the Brief]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Site Checker/Delivery/Stories")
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
