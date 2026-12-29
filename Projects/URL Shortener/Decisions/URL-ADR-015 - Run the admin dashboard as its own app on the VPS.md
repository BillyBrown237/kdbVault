---
type: adr
project: "[[URL Shortener]]"
adr: "015"
status: accepted
date: 2026-12-29
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-015 · Run the admin dashboard as its own app on the VPS

**Status:** accepted · **Date:** 2026-12-29 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

> Aniki decided the points under *Decided* on 2026-12-29, and accepted those under *Proposed* the same day, with the plan of [[URL-E05]].

## Context and problem

The admin dashboard ([[URL-E05]]) needs a place to run and a place in the code. The API already does most of the work: an admin key lists and dismisses abuse reports, blocks links, and issues and revokes keys. The dashboard is a way to use it without a command line.

## Decision drivers

- The website that strangers use never holds the admin key
- It comes after version 1 and does not delay it
- It can be used from a phone
- The same rules and tools as the website, so that there is one way of working
- Clients talk to the API only ([[URL-ADR-011 - The web app reaches Redis only through the API|ADR-011]])

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| A Next.js app of its own, in its own repository and container on the VPS | The admin key stays away from the public website. Deployed, stopped and broken alone. Same tools as the website | A third app to update and deploy. A little code is written twice |
| Admin pages in the public website | One app fewer | The program that every visitor reaches would hold the admin key: one flaw there gives everything. A flood on the website also closes the dashboard |
| Pages served by the API | No key between the two | The API gets pages, a sign-in and a second way of writing user interfaces |
| A ready-made tool on the VPS, such as Appsmith (Apache-2.0) or ToolJet (AGPL-3.0) | Tables and forms without code | A large program for three screens, on shared memory. Its own accounts, database and updates to look after. Not tried or measured |
| Only on Aniki's Mac | Nothing to deploy or protect | No phone. The admin key lives on a laptop |

## Decision

We choose **a Next.js app of its own, in its own repository and container on the VPS**.

**Decided by Aniki on 2026-12-29:**
- It runs on the VPS, at `https://go-admin.dekoubrown.dev`.
- It is in English only. The texts are still in a message file.
- It does what the admin key can do today, and it looks up one link at a time. There is no list of links.

**Proposed by Claude, accepted by Aniki on 2026-12-29:**
- **Repository:** `UrlShortener-admin`, private, with the same branches as the other two. Aniki creates it.
- **Structure:** the one of [[URL-ADR-012 - Organise the web app by feature with next-intl and Zustand|ADR-012]]: folders by feature, imports that go one way, next-intl, one Zustand store per form, zod for what comes from outside. ESLint checks it.
- **It has no storage of its own.** Everything it shows comes from the API at that moment, and nothing is kept in a cache.
- **Pages are written for each request.** Cache Components, on in the website, is off here. This allows the strict Content-Security-Policy that the website could not have: only scripts with the request's own number run.
- **A destination is text, never a link.** Reported links often lead to harmful pages, and one wrong click must not open them.
- **It calls the API inside the server,** not through the internet.
- **No package shared with the website.** The few files both need, such as the function that calls the API, are copied. Two small apps do not justify publishing a package.

## Consequences

- Good: the public website does not change, and a leak there still does not give the admin key.
- Good: a broken dashboard stops no redirect.
- Good: it can be built and tried locally before the VPS is ready, with the API on the same machine.
- Bad: one more container on a server that [[QR Platform]] will share. What it uses is not measured yet.
- Bad: a third repository to keep updated, and a fix in a copied file has to be made twice.
- Bad: when the API is down the dashboard shows nothing but that.

## Confirmation

- `npm run lint` fails on an import that goes the wrong way and on a text written in a component ([[URL-125]]).
- The files sent to the browser hold neither the admin key nor the API's address ([[URL-125]]).
- Its memory is measured on the server and written down ([[URL-132]]).

## Links

- [[URL-E05]] · [[URL-125]] · [[URL-132]] · [[URL-ADR-010 - Start the web app and the backend separately|ADR-010]] · [[URL-ADR-012 - Organise the web app by feature with next-intl and Zustand|ADR-012]] · [[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare|ADR-013]] · [[URL-ADR-014 - Protect the admin dashboard with Cloudflare Access|ADR-014]]
- Read on 2026-12-29: Next.js 16.5.3's own guide *Content Security Policy* ("you must use dynamic rendering to add nonces"). Licences on each project's GitHub page
