---
type: design-doc
project: "[[QR Platform]]"
doc: DD-001
status: in-review
version: 1.2
owner: Aniki
created: 2026-11-04
updated: 2026-12-29
tags: [qr-platform, design-doc]
---
# QR Platform - DD-001 System Architecture

| | |
| --- | --- |
| **Status** | In review |
| **Author** | Aniki |
| **Reviewers** | Wanted: one experienced .NET or SRE reviewer outside the project |
| **Implements** | [[QR Platform - PRD]] (all requirements); the other design docs refine parts of this one |
| **Related** | [[QR Platform - Decision Log\|Decisions]] · [[QR Platform - Glossary\|Glossary]] |

> This is the parent design doc. It fixes the system's shape: components, boundaries, data ownership and shared mechanisms. Each major subsystem has its own design doc: [[QR Platform - DD-002 Redirect Service|DD-002 Redirect service]] · [[QR Platform - DD-003 Web Client and QR Engine|DD-003 Web client and QR engine]] · [[QR Platform - DD-004 Scan Analytics and Privacy|DD-004 Scan analytics]] · [[QR Platform - DD-005 Identity and Access|DD-005 Identity and access]] · [[QR Platform - DD-006 Infrastructure and Deployment|DD-006 Infrastructure]] · [[QR Platform - DD-007 Trust and Safety|DD-007 Trust and safety]].

## 1. Context and scope

The platform has three very different workloads. **Tool traffic** (generating, designing, scanning) is CPU work that can run entirely in the visitor's browser. **Management traffic** (accounts, codes, pages, analytics dashboards) is ordinary CRUD with low volume. **Redirect traffic** is high-volume, read-only and long-lived: a code printed today must still resolve in five years. The architecture separates these so the cheap, critical path (redirects) never depends on the complex one (management), and so the expensive path (rendering) costs the server nothing.

It must run on one VPS (4 vCPU, 8 GB RAM, 145 GiB disk), be built and operated by one person, and move to bigger infrastructure later without a rewrite.

## 2. Goals and non-goals

**Goals**

| Goal | What it means for the architecture |
| --- | --- |
| Codes never break | Redirects run in their own process, read from cache, survive dashboard, worker and database outages ([[QR-ADR-006 - Limits on creation never on scans\|ADR-006]]) |
| Free means cheap to run | Generation, design and bulk work happen in the browser; the server stores and redirects |
| One developer | Modular monolith, few moving parts; frontend and backend in separate repositories and stacks so each deploys and fails on its own ([[QR-ADR-002 - Modular monolith on ASP.NET Core\|ADR-002]], [[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend\|ADR-019]]) |
| Privacy first | Raw IPs never stored; owner analytics and platform analytics in separate schemas ([[QR-ADR-009 - Privacy-first analytics with opt-in tracking\|ADR-009]]) |
| Migrate without rewrite | Storage, queues, cache and email behind interfaces; all state in PostgreSQL or object storage ([[QR-ADR-004 - Contabo VPS first, migrate when funded\|ADR-004]]) |

**Hard constraints:** one Contabo VPS (4 vCPU, 8 GB RAM, 145 GiB disk, Ubuntu 24.04) · brand and domains undecided, so every domain is configuration · no payments handled by the platform.

**Performance targets (to confirm with load tests on the VPS):** redirect p95 under 20 ms at the origin on a cache hit, at least 1,000 redirects per second sustained · dashboard API p95 under 200 ms · public tool pages usable on a mid-range Android over 4G (under 200 KB of JavaScript for the generator page).

**Non-goals**
- Multi-region or active-active deployment (single region until [[QR Platform - Roadmap|M8]]).
- Microservices, service mesh, Kubernetes.
- Real-time collaborative editing.
- Server-side rendering of QR images before the public API (M5).

## 3. System overview

Three independent Docker Compose stacks on the VPS, each with its own repository, images, deploy and restart cycle ([[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend|ADR-019]]). A broken frontend deploy cannot take down redirects or the API, and a backend deploy never restarts the website.

