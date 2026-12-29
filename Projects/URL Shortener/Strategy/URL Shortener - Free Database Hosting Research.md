---
type: research
project: "[[URL Shortener]]"
status: superseded
owner: Aniki
version: 0.3
created: 2026-12-22
updated: 2026-12-29
tags: [url-shortener, research, hosting, postgresql]
---
# URL Shortener - Free Database Hosting Research

| | |
| --- | --- |
| **Status** | Superseded · version 0.3 · Aniki chose Aiven on 2026-12-22, then dropped free hosting for a VPS on 2026-12-29 ([[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare\|ADR-013]]) |
| **Owner** | Aniki |
| **Upstream** | Aniki's request on 2026-12-22 to look at free database hosts beyond the well-known ones · [[URL-ADR-004 - Host version 1 for free on Vercel, Render, Neon and Upstash\|ADR-004]] (named Neon; superseded) |
| **Downstream** | [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]] · [[URL Shortener - Brief#Open questions\|Brief open question 12]] · [[URL-110]] · [[URL Shortener - Data Protection Impact Assessment\|DPIA]] (processors and regions) |
| **Researched** | 2026-12-22, on each provider's own pricing and documentation pages unless a line says otherwise. Words in quotation marks are the provider's. "Not stated" means the pages read don't say |

## 1. Verdict

**Recommendation: put PostgreSQL on Aiven's free plan instead of Neon, and keep Neon as the fallback.**

**Decision, 2026-12-22:** Aniki chose Aiven. [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]] replaces ADR-004 with that change.

- Aiven's free PostgreSQL is a small server that stays on: 1 CPU, 1 GB of memory, 1 GB of storage, a backup, no credit card, and no monthly allowance of hours or queries.
- Neon's free plan runs at most 400 hours a month, and a month has 720 to 744. Click records alone can use that up (section 2).
- Both are standard PostgreSQL, so moving between them changes a connection string and no code.
- Aiven's weak point: it powers off free services that look unused, and powering one on again is done by hand. Aiven doesn't publish how long "unused" is (open question 1).

19 database hosts were checked. Five can run this service for free, with no card, on standard PostgreSQL: Aiven, Prisma Postgres, Supabase, Layerbase and Neon. Two more might, each with one point unverified: Nile and alwaysdata. Twelve are ruled out (section 4).

## 2. What the database has to do

| Need | Why |
| --- | --- |
| Standard PostgreSQL through a normal connection string | The API uses EF Core ([[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis\|ADR-002]]), and the same code runs against the local PostgreSQL container under Aspire (NFR-001) |
| No monthly allowance that ordinary traffic uses up | Every click writes one record. A cap that clicks can reach stops link creation and statistics for the rest of the month |
| Comes back by itself after idle time | Nobody is on call for a learning project |
| No card, no expiry | NFR-006 |
| A backup | A lost database means every short link is dead |
| Terms that allow a public, non-commercial service | Version 1 is public and earns nothing |

**Why Neon's allowance is a problem.** Neon's free plan gives 100 CU-hours per project, which Neon describes as "0.25 CU compute … for 400 hours/month". Compute suspends after 5 minutes idle, and the free plan can't turn that off. So one database call on its own costs at least 5 minutes, and 400 hours is 4,800 such calls. A steady trickle of clicks keeps the database on all day and uses the 400 hours in about 17 days (400 ÷ 24). After that, compute stays suspended until the next month ([neon.com/pricing](https://neon.com/pricing), [Neon plans](https://neon.com/docs/introduction/plans), read 2026-12-21 and 2026-12-22).

## 3. Hosts that fit

| Host | Free plan | When idle | Monthly cap | Backup | Card | Main risk |
| --- | --- | --- | --- | --- | --- | --- |
| **Aiven** (chosen) | 1 CPU, 1 GB memory, 1 GB storage, one dedicated node; "you can use it indefinitely free of charge" | Stays on. Powered off when there is "no continuative activity", or "no initial usage within the first few hours"; a notice is sent first; powering on is manual | None stated | "Single backup only for disaster recovery"; how long it is kept is not stated | No | The power-off rule has no published time limit. At most 20 connections and no pooling. No SLA |
| **Prisma Postgres** | 2 GB storage; "Free tier with no time limit" | "It has no cold starts" | 200,000 operations; one SQL statement is one operation. At the cap, "its databases stop accepting queries until the next calendar month or an upgrade" | "Not available"; point-in-time recovery 12 hours | No | Every statement counts, including health checks and transaction commands |
| **Supabase** | 500 MB database, shared CPU, 500 MB memory, 2 projects | Stays on. "Free projects are paused after 1 week of inactivity"; resuming is manual, possible "for up to 1 year" | None on compute; 5 GB egress | "Not included" | Not stated | No backup. A quiet week pauses it. Direct connections are IPv6; IPv4 goes through the pooler |
| **Layerbase** | 5 GB storage, shared CPU, 2 databases, "no expiry date" | Sleeps "after 15 minutes without connections"; wakes on connect in "roughly 1 to 5 seconds" | None on compute; 10 GB of traffic per 24 hours | One manual backup slot, nothing scheduled | No | Young company: formed 2025-07-15, cloud "running since February 2026". "The Free plan is for personal and non-commercial projects". A database asleep for 14 days is archived |
| **Neon** (ADR-004, replaced) | 1 GB storage, 0.25 CU | Suspends after 5 minutes; wakes by itself, "typically within a few hundred milliseconds" | 100 CU-hours, which is 400 hours of compute | Restore window of up to 6 hours | No | The 400 hours (section 2) |

Might fit, with one point unverified:

| Host | Free plan | When idle | Monthly cap | Backup | Card | Unverified point |
| --- | --- | --- | --- | --- | --- | --- |
| **Nile** | 1 GB storage, 500 connections; "No pauses, always available" | "the db never pauses" | 50 million "query tokens"; what one query costs is not stated | Not on the free plan ("Coming soon") | Not stated | It is PostgreSQL 15 reshaped for multi-tenant apps: no `CREATE FUNCTION` or `CREATE TRIGGER`, sequences only on shared tables. The documented migration tools are Prisma, Drizzle, Alembic and Django; EF Core isn't among them |
| **alwaysdata** | 1 GB disk, 256 MB memory, ¼ CPU, "available for life"; PostgreSQL 16 to 18 | Not stated | Not stated | "3 days of backups" | Not stated | The pages read don't say that PostgreSQL accepts connections from outside alwaysdata; the only example goes through SSH. The plan is described as "For personal needs" |

**Why Aiven first.** It is the only host here with no allowance to run out, a backup, and no card. When a powered-off service is powered on, "The latest time-based backup is restored"; a service left off for more than 180 days is deleted. Aiven's general rule is "If there are no backups, all service data is lost", and its pages don't say how long the free plan's backup is kept (open question 6). Aiven also reserves the right to "Change the cloud provider, region, or configuration at any time", and allows one free service of each type per organisation.

**Why the others come after.**
- **Prisma Postgres** is the second choice. Its cap counts statements, not hours, so quiet days cost nothing, and it never sleeps. 200,000 statements a month is about 6,600 a day, shared between click records, link creation, statistics and health checks. The free plan has no backup.
- **Supabase** has half the storage, no backup, and a documented one-week pause.
- **Layerbase** is the closest to Aiven on paper (no allowance, wakes by itself, 5 GB), but the company is under two years old and its terms reserve the free plan for non-commercial use.
- **Neon** stays the fallback: it works until the 400 hours are used.

## 4. Ruled out

| Host | Why |
| --- | --- |
| Lyngbak (formerly Miget) | One free resource of 0.1 CPU, 256 MB and 1 GB "forever", but "Creating a free resource requires a saved payment card". It sleeps after 15 minutes, and after 44 days asleep "The add-ons are permanently deleted, databases included". No backups on free compute |
| Northflank | The free sandbox is "Always on, no sleeping" with one database, but "A valid payment method is required"; sizes are not stated |
| Koyeb | Free database compute time is "5 hours" a month, and it sleeps after 5 minutes |
| Clever Cloud | "DEV plan is free, for testing purposes only", with "no backups, extensions nor SLA" |
| YugabyteDB Aeon | "free to start", then "After the trial ends, you will need to subscribe" |
| CockroachDB Cloud | "30-day free trial with $400 in credit". The monthly free allowance in its documentation is for organisations that pay by card |
| Xata | Its pricing page says it "recently joined ClickHouse" and lists no plans |
| Filess.io | "two databases of 10 MB each" |
| Render PostgreSQL | The free database expires 30 days after creation (already in ADR-004) |
| Railway | Third-party reviews say its free offer is a one-time trial that needs a card. Railway's own page was not read |
| Azure SQL Database free offer | SQL Server, not PostgreSQL, so ADR-002 would change. "100,000 vCore seconds" a month (about 28 vCore-hours), pauses when idle, needs an Azure subscription |
| Oracle Cloud Always Free | No free PostgreSQL service: its free databases are Autonomous Database, NoSQL and MySQL HeatWave. Its free virtual machines are a different idea (section 5) |

**Not checked:** databases that aren't PostgreSQL, such as SQLite-based services (Turso, Cloudflare D1), MySQL hosts and MongoDB Atlas. Choosing one would mean changing ADR-002.

## 5. Other findings

### Redis hosts

| Host | Free plan |
| --- | --- |
| Upstash (ADR-004) | 500,000 commands a month, 250 MB, 1 database. What happens above the limit on the free plan is not stated |
| Aiven for Valkey | 1 GB memory with "`maxmemory` set to 50%", backups, one per organisation, same power-off rule as Aiven's PostgreSQL. No command cap stated. Valkey is the open-source fork of Redis; the free-plan page doesn't state which clients work, and no connection limit is given |
| Redis Cloud | "30 MB single DB"; no command cap stated |
| Dragonfly Cloud | No free plan: "Starting at $36/month" |

Upstash's 500,000 commands is the limit behind ADR-004's "few hundred thousand redirects a month". Aiven for Valkey has no such cap, but nothing was tested. Keep Upstash, and test Valkey only if the command cap is reached.

### A free server instead of a free database

Oracle Cloud's Always Free tier includes virtual machines "for the life of the account": an Ampere A1 allowance "equivalent to 2 OCPUs and 12 GB of memory", two small AMD machines (1/8 OCPU and 1 GB each) and 200 GB of disk. That is enough to run the whole system with Docker Compose. This is the path [[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy|ADR-003]] describes, rejected for version 1 because Aniki has no server.

- Sign-up asks for a credit card as "payment verification". Oracle says "your credit card won't be charged unless you elect to upgrade your cloud account", and "You might see a small, temporary charge".
- "Idle Always Free compute instances may be reclaimed by Oracle." Idle means CPU, network and memory each under 20% over 7 days, which a quiet shortener would be. Whether reclaimed means stopped or deleted is not stated.
- It is a server to secure and patch.

Not for the 2027-01-01 date. Worth a look afterwards, because it would bring `aspire deploy` back into the project.

### alwaysdata also runs .NET

alwaysdata's help lists .NET "Versions 5.0, 6.0, 8.0, and 10.0"; .NET 11, which this project uses, is not listed. Its free plan might one day host the API and the database together. Not pursued.

## 6. What choosing Aiven changes

- ADR-004 is superseded by ADR-008. The home note, the Brief, the DPIA, the threat model, epic E03, six stories and the proposed ADRs now name Aiven. ADR-003 (rejected) and ADR-005 (accepted) are closed records and still link ADR-004.
- The API's connection pool must stay under Aiven's 20 connections, because there is no pooler.
- The DPIA's list of processors and regions changes (open question 2).
- The threat model's open question 3 (Neon's backups) is replaced by Aiven's single backup. An export kept outside the provider is still worth having.
- Click records no longer use up a compute allowance.
- First step, about an hour (estimate): create the service, note its cloud and region, run the EF Core migrations against it, and restore its backup once.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | How long without activity before Aiven powers off a free service, and what counts as activity (connections, queries, console visits)? Aiven's pages don't say | Aniki | Before the public launch |
| 2 | Which cloud and region does a free Aiven service get, and can it be chosen? Aiven's pricing page says "Cannot select a specific cloud or region"; its free PostgreSQL page says "Selected cloud regions around the world" | Aniki | [[URL-110]]; DPIA |
| 3 | Can the API on Render run in a region close to the Aiven service? | Aniki | [[URL-110]] |
| 4 | Only if alwaysdata is considered: does its free plan accept PostgreSQL connections from outside? | Aniki | Not needed for version 1 |
| 5 | Only if Nile is considered: how many query tokens does a simple query use, and do EF Core migrations run on it? | Aniki | Not needed for version 1 |
| 6 | How long is the free plan's backup kept, and can Aniki restore it himself? Aiven's backup page lists retention for paid plans only (same as [[URL Shortener - Threat Model\|threat model]] open question 3) | Aniki | [[URL-110]] |

