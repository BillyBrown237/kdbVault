---
type: adr
project: "[[QR Platform]]"
adr: "015"
status: proposed
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-015 · Separate short domain for redirects and user content

**Status:** proposed · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

Where do short links, user pages and uploads live?

## Decision drivers

- Session safety
- Blocklist blast radius
- Short encoded URLs

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Same domain as the app | One domain to buy | User content can attack sessions; blocklisting takes the app down |
| Separate short registrable domain | Isolation; shorter codes | Two domains to buy |

## Decision

**`SHORT_DOMAIN` is a separate, short registrable domain** for redirects, pages and uploads.

## Consequences

- Good: Dashboard safe from page XSS
- Good: App survives a short-domain blocklisting
- Bad: Extra domain cost

## Confirmation

Threat model T2, T8.

## Links

[[QR Platform - DD-001 System Architecture|DD-001 §3.1]] · [[QR Platform - DD-007 Trust and Safety|DD-007]]
