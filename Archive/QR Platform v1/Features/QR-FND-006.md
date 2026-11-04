---
type: feature
project: '[[QR Platform]]'
id: FND-006
feature: Uptime monitoring and alerts
summary: Uptime Kuma checks for the site, API and a canary dynamic code
phase: P0
order: 6
area: Foundations
effort: S
impact: M
depends_on:
- '[[QR-FND-003|FND-003]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# FND-006 · Uptime monitoring and alerts

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Uptime Kuma checks for the site, API and a canary dynamic code

## Acceptance criteria

- Checks every minute for APP_DOMAIN, API_DOMAIN health and a canary code on SHORT_DOMAIN expecting 302
- Alerts reach email and Telegram within 2 minutes of an outage
- A nightly script reports disk, memory and container restarts

## Depends on

- [[QR-FND-003|FND-003]] Infra repository and edge stack

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#17. Observability|TAS §17]]