## Sources

All read 2026-12-22.

- Aiven: [free PostgreSQL plan](https://aiven.io/docs/products/postgresql/concepts/pg-free-tier) · [free Valkey plan](https://aiven.io/docs/products/valkey/concepts/valkey-free-tier) · [powering services off and on](https://aiven.io/docs/platform/concepts/service-power-cycle) · [free PostgreSQL page](https://aiven.io/free-postgresql-database) · [pricing](https://aiven.io/pricing?product=pg) · [PostgreSQL backups](https://aiven.io/docs/products/postgresql/concepts/pg-backups) · [terms](https://aiven.io/terms) · [data processing addendum](https://aiven.io/dpa)
- Prisma Postgres: [pricing](https://www.prisma.io/pricing) · [overview](https://www.prisma.io/docs/postgres/introduction/overview)
- Supabase: [pricing](https://supabase.com/pricing) · [free project pausing](https://supabase.com/docs/guides/platform/free-project-pausing) · [connecting to PostgreSQL](https://supabase.com/docs/guides/database/connecting-to-postgres)
- Layerbase: [PostgreSQL](https://layerbase.com/db/postgresql) · [pricing](https://layerbase.com/pricing) · [about](https://layerbase.com/about) · [acceptable use](https://layerbase.com/acceptable-use)
- Neon: [pricing](https://neon.com/pricing) · [plans](https://neon.com/docs/introduction/plans)
- Nile: [pricing](https://www.thenile.dev/pricing) · [PostgreSQL compatibility](https://www.thenile.dev/docs/postgres/postgres-compatibility)
- alwaysdata: [pricing](https://www.alwaysdata.com/en/pricing/) · [PostgreSQL](https://help.alwaysdata.com/en/docs/web-hosting/databases/postgresql/) · [.NET](https://help.alwaysdata.com/en/docs/web-hosting/languages/dotnet/)
- Lyngbak: [pricing](https://lyngbak.com/pricing) · [free tier](https://docs.lyngbak.com/pricing/free-tier)
- Northflank: [pricing](https://northflank.com/pricing)
- Koyeb: [pricing](https://www.koyeb.com/pricing) · [databases](https://www.koyeb.com/docs/databases)
- Clever Cloud: [pricing](https://clever.cloud/pricing/)
- YugabyteDB: [pricing](https://www.yugabyte.com/pricing/)
- CockroachDB: [pricing](https://www.cockroachlabs.com/pricing/)
- Xata: [pricing](https://xata.io/pricing)
- Filess.io: [free PostgreSQL hosting](https://filess.io/free-postgresql-hosting/)
- Azure SQL Database: [free offer](https://learn.microsoft.com/en-us/azure/azure-sql/database/free-offer)
- Oracle Cloud: [Always Free resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm) · [sign-up](https://docs.oracle.com/en-us/iaas/Content/GSG/Tasks/signingup_topic-Sign_Up_for_Free_Oracle_Cloud_Promotion.htm)
- Redis hosts: [Upstash pricing](https://upstash.com/docs/redis/overall/pricing) · [Redis Cloud pricing](https://redis.io/pricing/) · [Dragonfly pricing](https://www.dragonflydb.io/pricing)
- Third-party lists used only to find candidates: [Koyeb's 2026 list](https://www.koyeb.com/blog/top-postgresql-database-free-tiers-in-2026) · [selfhost.dev](https://selfhost.dev/blog/best-free-postgresql-hosting/) · [dev.to](https://dev.to/abhijais1/free-postgres-hosting-in-2026-every-free-tier-and-where-each-one-stops-2490)

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-22 | First version, researched with Claude at Aniki's request |
| 0.2 | 2026-12-22 | Aniki chose Aiven; ADR-008 supersedes ADR-004. Added from Aiven's pages: the "first few hours" power-off rule, the unstated backup retention (open question 6), the terms and addendum |
| 0.3 | 2026-12-29 | Superseded: Aniki has a VPS and dropped free hosting ([[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare\|ADR-013]]) |
