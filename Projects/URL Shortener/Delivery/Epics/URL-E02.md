---
type: epic
project: '[[URL Shortener]]'
key: URL-E02
title: Short links
milestone: M1
status: In progress
created: 2026-12-21
tags:
- url-shortener
- epic
---

# URL-E02 · Short links

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

Anyone can shorten a link with the form and follow it, safely; key holders create links, change destinations, disable links and read statistics through the API; abusive links can be reported and stopped.

## Requirements covered

FR-001, FR-002, FR-003, FR-004, FR-005, FR-007, FR-008, FR-009, FR-010, NFR-002, NFR-004, NFR-005, NFR-007, NFR-008, NFR-010, NFR-011, NFR-012 in [[URL Shortener - Brief#3. Requirements|the Brief]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/URL Shortener/Delivery/Stories")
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
