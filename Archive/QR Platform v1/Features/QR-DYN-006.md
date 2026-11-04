---
type: feature
project: '[[QR Platform]]'
id: DYN-006
feature: Edit design of a saved code
summary: Change colors, shapes, logo or frame without changing the content
phase: P2
order: 11
area: Dynamic QR
effort: S
impact: M
depends_on:
- '[[QR-DYN-001|DYN-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DYN-006 · Edit design of a saved code

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Change colors, shapes, logo or frame without changing the content

## Acceptance criteria

- Design changes never change the encoded data or short link
- Download the updated design immediately

## Depends on

- [[QR-DYN-001|DYN-001]] Code library and folders

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Specification#9. Dynamic QR policy|Spec §9]]
