---
type: adr
project: "[[URL Shortener]]"
adr: "008"
status: superseded
date: 2026-12-22
deciders: [Aniki]
tags: [url-shortener, adr, hosting]
---
# ADR-008 · Host version 1 for free on Vercel, Render, Aiven and Upstash

**Status:** superseded · **Date:** 2026-12-22 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

> **Superseded on 2026-12-29 by [[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare|ADR-013]].** Aniki has a VPS and dropped free hosting. This record was never deployed.
>
> **Supersedes [[URL-ADR-004 - Host version 1 for free on Vercel, Render, Neon and Upstash|ADR-004]].** Aniki chose Aiven instead of Neon for PostgreSQL on 2026-12-22. Everything else is carried over from ADR-004 unchanged and is still Aniki's to accept.
>
> **Changed 2026-12-28 by [[URL-ADR-011 - The web app reaches Redis only through the API|ADR-011]]:** redirects go through the API, which reads Redis. The hosts stay the same.

## Context and problem

Aniki no longer has a server. On 2026-12-21 he decided that version 1 is public on free hosting platforms, and moves to a VPS only if money allows. The web app runs on Vercel ([[URL-ADR-005 - Next.js web app on Vercel|ADR-005]]). This ADR decides where the API, PostgreSQL and Redis run.

ADR-004 proposed Neon for PostgreSQL. A review on 2026-12-22 found that Neon's free allowance doesn't fit click records: compute runs at most 400 hours a month and stays on for at least 5 minutes after each call, so a steady trickle of clicks uses the allowance in about 17 days. Aniki asked for a wider look at free database hosts. The [[URL Shortener - Free Database Hosting Research|research]] checked 19 and recommended Aiven, and Aniki chose it the same day.

Free-tier facts, from the providers' own pages (read 2026-12-21; Aiven and Neon read 2026-12-22):

