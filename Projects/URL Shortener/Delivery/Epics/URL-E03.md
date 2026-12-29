---
type: epic
project: '[[URL Shortener]]'
key: URL-E03
title: First deployment
milestone: M2
status: Backlog
created: 2026-12-21
tags:
- url-shortener
- epic
---

# URL-E03 · First deployment

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M2

## Goal

Version 1 is public on Aniki's VPS at `go.dekoubrown.dev`, deployed by GitHub Actions, backed up outside the server, with no secret in the repository ([[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare|ADR-013]]).

## Requirements covered

NFR-005, NFR-006, NFR-009, NFR-012 to NFR-014 in [[URL Shortener - Brief#3. Requirements|the Brief]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/URL Shortener/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E03"'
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
    name: E03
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
