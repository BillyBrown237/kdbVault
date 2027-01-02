---
type: epic
project: "[[Social Proof Platform]]"
key: SPP-E02
title: "Accounts and workspace"
milestone: M1
status: In progress
created: 2026-12-29
updated: 2026-12-31
tags: [social-proof-platform, epic]
---
# SPP-E02 · Accounts and workspace

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

An owner can join, brand a workspace and leave cleanly.

## Requirements covered

FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, NFR-007 in [[Social Proof Platform - PRD|the PRD]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Social Proof Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E02"'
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
    name: E02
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