```mermaid
flowchart TB
  subgraph Internet
    U[Visitors and users]
    SC[Scanners]
  end
  CF[Cloudflare<br/>DNS, TLS, DDoS, cache]
  U --> CF
  SC --> CF
  CF --> NG
  subgraph EDGE["Stack: edge (qr-platform-infra)"]
    NG[nginx]
    UK[uptime-kuma]
  end
  subgraph FE["Stack: frontend (qr-platform-frontend)"]
    WEB[web<br/>Next.js]
  end
  subgraph BE["Stack: backend (qr-platform-backend)"]
    API[api<br/>ASP.NET Core]
    RED[redirect<br/>ASP.NET Core minimal]
    WK[worker<br/>.NET Worker Service]
    PG[(PostgreSQL)]
    RD[(Redis)]
    FS[(Files volume)]
  end
  NG -->|APP_DOMAIN| WEB
  NG -->|API_DOMAIN| API
  NG -->|SHORT_DOMAIN| RED
  WEB -->|HTTP via qrp-edge network| API
  API --> PG
  API --> RD
  RED --> RD
  RED -.->|cache miss| PG
  WK --> PG
  WK --> RD
  API --> FS
  WK --> FS
  WK --> GSB[Google Safe Browsing]
  PG -.->|nightly host backup, encrypted| OFF[(Off-site backups)]
```

| Stack | Container | Role | Public |
| --- | --- | --- | --- |
| edge | `nginx` | TLS origin, routing by host, rate limits | Yes (Cloudflare IPs only) |
| edge | `uptime-kuma` | Uptime checks and alerts | Admin only, behind auth |
| frontend | `web` | Next.js: marketing, public tools, docs, dashboard UI | Via Nginx |
| backend | `api` | ASP.NET Core: all modules, REST API, auth | Via Nginx |
| backend | `redirect` | Short links, link-in-bio pages, system pages (paused, expired, deleted, consent, password, warning) | Via Nginx |
| backend | `worker` | Outbox, scan ingestion, aggregation, URL checks, expiry, exports, retention, cache projection | No |
| backend | `migrator` | One-shot EF Core migration bundle before each backend deploy | No |
| backend | `postgres` | System of record | No |
| backend | `redis` | Route cache, scan stream, rate-limit counters | No |

The only thing the stacks share is an external Docker network, `qrp-edge`, created once by the infra repository. `nginx`, `web`, `api` and `redirect` join it; PostgreSQL, Redis and the worker never do, so the frontend stack has no path to the database at all.

### 3.1 Domains

Three hostnames from two registrable domains, all from configuration ([[QR-ADR-015 - Separate short domain for redirects and user content|ADR-015]]):

| Setting | Example | Serves |
| --- | --- | --- |
| `APP_DOMAIN` | `qrplatform.example` | Website, tools, dashboard |
| `API_DOMAIN` | `api.qrplatform.example` | REST API (same site as the app, so auth cookies work) |
| `SHORT_DOMAIN` | `qrp.example` (separate registrable domain) | Dynamic code redirects, link-in-bio and landing pages |

User-generated content lives only on `SHORT_DOMAIN`, a different site from the dashboard, so a malicious page can never read dashboard cookies. Keeping it short also makes the encoded URL shorter, which means a less dense, easier-to-scan code.

## 4. Repositories and code structure

Three Git repositories ([[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend|ADR-019]]):

| Repository | Contains | Publishes |
| --- | --- | --- |
| `qr-platform-backend` | .NET solution, Dockerfiles, backend `compose.yaml`, k6 load tests | Images `qrp-api`, `qrp-redirect`, `qrp-worker`, `qrp-migrator`; the OpenAPI document per release |
| `qr-platform-frontend` | Next.js app and its packages, Dockerfile, frontend `compose.yaml` | Image `qrp-web`; npm package `@qrp/qr-engine` (GitHub Packages, private) with its JSON Schemas |
| `qr-platform-infra` | Edge stack (Nginx, Uptime Kuma), host scripts (backup, restore, firewall, provisioning), runbooks | Nothing; applied to the server |

### 4.1 Backend repository

