---
type: epic
project: "[[Social Proof Platform]]"
key: SPP-E01
title: "Foundations"
milestone: M0
status: In progress
created: 2026-12-29
updated: 2026-12-31
tags: [social-proof-platform, epic]
---
# SPP-E01 · Foundations

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M0

## Goal

A deployed, monitored skeleton in which workspace data is isolated from the first table.

## Requirements covered

FR-001, FR-002, FR-023, NFR-003, NFR-005, NFR-009 in [[Social Proof Platform - PRD|the PRD]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Social Proof Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E01"'
formulas:
  Key: 'file.asLink(key)'
properties:
  formula.Key:
    displayName: Key
  title:
    displayName: Story
  milestone:
    displayName: Milestone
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
      - milestone
      - priority
      - points
      - status
    sort:
      - property: key
        direction: ASC
```

## Done when

All Must stories are Done and the milestone exit criteria that depend on this epic are met.
