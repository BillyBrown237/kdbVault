---
type: epic
project: "[[Social Proof Platform]]"
key: SPP-E04
title: "Requests and onboarding"
milestone: M1
status: In progress
created: 2026-12-29
updated: 2026-12-31
tags: [social-proof-platform, epic]
---
# SPP-E04 · Requests and onboarding

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

A new owner reaches a first testimonial without help.

## Requirements covered

FR-020, FR-021, FR-022, FR-024, FR-025, FR-026, FR-029, FR-080, FR-081 in [[Social Proof Platform - PRD|the PRD]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/Social Proof Platform/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E04"'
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
    name: E04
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
