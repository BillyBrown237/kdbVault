---
type: epic
project: "[[Social Proof Platform]]"
key: SPP-E05
title: "Review"
milestone: M1
status: In progress
created: 2026-12-29
updated: 2026-12-31
tags: [social-proof-platform, epic]
---
# SPP-E05 · Review

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

The owner decides what is published, without being able to change the author's words. Spelling and marked excerpts are the exception (FR-032).

## Requirements covered

FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036 in [[Social Proof Platform - PRD|the PRD]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Social Proof Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E05"'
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
    name: E05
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
