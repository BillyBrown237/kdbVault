---
type: adr
project: "[[URL Shortener]]"
adr: "006"
status: accepted
date: 2026-12-21
deciders: [Aniki]
tags: [url-shortener, adr, privacy]
---
# ADR-006 · Click records store coarse, non-identifying fields only

**Status:** accepted on 2026-12-28 · **Date:** 2026-12-21 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

## Context and problem

Key holders get click statistics (FR-004). On 2026-12-21 Aniki asked what a click record should hold and what such platforms usually store. Research, read 2026-12-21:

- **Dub**, a commercial URL shortener, documents these click fields: timestamp, country, city, region, continent, device, browser, operating system, referrer and referrer URL, a QR flag, IP address, user agent and a bot flag ([dub.co, link.clicked webhook](https://dub.co/docs/webhooks/events/link-clicked); [dub.co, events API](https://dub.co/docs/api-reference/events/list)).
- **Shlink**, an open-source URL shortener, records for each visit the date, referrer, user agent, and country, region and city resolved from the IP address. Third-party descriptions say it anonymizes IP addresses by default ([linuxhandbook.com, Shlink review](https://linuxhandbook.com/blog/shlink-review/)); Shlink's own documentation page could not be read.
- **Vercel** adds the visitor's country, region and city as request headers (`x-vercel-ip-country` and others), so no GeoIP database is needed ([vercel.com, request headers](https://vercel.com/docs/headers/request-headers)).
- **Next.js** has a built-in `userAgent()` helper that turns the user agent into browser, device, operating system and a bot flag, with no extra dependency. Tried on 2026-12-28 in Next.js 16.5.3, its bot flag recognised 4 of 12 programs: it missed Telegram's preview, curl, a monitor and several crawlers. The package [`isbot`](https://github.com/omrilotan/isbot) 5.2.10 recognised all 12, and took none of 12 browsers for a program. It has no dependencies, and its licence is the Unlicense.

## Decision drivers

- Give key holders the statistics such platforms usually offer (FR-004)
- Store as little personal data as possible: the service is public and anonymous (`personal_data` flag, [[URL Shortener - Data Protection Impact Assessment|DPIA]])
- Fit the free storage (Aiven, 1 GB)
- No extra licensed data or libraries outside the [[Engineering Standards]]' allowed licences

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Full record, as Dub stores (adds IP address, full user agent, city and full referrer URL) | Richest statistics; unique visitors possible | IP address and user agent are personal data: more DPIA duties, bigger breach impact, bigger rows |
| Coarse record (below) | Covers the usual charts: over time, by country, device, browser, OS and referrer. Nothing in a row identifies a person on its own. Small rows | No unique visitors, no city map, no exact referring page |
| Counter only (clicks per link per day) | No personal data at all | Doesn't give the statistics Aniki described |

## Decision

**Coarse record,** accepted by Aniki on 2026-12-28. The redirect derives every field in the web app, on Vercel. Only the derived fields are sent to the API, after the response, so the raw IP address and user agent never leave the request.

| Field | Example | Derived from |
| --- | --- | --- |
| `link_id` | the link's id | the short code |
| `clicked_at` | `2026-12-21T10:15:07Z` | server time, UTC, to the second |
| `country` | `CM`, `unknown` | `x-vercel-ip-country` header |
| `device_type` | `mobile`, `desktop`, `tablet`, `unknown` | user agent, through `userAgent()` |
| `browser` | `Chrome`, `unknown` | user agent, through `userAgent()` (name only, no version) |
| `os` | `Android`, `unknown` | user agent, through `userAgent()` (name only, no version) |
| `referrer_domain` | `facebook.com`, `(direct)`, `unknown` | `Referer` header, domain only |
| `is_bot` | `false` | user agent, through the package `isbot` |

**Never stored, logged or traced:** IP address, full user agent, full referrer URL, city, region, coordinates, cookies or any visitor identifier. Bot clicks are stored but left out of statistics by default.

**Not stored at all:** clicks on links created with the public form, because nobody can read their statistics (Aniki, 2026-12-28).

**Kept for 12 months,** then deleted by the API, once a day and each time it starts (Aniki, 2026-12-28).

Scans of QR codes are not flagged per click: links created by [[QR Platform]] are tagged when they are created ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table|ADR-007]]).

## Consequences

- Good: the usual statistics with low privacy risk; small rows; no GeoIP licence.
- Bad: no unique-visitor counts. Adding them later needs a visitor identifier and a DPIA update.
- Bad: the country comes from a Vercel header. On a VPS ([[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy|ADR-003]]) a GeoIP database is needed, and its licence must be checked.
- Bad: a link's total covers the last 12 months, not its whole life.
- Bad: a program that sends the user agent of a browser counts as a person.

## Confirmation

- [[URL-107]] is Done; a review of the stored rows, logs and traces finds no IP address or user agent (NFR-007).

## Links

- [[URL Shortener - Brief]] · [[URL Shortener - Data Protection Impact Assessment]]
