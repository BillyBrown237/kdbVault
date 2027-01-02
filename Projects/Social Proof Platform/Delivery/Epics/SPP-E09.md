---
type: epic
project: "[[Social Proof Platform]]"
key: SPP-E09
title: "Plans and payments"
milestone: M2
status: In progress
created: 2026-12-31
updated: 2026-12-31
tags: [social-proof-platform, epic]
---
# SPP-E09 · Plans and payments

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2

## Goal

Businesses in Cameroon can pay for the product, and nothing they publish disappears without warning.

## Requirements covered

FR-070, FR-071, FR-072, FR-073, FR-074 in [[Social Proof Platform - PRD|the PRD]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Social Proof Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E09"'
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
    name: E09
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

Not written yet: connecting the chosen Mobile Money provider, and cards.

## Done when

All Must stories are Done and the milestone exit criteria that depend on this epic are met.
