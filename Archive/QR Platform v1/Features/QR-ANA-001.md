---
type: feature
project: '[[QR Platform]]'
id: ANA-001
feature: Scan recording pipeline
summary: In-memory channel, Redis stream and worker ingestion with privacy rules
phase: P2
order: 12
area: Analytics
effort: L
impact: H
depends_on:
- '[[QR-DYN-004|DYN-004]]'
- '[[QR-FND-004|FND-004]]'
flags:
- Privacy
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# ANA-001 · Scan recording pipeline

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

In-memory channel, Redis stream and worker ingestion with privacy rules

## Acceptance criteria

- Recording never adds I/O wait to a redirect
- No raw IP stored anywhere; country from `CF-IPCountry`; visitor hash with a daily salt that expires
- Events reach PostgreSQL within one minute under normal load

## Depends on

- [[QR-DYN-004|DYN-004]] Redirect service
- [[QR-FND-004|FND-004]] Database schemas and migrator

## Unlocks

- [[QR-ANA-002|ANA-002]] Code analytics dashboard
- [[QR-ANA-003|ANA-003]] Analytics retention
- [[QR-PAGE-003|PAGE-003]] Page click analytics

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#7. Analytics pipeline|TAS §7]] · [[QR Platform v1 - Technical Architecture Specification#7.2 Privacy mechanics|TAS §7.2]] · [[QR-ADR-009 - Privacy-first analytics with opt-in tracking|ADR-009]]
