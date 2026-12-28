---
type: adr
project: "[[URL Shortener]]"
adr: "011"
status: accepted
date: 2026-12-28
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-011 · The web app reaches Redis only through the API

**Status:** accepted · **Date:** 2026-12-28 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

## Context and problem

Since [[URL-106]] the web app's server read short links from Redis itself, and asked the API only when Redis had no answer. [[URL-113]] then made it count there too, for the limit per visitor. The reason was the free host: the API sleeps after 15 idle minutes ([[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]]), and Redis answered while it slept.

On 2026-12-28 Aniki judged this a bad design. The sleeping API is a constraint of free hosting to live with for now. It goes away with a paid host or a VPS, while a web app tied to the backend's Redis would stay and have to be undone then.

## Decision drivers

- A limit of the current host does not shape the architecture
- The backend can change how it stores and caches links without touching a client
- Fewer places hold credentials (NFR-006, threat T9)
- Someone can build the web app with an address and a key, and nothing else ([[URL-ADR-010 - Start the web app and the backend separately|ADR-010]])

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| The web app talks to the API only; the API reads Redis first, then PostgreSQL | One way in. Redis is a detail of the API. No Redis address or password outside the backend. The API's code decides what a link and a limit are | On the free host, a link opened after 15 idle minutes waits for the API to wake, or gets the "try again" page. Each redirect the web app does not remember costs a call to the API |
| The web app reads Redis itself and falls back to the API (as since [[URL-106]]) | A link in Redis opens while the API sleeps | Two applications share the backend's cache: a change of its keys is made in both, and the web app needs its credentials. Built around a limit of the free host |

## Decision

We choose **the web app talks to the API only**, as Aniki decided on 2026-12-28.

- A redirect asks the web app's own memory (30 seconds, unchanged), then the API. The API reads Redis first and PostgreSQL on a miss.
- The API counts the links each visitor creates. The web app says which visitor a call is for with a salted hash in the `X-Visitor-Hash` header, never with the address: the rule that the API never receives a visitor's IP address stands ([[URL Shortener - API Style Guide|API style guide]], §1).
- Redis is the API's own. No client gets its address or its password.

This replaces two points of [[URL-ADR-010 - Start the web app and the backend separately|ADR-010]]: that the web app reads the links in Redis in production, and that the local Redis has a fixed port and no TLS. The rest of ADR-010 stands.

## Consequences

- Good: the web app needs the address of the API, a key and settings of its own, nothing of the backend.
- Good: the move to a VPS changes no code for this (NFR-009), and the wait for a sleeping API ends with it.
- Good: the questions about a Redis credential for the web app are gone (threat T9).
- Bad: on the free host, a short link opened after 15 idle minutes waits. The web app waits up to about 50 seconds and then shows the "try again" page, never the not-found page. Accepted by Aniki on 2026-12-28. NFR-005 no longer promises otherwise.
- Bad: when the API is down, no short link opens beyond the 30 seconds of memory. Before, links in Redis did.
- Bad: every redirect the web app does not remember is a call to the API, so lookups have a rate limit of their own, apart from the calls that create links.

## Confirmation

- The web app's repository holds no Redis client and no Redis setting.
- Integration tests in the API repository: a link that only Redis knows is found; with Redis stopped, links are created and found; the 21st link of a visitor in an hour is refused.
- Before launch, a short link is opened while the API sleeps ([[URL-114]] scenario 2).

## Links

- [[URL-106]] · [[URL-113]] · [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]] · [[URL-ADR-010 - Start the web app and the backend separately|ADR-010]] · [[URL Shortener - Brief]] (NFR-005, NFR-008)
