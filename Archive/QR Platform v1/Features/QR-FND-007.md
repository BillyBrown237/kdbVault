---
type: feature
project: '[[QR Platform]]'
id: FND-007
feature: Backend CI/CD
summary: Build, test, images, deploy script, migrator run, smoke test, rollback, OpenAPI release
phase: P0
order: 7
area: Foundations
effort: M
impact: H
depends_on:
- '[[QR-FND-001|FND-001]]'
- '[[QR-FND-003|FND-003]]'
- '[[QR-FND-004|FND-004]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# FND-007 · Backend CI/CD

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Build, test, images, deploy script, migrator run, smoke test, rollback, OpenAPI release

## Acceptance criteria

- Pull requests run unit, integration (Testcontainers) and architecture tests
- Merging to main builds images tagged with the commit SHA and deploys only the backend stack
- A failed smoke test redeploys the previous tag automatically
- Each release attaches `openapi.json`

## Depends on

- [[QR-FND-001|FND-001]] Backend repository and solution
- [[QR-FND-003|FND-003]] Infra repository and edge stack
- [[QR-FND-004|FND-004]] Database schemas and migrator

## Unlocks

- [[QR-ACC-001|ACC-001]] Registration and login

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#18. CI/CD|TAS §18]] · [[QR Platform v1 - Technical Architecture Specification#3.3 Contracts between the repositories|TAS §3.3]]
