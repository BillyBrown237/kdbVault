---
type: adr
project: "[[URL Shortener]]"
adr: "002"
status: proposed
date: 2026-12-21
deciders: [Aniki]
tags: [url-shortener, adr, aspire]
---
# ADR-002 · ASP.NET Core minimal API with PostgreSQL and Redis

**Status:** proposed · **Date:** 2026-12-21 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

## Context and problem

[[URL-ADR-001 - Orchestrate the solution with Aspire|ADR-001]] decided that Aspire runs the solution. This ADR decides what it runs in version 1: the API technology, where links are stored, and whether redirects are cached. Redirects are read far more often than links are created, and a link that stops working is the failure users notice most. Where these run in production is [[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare|ADR-013]]: on one VPS. The web app serves the redirects and asks the API, which reads Redis first ([[URL-ADR-011 - The web app reaches Redis only through the API|ADR-011]]).

## Decision drivers

- Learn Aspire's hosting and client integrations on more than one resource
- Aniki's default backend for personal projects is ASP.NET ([[Orbit - Brief Review]])
- Durable storage that a real product can keep (the Brief's "later")
- Redirects keep working when one part fails (NFR-005)
- Small enough for one person to finish

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| ASP.NET Core minimal API, PostgreSQL through EF Core, Redis as a redirect cache | Two Aspire integrations to learn (`Aspire.Hosting.PostgreSQL` with the EF Core client, `Aspire.Hosting.Redis` with the StackExchange.Redis client); cache failure can be practised; same database and cache as [[QR Platform]] | Two stateful containers to run and back up; disabling a link must also clear its cache entry |
| ASP.NET Core minimal API, PostgreSQL only | Fewer moving parts; PostgreSQL alone serves a small load | Only one integration to learn; no practice with a cache or its failure |
| ASP.NET Core minimal API, SQLite file | No container at all; simplest to start | Uses little of what Aspire orchestrates; must be replaced before the real product |

Package names: [Microsoft Learn, Aspire PostgreSQL integration](https://learn.microsoft.com/en-us/dotnet/aspire/database/postgresql-integration) and [aspire.dev, Integrations](https://aspire.dev/integrations/overview/), read 2026-12-21. Package versions are pinned to the Aspire version in use when [[URL-102]] and [[URL-103]] start.

## Decision

Proposed: **ASP.NET Core minimal API, PostgreSQL through EF Core, Redis as a redirect cache**, because it teaches the most Aspire for little extra work and its storage can carry into the real product. PostgreSQL is the source of truth; Redis only holds copies of active links, so losing Redis slows redirects but never breaks them.

## Consequences

- Good: two integrations, references and health checks learned on real resources; the cache-down path is tested (NFR-005).
- Good: the same data model can grow into the real product.
- Bad: cache invalidation is needed when a link is disabled ([[URL-108]]).
- Bad: backups of PostgreSQL become a task once the service is deployed ([[URL-123]]).

## Confirmation

- [[URL-102]] and [[URL-103]] are Done; the Redis-stopped scenario of [[URL-106]] passes.

## Links

- [[URL Shortener - Brief]] · [[QR Platform - DD-002 Redirect Service|QR Platform DD-002]] (prior redirect design)
