---
type: feature
project: '[[QR Platform]]'
id: FND-008
feature: Frontend CI/CD
summary: Build, test, image, deploy, smoke test, rollback, qr-engine package publishing
phase: P0
order: 8
area: Foundations
effort: M
impact: H
depends_on:
- '[[QR-FND-002|FND-002]]'
- '[[QR-FND-003|FND-003]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# FND-008 · Frontend CI/CD

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Build, test, image, deploy, smoke test, rollback, qr-engine package publishing

## Acceptance criteria

- Pull requests run lint, typecheck, Vitest and Playwright
- Merging to main deploys only the frontend stack; a failed smoke test rolls back
- `@qrp/qr-engine` is published to GitHub Packages when its version changes
- The api-client is regenerated from the pinned backend OpenAPI version and the build fails if it no longer compiles

## Depends on

- [[QR-FND-002|FND-002]] Frontend repository and workspace
- [[QR-FND-003|FND-003]] Infra repository and edge stack

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#18. CI/CD|TAS §18]] · [[QR Platform v1 - Technical Architecture Specification#3.3 Contracts between the repositories|TAS §3.3]]
