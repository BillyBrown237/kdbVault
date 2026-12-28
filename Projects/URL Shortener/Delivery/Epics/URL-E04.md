---
type: epic
project: '[[URL Shortener]]'
key: URL-E04
title: API documentation and French
milestone: M2
status: In progress
created: 2026-12-28
tags:
- url-shortener
- epic
---

# URL-E04 · API documentation and French

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2

## Goal

People outside the project can use the API without help, because its errors are explained in English and French and its documentation is on the website; and visitors can use the website in either language.

## Requirements covered

FR-011, FR-012, FR-013 in [[URL Shortener - Brief#3. Requirements|the Brief]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/URL Shortener/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E04"'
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
    name: E04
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

All four stories are Done. None of them is a Must, so the launch of version 1 does not wait for this epic.
