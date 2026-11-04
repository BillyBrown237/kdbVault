---
type: adr
project: "[[QR Platform]]"
adr: "003"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-003 · Next.js frontend

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

Which frontend framework for public tools, website and dashboard?

## Decision drivers

- SEO for public tool pages
- Performance on mid-range phones
- Reuse with a future React Native app
- Founder's preference for personal projects

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Angular | Founder's daily expertise | Weaker static generation story; no React Native reuse |
| Next.js | Static generation, React ecosystem, React Native reuse | Bundle discipline required |
| Astro with islands | Smallest JavaScript | Less suited to the dashboard |

## Decision

**Next.js with TypeScript**, tool pages statically generated, QR work in the browser.

## Consequences

- Good: SEO and speed
- Good: One React codebase
- Bad: Learning cost relative to Angular

## Confirmation

Lighthouse budgets in CI (NFR-004).

## Links

[[QR Platform - DD-003 Web Client and QR Engine|DD-003]]