```text
qr-platform-backend/
├─ QrPlatform.sln
├─ src/
│  ├─ Hosts/
│  │  ├─ QrPlatform.Api/            # composes all modules, REST endpoints
│  │  ├─ QrPlatform.Redirect/       # minimal host: redirect + system pages
│  │  ├─ QrPlatform.Worker/         # background services
│  │  └─ QrPlatform.Migrator/       # EF Core migration bundle entry point
│  ├─ BuildingBlocks/
│  │  ├─ QrPlatform.SharedKernel/   # Result, errors, ids, clock, base entities
│  │  ├─ QrPlatform.Infrastructure/ # EF base, outbox, Redis, storage, email abstractions
│  │  └─ QrPlatform.Rendering/      # Razor components for pages and system pages
│  └─ Modules/
│     ├─ Accounts/   ├─ Codes/    ├─ Routing/
│     ├─ Pages/      ├─ Analytics/├─ Safety/
│     ├─ Files/      ├─ Jobs/     └─ Platform/
├─ contracts/
│  └─ qr-engine/<version>/          # JSON Schemas copied from the published @qrp/qr-engine
├─ tests/
│  ├─ Modules.*.Tests/              # unit tests per module
│  ├─ QrPlatform.IntegrationTests/  # Testcontainers: PostgreSQL + Redis
│  └─ QrPlatform.ArchitectureTests/ # enforce module boundaries
├─ deploy/ (compose.yaml, compose.dev.yaml, deploy.sh, .env.example)
├─ loadtests/ (k6)
└─ .github/workflows/
```

### 4.2 Frontend repository

```text
qr-platform-frontend/                 # pnpm workspace
├─ apps/web/                          # Next.js app
├─ packages/
│  ├─ qr-engine/                      # encode, render, validate, decode; published as @qrp/qr-engine
│  ├─ api-client/                     # generated from a pinned backend OpenAPI version
│  └─ ui/                             # design system components
├─ deploy/ (compose.yaml, deploy.sh, .env.example)
└─ .github/workflows/
```

### 4.3 Contracts between the repositories

| Contract | Owner | How the other side consumes it | Change rule |
| --- | --- | --- | --- |
| REST API (`/v1`) | Backend | Backend CI attaches `openapi.json` to each release; the frontend pins a version in `api-client/openapi.version` and regenerates | Additive only within `v1`; breaking changes need `v2` |
| QR payload and design schemas | Frontend (`qr-engine`) | Backend copies the JSON Schemas of a pinned `@qrp/qr-engine` version into `contracts/` and validates stored payloads and designs against them | Semver; a new schema version must accept all documents the previous one did |
| Rendering for the public API (P5) | Frontend (`qr-engine`) | The backend's Node render sidecar installs the published package | Same semver rule |

**Release order for a feature that spans both:** backend first (additive endpoint, behind a feature flag if needed), then frontend. Either side can be rolled back alone.

### 4.4 Inside a module

Each module is three projects; only `Contracts` may be referenced by other modules.

```text
Modules/Codes/
├─ QrPlatform.Modules.Codes.Contracts/      # public interfaces, DTOs, integration events
├─ QrPlatform.Modules.Codes/                # domain, application services, endpoints
└─ QrPlatform.Modules.Codes.Infrastructure/ # DbContext (schema "codes"), repositories
```

Rules, enforced by `ArchitectureTests` (NetArchTest):
- A module never references another module's internal or infrastructure project.
- Each module owns one PostgreSQL schema and its own `DbContext`; no cross-schema joins in code. Reads across modules go through `Contracts` interfaces; writes across modules go through integration events, except the synchronous route and account-deletion paths in [[QR-ADR-021 - Synchronous route and deletion writes across modules|ADR-021]]: the calling module invokes Routing's contract inside its own transaction, and Routing writes its own schema.
- Hosts are the only place modules are composed.
- No MediatR (licence changed to commercial in 2025); plain application services with explicit interfaces, and a small in-house dispatcher for integration events.

## 5. Modules and data ownership

