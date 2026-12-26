---
type: adr
project: "[[URL Shortener]]"
adr: "009"
status: accepted
date: 2026-12-26
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-009 · Redirect short links with 302 Found

**Status:** accepted · **Date:** 2026-12-26 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

## Context and problem

Opening a short link answers with an HTTP redirect to the destination (FR-002). The status code of that redirect tells browsers and caches whether they may remember it. A browser that remembers it goes straight to the destination next time, and the service never sees the visit.

Three requirements depend on seeing every visit: clicks are counted (FR-004), a disabled link stops redirecting (FR-005), and a changed destination applies to the next redirect (FR-009).

What the HTTP standard says ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), sections 15.4.2, 15.4.3, 15.4.8 and 15.4.9, read 2026-12-26):

- `301` and `308` announce a new permanent address. Unless the response says otherwise, a cache may keep them.
- `302` and `307` announce a temporary one: the client ought to keep using the original address.
- After a `301` or a `302` a client may turn a `POST` into a `GET`; after a `307` or a `308` it must not.

## Decision drivers

- Every visit reaches the service, so that it can be counted, stopped or sent elsewhere
- Any browser or client that opens a link understands the answer
- A mistake can be corrected: a redirect that browsers remembered cannot be taken back

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| `302 Found` | Temporary: every visit comes back to the service. The usual code for a redirect that can change | A repeated visit costs a request each time. A client may turn a `POST` into a `GET`, which does not matter here: only `GET` and `HEAD` are redirected |
| `301 Moved Permanently` | A repeated visit is faster, and costs the service nothing | A browser may remember it: later clicks are not counted, and a disabled or changed link keeps its old behaviour in that browser |
| `307 Temporary Redirect` | Temporary, as `302`, and the method never changes | Its one advantage over `302` is for methods the service does not redirect |

## Decision

**`302 Found`**, chosen by Aniki on 2026-12-26, because every visit must come back to the service to be counted, and because a disabled or changed link must take effect.

The response also carries `Cache-Control: private, no-store`, so that no browser or cache on the way keeps it.

## Consequences

- Good: clicks can be counted for every visit ([[URL-107]]); disabling a link or changing its destination works for visitors who opened it before ([[URL-108]], [[URL-112]]).
- Bad: every visit costs one request to Vercel and, unless the web app's memory answers, one Redis command. This counts against the free quotas (threat T3).
- Moving to a permanent code later is possible. The other way round is not, for browsers that remembered it.

## Confirmation

- The web app's tests fail when the code is `301` (tried on 2026-12-26).
- [[URL-107]] is Done: opening a link twice from the same browser counts two clicks.

## Links

- [[URL-106]] · [[URL Shortener - Brief]] · [[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]] · [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]]
