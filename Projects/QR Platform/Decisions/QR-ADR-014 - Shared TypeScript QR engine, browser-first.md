---
type: adr
project: "[[QR Platform]]"
adr: "014"
status: proposed
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-014 · Shared TypeScript QR engine, browser-first

**Status:** proposed · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

Where are codes encoded, rendered and checked, and how do we keep output identical everywhere?

## Decision drivers

- Server cost near zero
- Identical output browser and server
- Testability

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Render in .NET (QRCoder) | One server implementation | Server cost; browser preview drifts |
| Browser and .NET renderers | Each side native | Two implementations drift |
| One TypeScript engine; Node sidecar for the API later | Identical output; free for the server | Node container in M5 |

## Decision

**One TypeScript package, `@qrp/qr-engine`**, used in the browser and, from M5, in a Node sidecar. The backend stores and validates design documents against its exported JSON Schemas.

## Consequences

- Good: Generation costs nothing server-side
- Good: One source of truth for design
- Bad: Backend depends on a published package version

## Confirmation

Golden render-and-decode tests in CI.

## Links

[[QR Platform - DD-003 Web Client and QR Engine|DD-003]]