| Module | Schema | Owns | First priority |
| --- | --- | --- | --- |
| **Accounts** | `accounts` | Users (ASP.NET Core Identity), external logins, 2FA, sessions, API keys, data export, account deletion | P2 |
| **Codes** | `codes` | Saved codes (static and dynamic), designs, folders, tags, destination history, redirect rules, templates | P2 |
| **Routing** | `routing` | Short ID registry (incl. tombstones), custom slugs, route projection read by the redirect host | P2 |
| **Pages** | `pages` | Link-in-bio and landing pages, blocks, themes, slugs | P2 |
| **Analytics** | `analytics` | Scan events (short-lived), daily and hourly aggregates, page click aggregates, exports | P2 |
| **Safety** | `safety` | URL reputation checks, reports, abuse rules and flags, fair-use counters, admin takedowns | P2 |
| **Files** | `files` | Uploads metadata, quotas; content on the files volume behind `IFileStorage` | P3 |
| **Jobs** | `jobs` | User-triggered long jobs (exports, bulk server work), status and results | P2 |
| **Platform** | `platform` | Platform metrics, feature flags, costs and donations ledger for the transparency page, audit log | P1 |

P1 needs almost no backend: public tools run in the browser. The backend in P1 is limited to the Platform module (tool usage counters, costs page data) and health checks.

### 5.1 Module interaction

```mermaid
flowchart LR
  ACC[Accounts] -- UserDeleted --> COD[Codes]
  ACC -- UserDeleted --> PAG[Pages]
  ACC -- UserDeleted --> ANA[Analytics]
  ACC -. tombstone and cut-off via contract (ADR-021) .-> ROU
  COD -- DynamicCodeCreated / DestinationChanged / StatusChanged --> ROU[Routing]
  PAG -- PagePublished / PageUnpublished --> ROU
  COD -- DestinationChanged --> SAF[Safety]
  PAG -- PagePublished --> SAF
  SAF -- DestinationBlocked / Unblocked --> ROU
  ROU -- RouteProjected --> CACHE[(Redis route cache)]
```

Events are written to the publishing module's `outbox` table in the same transaction as the change, then delivered by the worker (§8). Delivery is at-least-once, so every handler is idempotent.

Account deletion uses a synchronous Routing contract call for the tombstone and redirect cut-off before the response; its `UserDeleted` event deletes the other modules' rows and files ([[QR Platform - DD-005 Identity and Access#3.5 Account deletion|DD-005 §3.5]], [[QR-ADR-021 - Synchronous route and deletion writes across modules|ADR-021]]).

## 6. Data model

PostgreSQL 18. Conventions:
- Primary keys `uuid` v7 (`Guid.CreateVersion7()`), time-ordered so indexes stay compact.
- `snake_case` names, `timestamptz` in UTC, `created_at` / `updated_at` on every table.
- Soft limits and flags as rows or configuration, never hard-coded.
- JSON documents (`jsonb`) only for content that is rendered as a whole (designs, page blocks, rule sets); anything queried or filtered gets real columns.

### 6.1 Core entities

```mermaid
erDiagram
  USER }o--o{ WORKSPACE : "member of"
  WORKSPACE ||--o{ CODE : owns
  WORKSPACE ||--o{ FOLDER : owns
  WORKSPACE ||--o{ PAGE : owns
  FOLDER ||--o{ CODE : contains
  CODE ||--o{ DESTINATION_VERSION : history
  CODE ||--o{ REDIRECT_RULE : routes
  SHORT_ID ||--o| CODE : "points to"
  SHORT_ID ||--o| PAGE : "points to"
  CODE ||--o{ SCAN_DAILY : aggregates
  SHORT_ID ||--o{ SCAN_EVENT : records
  CODE ||--o{ URL_CHECK : checked
  SHORT_ID ||--o{ REPORT : reported
```

### 6.2 Tables (initial)

**`routing.short_ids`** — the permanent registry ([[QR-ADR-007 - Short IDs are never reused|ADR-007]])

