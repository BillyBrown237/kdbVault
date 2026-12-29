---
type: adr
project: "[[URL Shortener]]"
adr: "005"
status: superseded
date: 2026-12-21
deciders: [Aniki]
tags: [url-shortener, adr, nextjs]
---
# ADR-005 · Next.js web app on Vercel

**Status:** superseded by [[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare|ADR-013]] on 2026-12-29 · **Date:** 2026-12-21 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

## Context and problem

Version 1 creates links through a web form open to anyone (FR-001). With free hosting ([[URL-ADR-004 - Host version 1 for free on Vercel, Render, Neon and Upstash|ADR-004]]), the web app also serves the short links themselves. On 2026-12-21 Aniki chose Next.js for the web page, hosted on Vercel because hosting there is easy.

## Decision drivers

- Aniki's chosen front-end stack: React and Next.js
- Free, easy hosting
- Aspire runs it locally next to the API, so it shows in the dashboard
- The API key must never reach the visitor's browser (FR-007)

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Next.js on Vercel | Aniki's choice and familiar stack; Vercel is Next.js's own host; free Hobby plan; server-side code keeps the API key secret | Two languages in the solution; Vercel's limits also cap redirects (1,000,000 function invocations a month on Hobby, [vercel.com/docs/plans/hobby](https://vercel.com/docs/plans/hobby)) |
| Razor Pages or Blazor inside the API | One language; one deployable | The API sleeps on Render's free tier, so the form would be slow to open; not Aniki's choice |
| Static React app on any static host | Cheapest possible | Can't hold the API key secret; can't serve redirects |

## Decision

We choose **Next.js on Vercel**, as Aniki decided.
- The form submits to a server-side action. The web app calls the API with its own API key, kept as a Vercel secret, so visitors never see a key.
- The web app rate limits link creation per visitor IP address (NFR-008). The IP is held only as a salted hash that expires with the limit window, never in the database or logs.
- Locally, the AppHost runs the Next.js app as a JavaScript resource with a reference to the API.

## Consequences

- Good: familiar stack, free hosting, global delivery; the web app and short links share one domain.
- Bad: two languages and two test setups (C# and TypeScript).
- Bad: whether Vercel's Hobby terms allow commercial use later is not checked (Brief open question 10).

## Confirmation

- [[URL-109]] and [[URL-114]] are Done; the API key does not appear in any browser response.

## Links

- [[URL Shortener - Brief]] · [[URL-ADR-001 - Orchestrate the solution with Aspire|ADR-001]]
