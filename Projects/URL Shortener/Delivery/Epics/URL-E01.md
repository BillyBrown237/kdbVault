---
type: epic
project: "[[URL Shortener]]"
key: URL-E01
title: Aspire foundation
milestone: M1
status: In progress
created: 2026-12-21
tags:
  - url-shortener
  - epic
---

# URL-E01 · Aspire foundation

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M1

## Goal

`aspire run` starts the API, PostgreSQL, Redis and the dashboard on a fresh clone, and integration tests run against the AppHost. The web app starts on its own ([[URL-ADR-010 - Start the web app and the backend separately|ADR-010]]).

## Requirements covered

NFR-001, NFR-002, NFR-003, NFR-004, NFR-005, NFR-009 in [[URL Shortener - Brief#3. Requirements|the Brief]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/URL Shortener/Delivery/Stories")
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