| Column | Type | Notes |
| --- | --- | --- |
| `short_id` | `varchar(32)` PK | 7-char base62 random, or a custom slug |
| `kind` | `smallint` | 1 code, 2 page, 3 slug alias |
| `target_id` | `uuid` null | Code or page id; null once tombstoned |
| `status` | `smallint` | 1 active, 2 tombstone |
| `created_at`, `tombstoned_at` | `timestamptz` | |

A tombstone keeps only the ID and dates. Inserting a new ID uses `INSERT … ON CONFLICT DO NOTHING` and retries on collision, so a tombstoned ID can never be reissued.

**`routing.routes`** — denormalized projection read by the redirect host on cache miss

| Column | Type | Notes |
| --- | --- | --- |
| `short_id` | PK | |
| `mode` | `smallint` | 1 direct redirect, 2 interstitial (password, consent, warning), 3 page render, 4 system page |
| `destination` | `text` null | Default destination |
| `rules` | `jsonb` null | Compiled rule set ([[QR Platform - DD-002 Redirect Service|DD-002]]) |
| `page_ref` | `uuid` null | For mode 3 |
| `state` | `smallint` | active, paused, expired, blocked, deleted |
| `flags` | `integer` | Bit flags: opt-in GPS, opt-in pixels, password, analytics off, safety warning (DD-007 §4.4) |
| `version` | `bigint` | Increments on every change; used for cache invalidation |

**`codes.codes`**

| Column | Type | Notes |
| --- | --- | --- |
| `id` | `uuid` PK | |
| `workspace_id` | `uuid` | Owning workspace ([[QR Platform - DD-005 Identity and Access|DD-005]]); no FK across schemas |
| `folder_id` | `uuid` null | |
| `kind` | `smallint` | static, dynamic |
| `content_type` | `varchar(40)` | `url`, `wifi`, `vcard`, `whatsapp`, … |
| `payload` | `jsonb` | Type-specific content, validated by the `qr-engine` schema |
| `design` | `jsonb` | Design document ([[QR Platform - DD-003 Web Client and QR Engine|DD-003]]) |
| `name`, `notes` | `text` | |
| `status` | `smallint` | active, paused, archived |
| `starts_at`, `expires_at` | `timestamptz` null | Scheduling |
| `owner_scan_limit` | `integer` null | Owner-chosen expiry by scan count (coupons). Never set by the platform |
| `password_hash` | `text` null | ASP.NET Core `PasswordHasher` |
| `tracking_flags` | `integer` | Opt-in GPS, opt-in pixels |
| `pixel_config` | `jsonb` null | Owner's pixel IDs, only when opted in |
| `short_id` | `varchar(32)` null | For dynamic codes |
| `xmin` | system column | Optimistic concurrency token (Npgsql maps it with `IsRowVersion` on a `uint` property) |

**`codes.destination_versions`** — every destination change, for history and rollback.
**`codes.redirect_rules`** — ordered rules per code; compiled into `routing.routes.rules` on change.
**`codes.folders`**, **`codes.tags`**, **`codes.code_tags`**, **`codes.templates`**.

**`pages.pages`** (`id`, `workspace_id`, `short_id`, `title`, `theme jsonb`, `blocks jsonb`, `seo jsonb`, `status`, `published_version`) and **`pages.page_versions`** for draft/publish.

**`analytics.scan_events`** — raw events, **partitioned by day**, dropped after the retention window (default 30 days, configuration):

| Column | Type | Notes |
| --- | --- | --- |
| `occurred_at` | `timestamptz` | Partition key |
| `short_id` | `varchar(32)` | |
| `country` | `char(2)` null | Derived from IP in the redirect host; IP discarded |
| `device`, `os`, `browser` | `smallint` | Categories, not raw user agents |
| `visitor_hash` | `bytea` null | Daily-salted hash ([[QR Platform - DD-004 Scan Analytics and Privacy|DD-004]]); null when the daily salt is unavailable; unusable after the salt is destroyed |
| `rule_id` | `uuid` null | Which redirect rule matched |
| `latitude`, `longitude` | `numeric(8,5)` null | Only with opt-in GPS and scanner consent |
| `referrer_host` | `varchar(255)` null | Host only, never the full URL |

