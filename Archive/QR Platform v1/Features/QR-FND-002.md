---
type: feature
project: '[[QR Platform]]'
id: FND-002
feature: Frontend repository and workspace
summary: qr-platform-frontend: pnpm workspace with the Next.js app, ui, qr-engine and api-client packages
phase: P0
order: 2
area: Foundations
effort: M
impact: H
depends_on: []
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# FND-002 · Frontend repository and workspace

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

qr-platform-frontend: pnpm workspace with the Next.js app, ui, qr-engine and api-client packages

## Acceptance criteria

- `pnpm dev` runs the Next.js app with TypeScript strict mode
- `qr-engine`, `ui` and `api-client` build as workspace packages and are importable from the app
- Lint, typecheck and Vitest run from the root

## Depends on

- Nothing

## Unlocks

- [[QR-FND-008|FND-008]] Frontend CI/CD
- [[QR-FND-010|FND-010]] Design system foundations
- [[QR-FND-011|FND-011]] English and French setup
- [[QR-GEN-001|GEN-001]] Content builders and validation
- [[QR-GEN-002|GEN-002]] Encoder and error correction
- [[QR-SCAN-001|SCAN-001]] Decoder

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#3.2 Frontend repository|TAS §3.2]] · [[QR Platform v1 - Technical Architecture Specification#9.1 Next.js application|TAS §9.1]]
