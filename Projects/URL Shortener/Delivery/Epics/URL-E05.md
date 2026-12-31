---
type: epic
project: '[[URL Shortener]]'
key: URL-E05
title: Admin dashboard
milestone: M3
status: In progress
created: 2026-12-29
tags:
- url-shortener
- epic
---

# URL-E05 · Admin dashboard

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** M3

## Goal

Aniki handles abuse reports, blocks links and manages API keys from a page that nobody else can open, on a computer or a phone, and gets a push on the phone when a link is reported.

## Requirements covered

FR-014 to FR-017, NFR-015, NFR-016 in [[URL Shortener - Brief#3. Requirements|the Brief]]

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/URL Shortener/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E05"'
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
    name: E05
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

All ten stories are Done. None of them is a Must, so the launch of version 1 does not wait for this epic.

## Order

1. [[URL-125]] to [[URL-128]]: the dashboard, built and tried on Aniki's Mac with what the API does today.
2. [[URL-129]], then [[URL-130]]: looking up one link. The first is a change in the API's repository.
3. [[URL-133]]: the designed look, added on 2026-12-29 because Aniki found the first one bad. Then [[URL-134]], a small addition to the page of a link.
4. [[URL-132]]: the dashboard on the VPS, once [[URL-110]] and [[URL-122]] are done.
5. [[URL-131]] stands alone, in the API's repository. It can come before all the others.

Decisions: [[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale|ADR-017]] (the private network and who gets in) · [[URL-ADR-015 - Run the admin dashboard as its own app on the VPS|ADR-015]] (where it runs) · [[URL-ADR-016 - Alert Aniki about abuse reports with ntfy|ADR-016]] (alerts)