**`analytics.scan_daily`** (`short_id`, `day`, `country`, `device`, `os`, `browser`, `scans`, `unique_visitors`) — kept as long as the code exists. **`analytics.page_clicks_daily`** for link-in-bio clicks.

**`safety.url_checks`**, **`safety.reports`**, **`safety.flags`**, **`safety.fair_use_counters`** (also mirrored in Redis for speed).

**`accounts.*`** — ASP.NET Core Identity tables in schema `accounts`, plus `api_keys` (`prefix`, `hash`, `scopes`, `last_used_at`) and `deletion_requests`.

**`platform.tool_usage_daily`**, **`platform.ledger_entries`** (date, kind donation/expense, category, amount, currency, fee, source, verified), **`platform.audit_log`**, **`platform.feature_flags`**.

**Every module:** `outbox_messages` (`id`, `type`, `payload jsonb`, `occurred_at`, `processed_at`, `attempts`, `error`) and `inbox_messages` (`message_id`, `handler`) for idempotent handling.

Subsystem-specific details: short IDs and routes in [[QR Platform - DD-002 Redirect Service|DD-002]], scan tables and retention in [[QR Platform - DD-004 Scan Analytics and Privacy|DD-004]], identity tables and deletion in [[QR Platform - DD-005 Identity and Access|DD-005]].

## 7. Shared mechanisms

### 7.1 Background processing

One `worker` host, several `BackgroundService`s:

| Service | Trigger | Job |
| --- | --- | --- |
| `OutboxDispatcher` | Poll every 1 s | Deliver integration events from every module's outbox |
| `RouteProjector` | Routing events | Update `routing.routes`, Redis `route:*`, publish invalidation |
| `ScanIngestor` | Redis stream | Insert scan events, update aggregates |
| `UrlSafetyChecker` | Events + schedule | Check new destinations, re-check active ones every 7 days and on scan spikes |
| `ScheduleRunner` | Every minute | Activate scheduled codes, expire codes, apply scheduled destination changes |
| `JobRunner` | `jobs.jobs` queue | Exports, account data export, server-side bulk (P5) |
| `RetentionJanitor` | Nightly | Drop old partitions, purge deleted-account leftovers, clean expired uploads |
| `UsageFlusher` | Every 5 min | Flush platform counters |

**Queue:** user-triggered jobs live in `jobs.jobs` and are claimed with `SELECT … FOR UPDATE SKIP LOCKED`, with attempts, back-off and a dead-letter state ([[QR-ADR-017 - PostgreSQL outbox and job queue|ADR-017]]). No Hangfire until scheduling needs outgrow this.

### 7.2 Redis usage

| Key / structure | Purpose | Lifetime |
| --- | --- | --- |
| `route:{key}` hash | Route cache for the redirect host | 7-day TTL, refreshed on read |
| `route-invalidated` pub/sub | Clear in-process caches | — |
| `scans` stream | Scan events awaiting ingestion | Trimmed to about 1M entries |
| `scans:{key}` counter | Scan-number rules and owner scan limits | No TTL; rebuilt from `scan_daily` if lost |
| `salt:{yyyyMMdd}` | Visitor hash salt, created with `SET NX` and cached in redirect process memory (DD-004 §3.2) | 25 hours |
| `rl:*` | Fair-use and rate-limit counters | Window length |
| `usage:*` | Platform tool counters | Until flushed |

Configuration: `maxmemory 512mb`, `maxmemory-policy volatile-lru` (only keys with a TTL can be evicted, so the stream and counters are safe), AOF `everysec`. Redis can be wiped without losing anything permanent: routes rebuild from PostgreSQL and a few seconds of scan events are lost at most.

### 7.3 Configuration

Strongly typed options classes per module, validated at startup (`ValidateOnStart`), never magic numbers in code:

