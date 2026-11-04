---
type: adr
project: "[[QR Platform]]"
adr: "004"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-004 · Contabo VPS first, migrate when funded

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

Where should the platform run before donations exist?

## Decision drivers

- Zero additional cost
- Recoverability
- Migration without rewrite

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Managed platform (App Service, Fly.io, Render) | Less operations | Monthly cost before any user |
| Existing Contabo VPS | Already paid | Single point of failure; we operate it |

## Decision

**The existing VPS**, with Docker Compose behind Cloudflare, off-site backups, and migration only when six months of costs are funded, restores are tested and a rollback plan exists.

## Consequences

- Good: No new cost
- Bad: Single-server availability ceiling (SLO set accordingly)

## Confirmation

Monthly capacity review; restore drills.

## Links

[[QR Platform - DD-006 Infrastructure and Deployment|DD-006]] · [[QR Platform - Capacity Plan|Capacity plan]]
