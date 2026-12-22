---
type: adr
project: "[[URL Shortener]]"
adr: "004"
status: superseded
date: 2026-12-21
deciders: [Aniki]
tags: [url-shortener, adr, hosting]
---
# ADR-004 · Host version 1 for free on Vercel, Render, Neon and Upstash

**Status:** superseded · **Date:** 2026-12-21 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

> **Superseded on 2026-12-22 by [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]].** Aniki chose Aiven instead of Neon for PostgreSQL. This ADR was never accepted; the rest of its design is carried over to ADR-008.

## Context and problem

Aniki no longer has a server. On 2026-12-21 he decided that version 1 is public on free hosting platforms, and moves to a VPS and a domain only if money allows. The web app runs on Vercel ([[URL-ADR-005 - Next.js web app on Vercel|ADR-005]]). This ADR decides where the API, PostgreSQL and Redis run, and how redirects stay fast when free hosts go to sleep.

Free-tier facts, from the providers' own pages (read 2026-12-21):

| Provider | Free tier |
| --- | --- |
| Render web service | Spins down after 15 minutes without traffic and takes about one minute to wake. 750 free instance hours per workspace per month. Free PostgreSQL expires 30 days after creation (14-day grace). Free Key Value is in memory only and lost on restart ([render.com/docs/free](https://render.com/docs/free)) |
| Neon PostgreSQL | $0, no credit card, described as permanent. 1 GB storage and 100 CU-hours per project. Compute suspends after 5 minutes idle; hitting a limit suspends compute until the next period ([neon.com/pricing](https://neon.com/pricing), page updated 2026-12-14) |
| Upstash Redis | 500K commands a month, 250 MB data, 10 GB bandwidth, 1 database ([upstash.com/pricing/redis](https://upstash.com/pricing/redis)) |
| Vercel Hobby | 1,000,000 function invocations, 100 GB Fast Data Transfer and 4 CPU-hours of active CPU a month; 50 domains per project ([vercel.com/docs/plans/hobby](https://vercel.com/docs/plans/hobby)) |
| Azure Container Apps | Monthly free grant per subscription of 180,000 vCPU-seconds, 360,000 GiB-seconds and 2 million requests; scales to zero with no charge while at zero ([azure.microsoft.com, Container Apps pricing](https://azure.microsoft.com/en-us/pricing/details/container-apps/)) |

## Decision drivers

- Zero hosting cost (NFR-006)
- A redirect never waits for a sleeping host (NFR-005)
- Data must not expire or vanish on restart
- Aspire stays the way the system is built and run locally (NFR-001)
- Moving to a VPS later needs no code change (NFR-009)

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Web app and redirects on Vercel, API container on Render, PostgreSQL on Neon, Redis on Upstash; redirects read Redis first | Zero cost. Cached redirects never wait for the API. Neon data doesn't expire and needs no card | Four accounts. The API sleeps, so a form submission or cache miss after 15 idle minutes waits about a minute. `aspire deploy` is not used. Redirect code is TypeScript while the API is C# |
| Same providers, but every redirect goes to the API on Render | All logic in .NET | After 15 idle minutes a visitor waits about a minute for a redirect. The usual workaround, keep-alive pings, isn't mentioned on Render's free page as allowed or forbidden |
| API on Azure Container Apps with `aspire deploy`; Neon, Upstash, Vercel as above | Keeps `aspire deploy` in the learning path. Generous free grant | Needs an Azure subscription. Whether Aspire's Azure deployment also creates billable resources (registry, logs) was not checked. Scale to zero also means cold starts |
| Render's own free PostgreSQL and Key Value | One provider fewer | Free PostgreSQL expires after 30 days; Key Value data is lost on restart. Not acceptable for links |

## Decision

Proposed: **web app and redirects on Vercel, API container on Render, PostgreSQL on Neon, Redis on Upstash; redirects read Redis first.** It costs nothing and is the only option where a sleeping API cannot slow a cached redirect.

```mermaid
flowchart LR
  V[Visitor] -->|"/shortcode"| WEB["Next.js on Vercel<br/>form + redirect route"]
  WEB -->|"1. lookup"| R[("Redis on Upstash")]
  WEB -.->|"2. on miss or Redis down"| API["ASP.NET Core API on Render"]
  WEB -.->|"3. click, after the response"| API
  API --> PG[("PostgreSQL on Neon")]
  API -->|"cache fill"| R
  K[API client with a key] --> API
```

- Short links live on the web app's domain: `https://<project>.vercel.app/<shortcode>` now, and a bought domain later.
- The redirect route talks to Redis over the standard Redis protocol, not Upstash's REST API. The same code then runs against the local Redis container under Aspire.
- The API is published as a container image from the API project. Connection strings and keys are Render and Vercel secrets.
- Locally, Aspire runs everything in containers. In production, the hosts provide the same connection settings as environment variables.

## Consequences

- Good: zero cost; cached redirects stay fast while the API sleeps; data is durable on Neon.
- Bad: Upstash's 500K commands a month caps traffic. Each cached redirect uses at least one command, so version 1 handles a few hundred thousand redirects a month at most (estimate).
- Bad: the first form submission after 15 idle minutes waits about a minute while Render wakes the API. The form must show a waiting state ([[URL-109]]).
- Bad: four free-tier accounts whose terms can change; hitting Neon's or Upstash's limit degrades the service until the next period.
- Bad: no `aspire deploy` in version 1; `aspire publish` still runs in CI to keep the VPS path working (NFR-009).

## Confirmation

- [[URL-110]] and [[URL-114]] are Done, and the first month's usage stays within every free tier.
- A cached redirect, timed while the API is asleep, takes no longer than one while it is awake.
- Revisit when money allows a VPS ([[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy|ADR-003]]) or before [[QR Platform]] depends on the service ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table|ADR-007]]).

## Links

- [[URL Shortener - Free Database Hosting Research|Free database hosting research]] (2026-12-22): 19 hosts checked; it recommended Aiven instead of Neon, and Aniki chose Aiven
- [[URL Shortener - Brief]] · [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis|ADR-002]] (what runs) · [[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]] (click records)