| Section | Holds |
| --- | --- |
| `Domains` | `AppDomain`, `ApiDomain`, `ShortDomain`, brand display name (placeholder until chosen) |
| `FairUse` | All limits in [[QR Platform - DD-007 Trust and Safety|DD-007]] |
| `Analytics` | Retention days, batch sizes, flush interval |
| `Routing` | Short ID length, max generation attempts, cache freshness and stale windows, reserved slugs |
| `Safety` | Reputation provider, re-check interval, auto-flag thresholds |
| `Storage` | Provider (`Local` or `S3`), paths, bucket |
| `Email` | Provider and sender (SMTP first, behind `IEmailSender`) |

## 8. Alternatives considered

| Option | Pros | Cons | Verdict |
| --- | --- | --- | --- |
| **Modular monolith** (chosen) | One deployable for management, simple transactions, easy refactoring, low memory | Needs discipline to keep boundaries | Chosen; boundaries enforced by architecture tests ([[QR-ADR-002 - Modular monolith on ASP.NET Core\|ADR-002]]) |
| Microservices | Independent scaling and deploys | Network failure modes, distributed transactions, several times the memory and operational work for one person | Rejected for now; the redirect host is the one component split out because its availability needs differ |
| Redirects at the edge (Cloudflare Workers + KV) | Global low latency, survives VPS outages, no origin load | Per-request costs above the free tier, vendor lock-in, KV is eventually consistent (edits take up to ~60 s), analytics pipeline must move too | Deferred to M8 as an *additional* layer in front of the origin, behind the same route projection |
| Next.js (or the API) serving redirects | One fewer process | Couples printed codes to the website's or API's release cycle and failure modes | Rejected: violates G1 permanence |
| Document database (MongoDB) | Flexible schemas for designs and pages | Weaker transactions and constraints for the registry, ownership and outbox | Rejected; PostgreSQL `jsonb` covers flexible documents |
| Managed PostgreSQL | Backups and failover handled | Monthly cost before any user exists; latency from a VPS in another provider | Deferred to migration stage 3 ([[QR-ADR-004 - Contabo VPS first, migrate when funded\|ADR-004]]) |
| Message broker (RabbitMQ, Kafka) | Mature messaging | Memory and operations on an 8 GB host | Rejected for now: PostgreSQL outbox + Redis stream ([[QR-ADR-017 - PostgreSQL outbox and job queue\|ADR-017]]) |

## 9. Cross-cutting concerns

| Concern | Approach | Detail |
| --- | --- | --- |
| Security | Separate site for user content, workspace isolation, least-privilege database roles per host, secrets outside repositories | [[QR Platform - Threat Model]] |
| Privacy | No raw IPs, short retention, owner and platform analytics separated | [[QR Platform - Data Protection Impact Assessment]] |
| Reliability | Redirect path isolated from management; SLOs with error budgets | [[QR Platform - SLOs and Error Budgets]] |
| Observability | Structured logs with correlation ids, health checks, black-box probes | [[QR Platform - DD-006 Infrastructure and Deployment\|DD-006]] |
| Cost | Browser-side rendering; one VPS; growth model in the capacity plan | [[QR Platform - Capacity Plan]] |
| Accessibility and localization | WCAG 2.2 AA, English and French from M1 | [[QR Platform - DD-003 Web Client and QR Engine\|DD-003]] |

## 10. Testing and rollout

Testing follows [[QR Platform - Test Strategy]]. The architecture is built in [[QR Platform - Roadmap|M0]] as empty modules and stacks deployed end to end before any feature work, so the delivery pipeline, backups and monitoring are proven first.

## 11. Open questions

| # | Question | Status |
| --- | --- | --- |
| 1 | Confirm current stable versions at M0 start: .NET 10 LTS, Next.js, PostgreSQL 18, Redis 8 (or Valkey if Redis licensing matters) | Open |
| 2 | Do we need a staging environment before M2, or are feature flags enough? | Open; revisit if a release causes an incident |

## 12. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | Split from the Technical Architecture Specification v1.0 (archived); added alternatives and cross-cutting concerns |
| 1.1 | 2026-12-19 | Fixed network target to 4G; aligned two domains and three hostnames; added ADR-021 synchronous exceptions, warning flag, nullable visitor hash and salt caching |
| 1.2 | 2026-12-29 | The server's disk is 145 GiB, not 200 GB (measured on the server). The design is unchanged |
