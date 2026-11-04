---
type: feature
project: '[[QR Platform]]'
id: PLT-001
feature: Usage beacons
summary: Cookie-less tool usage counters
phase: P1
order: 18
area: Platform
effort: S
impact: M
depends_on:
- '[[QR-FND-004|FND-004]]'
- '[[QR-FND-005|FND-005]]'
flags:
- Privacy
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# PLT-001 · Usage beacons

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Cookie-less tool usage counters

## Acceptance criteria

- `POST /v1/platform/usage` accepts tool and action only, no identifiers
- Counters are flushed daily to `platform.tool_usage_daily`
- No third-party analytics script on any page

## Depends on

- [[QR-FND-004|FND-004]] Database schemas and migrator
- [[QR-FND-005|FND-005]] Logging, health checks and errors

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#7.3 Platform analytics|TAS §7.3]]
