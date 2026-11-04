---
type: feature
project: '[[QR Platform]]'
id: GEN-001
feature: Content builders and validation
summary: Payload builders and zod schemas for URL, text, Wi-Fi, vCard, email, phone, SMS, WhatsApp, location
phase: P1
order: 1
area: Generation
effort: M
impact: H
depends_on:
- '[[QR-FND-002|FND-002]]'
flags:
- Contract
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# GEN-001 · Content builders and validation

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Payload builders and zod schemas for URL, text, Wi-Fi, vCard, email, phone, SMS, WhatsApp, location

## Acceptance criteria

- Each of the 9 types has a builder that produces the standard string (e.g. `WIFI:T:WPA;S:…;P:…;;` with escaping)
- Each type has a zod schema with clear error messages in English and French
- Schemas are exported as JSON Schema with the package
- Unit tests cover special characters, accents and empty optional fields

## Depends on

- [[QR-FND-002|FND-002]] Frontend repository and workspace

## Unlocks

- [[QR-DES-008|DES-008]] Engine golden tests
- [[QR-SCAN-003|SCAN-003]] Validator
- [[QR-WEB-001|WEB-001]] Generator page

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.2 QR engine package|TAS §9.2]] · [[QR-ADR-014 - Shared TypeScript QR engine, browser-first|ADR-014]]