| Provider | Free tier |
| --- | --- |
| Render web service | Spins down after 15 minutes without traffic and takes about one minute to wake. 750 free instance hours per workspace per month. Free PostgreSQL expires 30 days after creation (14-day grace). Free Key Value is in memory only and lost on restart ([render.com/docs/free](https://render.com/docs/free)) |
| Aiven for PostgreSQL | 1 CPU, 1 GB memory, 1 GB storage, one node; "you can use it indefinitely free of charge"; no credit card. No monthly allowance of hours or queries is stated. At most 20 connections and no connection pooling. Aiven may "Power off free services with no continuative activity on the service", or with "no initial usage within the first few hours after the service is running"; "A notification is sent before the service is powered off". Powering on is manual and restores the latest backup; a service powered off for more than 180 days is deleted. "Single backup only for disaster recovery"; how long it is kept is not stated. Not covered by Aiven's SLA. Aiven may "Change the cloud provider, region, or configuration at any time" ([free PostgreSQL plan](https://aiven.io/docs/products/postgresql/concepts/pg-free-tier), [powering services off and on](https://aiven.io/docs/platform/concepts/service-power-cycle)) |
| Neon PostgreSQL (not chosen) | $0, no credit card, described as permanent. 1 GB storage and 100 CU-hours per project, which Neon describes as "0.25 CU compute … for 400 hours/month". Compute suspends after 5 minutes idle; hitting a limit suspends compute until the next period ([neon.com/pricing](https://neon.com/pricing), [Neon plans](https://neon.com/docs/introduction/plans)) |
| Upstash Redis | 500K commands a month, 250 MB data, 10 GB bandwidth, 1 database ([upstash.com/pricing/redis](https://upstash.com/pricing/redis)) |
| Vercel Hobby | 1,000,000 function invocations, 100 GB Fast Data Transfer and 4 CPU-hours of active CPU a month; 50 domains per project ([vercel.com/docs/plans/hobby](https://vercel.com/docs/plans/hobby)) |
| Azure Container Apps | Monthly free grant per subscription of 180,000 vCPU-seconds, 360,000 GiB-seconds and 2 million requests; scales to zero with no charge while at zero ([azure.microsoft.com, Container Apps pricing](https://azure.microsoft.com/en-us/pricing/details/container-apps/)) |

## Decision drivers

- Zero hosting cost (NFR-006)
- Data must not expire or vanish on restart
- No monthly allowance that click records can use up
- Aspire stays the way the system is built and run locally (NFR-001)
- Moving to a VPS later needs no code change (NFR-009)

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Web app and redirects on Vercel, API container on Render, PostgreSQL on Aiven, Redis on Upstash | Zero cost. The web app itself does not sleep. The database stays on, has no hour or query allowance, and includes a backup. No card | Four accounts. The API sleeps, so a form submission or a redirect after 15 idle minutes waits about a minute. Aiven powers off a free service that looks unused, with no published time limit, and powering on is manual. 20 connections. `aspire deploy` is not used. Redirect code is TypeScript while the API is C# |
| The same, with PostgreSQL on Neon (ADR-004) | The database wakes by itself after idle time. A restore window of up to 6 hours | Compute is limited to 400 hours a month. Click records can use that up; then link creation, statistics and uncached redirects stop until the next month |
| The same, with PostgreSQL on Prisma Postgres, Supabase or Layerbase | Each avoids Neon's hour allowance ([[URL Shortener - Free Database Hosting Research\|research]], section 3) | Prisma Postgres: 200,000 SQL statements a month and no backup. Supabase: 500 MB, no backup, paused after a quiet week. Layerbase: a company under two years old, and a free plan reserved for non-commercial use |
| Same providers, with the web app reading Redis itself (proposed here until 2026-12-28) | A cached redirect does not wait for a sleeping API | The web app is tied to the backend's cache because of a limit of the free host. Aniki refused it ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]) |
| API on Azure Container Apps with `aspire deploy`; database, Upstash and Vercel as above | Keeps `aspire deploy` in the learning path. Generous free grant | Needs an Azure subscription. Whether Aspire's Azure deployment also creates billable resources (registry, logs) was not checked. Scale to zero also means cold starts |
| Render's own free PostgreSQL and Key Value | One provider fewer | Free PostgreSQL expires after 30 days; Key Value data is lost on restart. Not acceptable for links |

## Decision

Proposed: **web app and redirects on Vercel, API container on Render, PostgreSQL on Aiven, Redis on Upstash.** Aniki chose Aiven for PostgreSQL on 2026-12-22. The option costs nothing, and click records cannot use up the database. That the API sleeps after 15 idle minutes is a constraint of free hosting, accepted until a paid host or a VPS replaces it.

```mermaid
flowchart LR
  V[Visitor] -->|"/shortcode"| WEB["Next.js on Vercel<br/>form + redirect route"]
  WEB -->|"1. lookup"| API["ASP.NET Core API on Render"]
  WEB -.->|"2. click, after the response"| API
  API -->|"first"| R[("Redis on Upstash")]
  API -->|"on a miss"| PG[("PostgreSQL on Aiven")]
  K[API client with a key] --> API
```

- Short links live on the web app's domain. Aniki will buy a domain (decided 2026-12-22). Until it is live, links are `https://<project>.vercel.app/<shortcode>`.
- The API talks to Redis over the standard Redis protocol, not Upstash's REST API. The same code then runs against the local Redis container under Aspire.
- The API is published as a container image from the API project. Connection strings and keys are Render and Vercel secrets.
- The API's PostgreSQL connection pool is capped below Aiven's 20 connections.
- Neon is the fallback. Both are standard PostgreSQL, so moving means copying the data and changing a connection string.
- Locally, Aspire runs everything in containers. In production, the hosts provide the same connection settings as environment variables.

## Consequences

- Good: zero cost.
- Good: the database has no hour or query allowance, so click records cannot stop the service, and a backup is included.
- Bad: if the database looks unused, Aiven powers it off after a notice, and Aniki must power it on by hand. Until then link creation, statistics and redirects of links that are not in Redis fail. Aiven doesn't publish how long "unused" is.
- Bad: one backup whose retention isn't stated. The project needs its own export kept outside Aiven; no story covers that yet.
- Bad: 1 GB of storage, no SLA, and Aiven may move the service to another cloud or region, which the [[URL Shortener - Data Protection Impact Assessment|DPIA]] has to follow.
- Bad: Upstash's 500K commands a month caps traffic. Each redirect the web app does not remember uses at least one command, so version 1 handles a few hundred thousand redirects a month at most (estimate).
- Bad: the first form submission or redirect after 15 idle minutes waits about a minute while Render wakes the API. The form shows a waiting state ([[URL-109]]); a redirect that waits too long shows a "try again" page ([[URL-106]]).
- Bad: four free-tier accounts whose terms can change.
- Bad: no `aspire deploy` in version 1; `aspire publish` still runs in CI to keep the VPS path working (NFR-009).

## Confirmation

- [[URL-110]] and [[URL-114]] are Done, and the first month's usage stays within every free tier.
- A short link opened while the API is asleep redirects, or shows the "try again" page and then redirects ([[URL-114]] scenario 2).
- No power-off notice arrives from Aiven during the first month. If one does, record what triggered it and revisit the database host.
- Revisit when money allows a VPS ([[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy|ADR-003]]) or before [[QR Platform]] depends on the service ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table|ADR-007]]).

## Links

- Supersedes [[URL-ADR-004 - Host version 1 for free on Vercel, Render, Neon and Upstash|ADR-004]]
- [[URL Shortener - Free Database Hosting Research|Free database hosting research]] (19 hosts compared, 2026-12-22)
- [[URL Shortener - Brief]] · [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis|ADR-002]] (what runs) · [[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]] (click records)
