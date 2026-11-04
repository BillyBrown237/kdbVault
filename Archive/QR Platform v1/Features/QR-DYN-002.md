---
type: feature
project: '[[QR Platform]]'
id: DYN-002
feature: Dynamic codes
summary: Create dynamic codes and edit their destination, with history and rollback
phase: P2
order: 9
area: Dynamic QR
effort: L
impact: H
depends_on:
- '[[QR-DYN-001|DYN-001]]'
- '[[QR-DYN-003|DYN-003]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DYN-002 · Dynamic codes

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Create dynamic codes and edit their destination, with history and rollback

## Acceptance criteria

- Create a dynamic code for any URL-based type; the encoded URL is the short link
- Editing the destination takes effect on the next scan
- Destination history lists every change; rollback restores a previous one
- Concurrent edits are rejected with a clear message (ETag / If-Match)

## Depends on

- [[QR-DYN-001|DYN-001]] Code library and folders
- [[QR-DYN-003|DYN-003]] Short ID registry and route projection

## Unlocks

- [[QR-DYN-005|DYN-005]] Pause, schedule and expire
- [[QR-SEC-001|SEC-001]] URL reputation checks
- [[QR-SEC-003|SEC-003]] Fair-use counters and auto-flags
- [[QR-ACC-005|ACC-005]] Data export

## Notes

- See [[QR Platform v1 - Specification#9. Dynamic QR policy|Spec §9]] · [[QR Platform v1 - Technical Architecture Specification#10. API conventions|TAS §10]]
