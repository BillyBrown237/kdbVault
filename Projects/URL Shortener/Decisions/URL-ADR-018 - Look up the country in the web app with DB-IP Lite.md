---
type: adr
project: "[[URL Shortener]]"
adr: "018"
status: accepted
date: 2026-12-29
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-018 · Look up the country in the web app with DB-IP Lite

**Status:** accepted · **Date:** 2026-12-29 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

> Aniki left the open choices of [[URL-114]] to Claude on 2026-12-29 ("I trust you"). Claude made this one.

## Context and problem

A click record holds the visitor's country ([[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]]). Until now a header of the host gave it. On the VPS nothing in front of the web app knows the country, and a visitor can write such a header. [[URL-ADR-013 - Host version 1 on one VPS|ADR-013]] says that the web app looks the address up in a location database, kept as a file on the server. It leaves open which database, and how it stays fresh.

## Decision drivers

- The visitor's address goes to nobody and is kept nowhere (NFR-007)
- Free, with terms that a free service can meet
- Nothing to renew by hand, and no account that can expire
- A redirect never waits for the country, and never fails because of it

## Considered options

**Which database.** The licences were read on 2026-12-29 ([[URL-ADR-013 - Host version 1 on one VPS|ADR-013]], *Facts*).

| Option | Pros | Cons |
| --- | --- | --- |
| **DB-IP Lite** | No account. One file a month with a published checksum. CC BY 4.0: one link on the site is enough | DB-IP says it is less accurate than its paid database: 81 against 93 on its own scale ([DB-IP](https://db-ip.com/db/download/ip-to-country-lite)) |
| ip-location-db, lesser known | Public domain, no link, updated daily | Some of its sources have no clear licence |
| IPLocate, lesser known | No account, updated daily | CC BY-SA 4.0: what is made from the data has to be shared under the same licence |
| IPinfo Lite | None over the others | A token to keep secret, and CC BY-SA 4.0 |
| GeoLite | The best known | An account, and old copies must be deleted within 30 days |

**Where it lives.**

| Option | Pros | Cons |
| --- | --- | --- |
| **The web app downloads it and keeps it in memory** | Nothing to install or schedule on the server. The app writes no file. The same code runs everywhere | About 8 MB of memory, and one download after each start |
| A file on the server, renewed by a scheduled job | Survives a restart | One more job that can stop without anyone noticing |
| A file inside the image | No download while the app runs | As old as the last deployment |

## Decision

We choose DB-IP Lite, downloaded by the web app and kept in memory. This replaces one point of [[URL-ADR-013 - Host version 1 on one VPS|ADR-013]]: there is no file on the server.

- The app downloads the file of the month at the first counted visit after a start, then once a month. While the new month is not published, it uses the one before.
- The lookup runs after the redirect is sent.
- Without the database, the country is `unknown` and links work as usual. A failed download is tried again an hour later at the earliest.
- No header is believed for the country.
- The bottom of every page links to DB-IP.

## Consequences

- Good: the address never leaves the server for this. DB-IP sees only the server asking for a file.
- Good: nothing to maintain, and no key to keep.
- Bad: the country is sometimes wrong, and a visitor behind a VPN gets the country of the VPN.
- Bad: if DB-IP changes the address of its file, countries become `unknown` until the code changes. Only the log says so.
- Bad: the link to DB-IP has to stay on the site. A page of the admin dashboard that shows countries needs it too.
- Not known: DB-IP's page says nothing about automatic downloads, for or against. The app asks once after a start and once a month.

## Confirmation

- A visit from a phone in Cameroon gives `CM` ([[URL-114]], scenario 4).
- Revisit if DB-IP changes its terms, or if countries are often wrong.

## Links

- [[URL-114]] · [[URL-107]] · [[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]] · [[URL-ADR-013 - Host version 1 on one VPS|ADR-013]]
