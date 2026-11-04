---
type: feature
project: '[[QR Platform]]'
id: ACC-004
feature: Workspaces and access checks
summary: Personal workspace per user; every resource scoped to a workspace
phase: P2
order: 4
area: Accounts
effort: M
impact: H
depends_on:
- '[[QR-ACC-001|ACC-001]]'
flags:
- Security
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# ACC-004 · Workspaces and access checks

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Personal workspace per user; every resource scoped to a workspace

## Acceptance criteria

- A personal workspace is created at registration
- Every query filters by workspace
- Integration tests prove one workspace can never read or change another's data

## Depends on

- [[QR-ACC-001|ACC-001]] Registration and login

## Unlocks

- [[QR-DYN-001|DYN-001]] Code library and folders
- [[QR-PAGE-001|PAGE-001]] Link-in-bio editor
- [[QR-ACC-005|ACC-005]] Data export
- [[QR-ACC-006|ACC-006]] Account deletion

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#11. Authentication and authorization|TAS §11]]
