---
type: epic
project: "[[Social Proof Platform]]"
key: SPP-E06
title: "Display"
milestone: M1
status: In progress
created: 2026-12-29
updated: 2026-12-31
tags: [social-proof-platform, epic]
---
# SPP-E06 · Display

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

Approved testimonials appear on the owner's site quickly and safely.

## Requirements covered

FR-040, FR-041, FR-042, FR-043, FR-044, FR-045, FR-046, FR-047, FR-048, FR-049, NFR-001, NFR-004, NFR-006, NFR-008, NFR-010 in [[Social Proof Platform - PRD|the PRD]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Social Proof Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E06"'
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
    name: E06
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
