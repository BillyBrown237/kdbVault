---
type: feature
project: '[[QR Platform]]'
id: FND-009
feature: Backups and restore drill
summary: Nightly encrypted pg_dump and files sync off-site, monthly restore test
phase: P0
order: 9
area: Foundations
effort: S
impact: H
depends_on:
- '[[QR-FND-004|FND-004]]'
flags:
- Security
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# FND-009 · Backups and restore drill

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Nightly encrypted pg_dump and files sync off-site, monthly restore test

## Acceptance criteria

- A systemd timer dumps PostgreSQL, encrypts with age and uploads with rclone; retention 7 daily, 4 weekly, 6 monthly
- The files volume and server configuration are synced encrypted
- First restore drill succeeds into a scratch container and is logged in the vault
- Redis is excluded from backups

## Depends on

- [[QR-FND-004|FND-004]] Database schemas and migrator

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#16. Backups and recovery|TAS §16]]
