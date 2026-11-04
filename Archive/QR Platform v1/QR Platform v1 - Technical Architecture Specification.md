---
type: technical
project: "[[QR Platform]]"
status: draft
version: 1.0
created: 2026-11-04
tags: [qr-platform, architecture, dotnet, nextjs, postgresql, redis]
---
# QR Platform - Technical Architecture Specification

**Version:** 1.0 draft · **Implements:** [[QR Platform v1 - Specification]] v2.3 · **Owner:** Aniki

Related: [[QR Platform]] · [[QR Platform - Decision Log]] · [[QR Platform v1 - Feature Catalog]]

> The blueprint every feature is built on. Decisions already accepted are linked to their ADR. Decisions this document introduces are ADR-014 to ADR-017, status **proposed**, until you review them. Frontend and backend live in separate repositories and separate Docker stacks ([[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend|ADR-019]]).

---

## 1. Goals and constraints

| Goal | What it means for the architecture |
| --- | --- |
| Codes never break | Redirects run in their own process, read from cache, survive dashboard, worker and database outages ([[QR-ADR-006 - Limits on creation never on scans\|ADR-006]]) |
| Free means cheap to run | Generation, design and bulk work happen in the browser; the server stores and redirects |
| One developer | Modular monolith, few moving parts; frontend and backend in separate repositories and stacks so each deploys and fails on its own ([[QR-ADR-002 - Modular monolith on ASP.NET Core\|ADR-002]], [[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend\|ADR-019]]) |
| Privacy first | Raw IPs never stored; owner analytics and platform analytics in separate schemas ([[QR-ADR-009 - Privacy-first analytics with opt-in tracking\|ADR-009]]) |
| Migrate without rewrite | Storage, queues, cache and email behind interfaces; all state in PostgreSQL or object storage ([[QR-ADR-004 - Contabo VPS first, migrate when funded\|ADR-004]]) |

**Hard constraints:** one Contabo VPS (4 vCPU, 8 GB RAM, 200 GB disk, Ubuntu 24.04) · brand and domains undecided, so every domain is configuration · no payments handled by the platform.

**Performance targets (to confirm with load tests on the VPS):** redirect p95 under 20 ms at the origin on a cache hit, at least 1,000 redirects per second sustained · dashboard API p95 under 200 ms · public tool pages usable on a 3G connection (under 200 KB of JavaScript for the generator page).

## 2. System overview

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

### 2.1 Domains

Three hostnames, all from configuration ([[QR-ADR-015 - Separate short domain for redirects and user content|ADR-015]]):

| Setting | Example | Serves |
| --- | --- | --- |
| `APP_DOMAIN` | `qrplatform.example` | Website, tools, dashboard |
| `API_DOMAIN` | `api.qrplatform.example` | REST API (same site as the app, so auth cookies work) |
| `SHORT_DOMAIN` | `qrp.example` (separate registrable domain) | Dynamic code redirects, link-in-bio and landing pages |

User-generated content lives only on `SHORT_DOMAIN`, a different site from the dashboard, so a malicious page can never read dashboard cookies. Keeping it short also makes the encoded URL shorter, which means a less dense, easier-to-scan code.

## 3. Repositories and structure

Three Git repositories ([[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend|ADR-019]]):

| Repository | Contains | Publishes |
| --- | --- | --- |
| `qr-platform-backend` | .NET solution, Dockerfiles, backend `compose.yaml`, k6 load tests | Images `qrp-api`, `qrp-redirect`, `qrp-worker`, `qrp-migrator`; the OpenAPI document per release |
| `qr-platform-frontend` | Next.js app and its packages, Dockerfile, frontend `compose.yaml` | Image `qrp-web`; npm package `@qrp/qr-engine` (GitHub Packages, private) with its JSON Schemas |
| `qr-platform-infra` | Edge stack (Nginx, Uptime Kuma), host scripts (backup, restore, firewall, provisioning), runbooks | Nothing; applied to the server |

### 3.1 Backend repository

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

### 3.2 Frontend repository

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

### 3.3 Contracts between the repositories

| Contract | Owner | How the other side consumes it | Change rule |
| --- | --- | --- | --- |
| REST API (`/v1`) | Backend | Backend CI attaches `openapi.json` to each release; the frontend pins a version in `api-client/openapi.version` and regenerates | Additive only within `v1`; breaking changes need `v2` |
| QR payload and design schemas | Frontend (`qr-engine`) | Backend copies the JSON Schemas of a pinned `@qrp/qr-engine` version into `contracts/` and validates stored payloads and designs against them | Semver; a new schema version must accept all documents the previous one did |
| Rendering for the public API (P5) | Frontend (`qr-engine`) | The backend's Node render sidecar installs the published package | Same semver rule |

**Release order for a feature that spans both:** backend first (additive endpoint, behind a feature flag if needed), then frontend. Either side can be rolled back alone.

### 3.4 Inside a module

Each module is three projects; only `Contracts` may be referenced by other modules.

```text
Modules/Codes/
├─ QrPlatform.Modules.Codes.Contracts/      # public interfaces, DTOs, integration events
├─ QrPlatform.Modules.Codes/                # domain, application services, endpoints
└─ QrPlatform.Modules.Codes.Infrastructure/ # DbContext (schema "codes"), repositories
```

Rules, enforced by `ArchitectureTests` (NetArchTest):
- A module never references another module's internal or infrastructure project.
- Each module owns one PostgreSQL schema and its own `DbContext`; no cross-schema joins in code. Reads across modules go through `Contracts` interfaces; writes across modules go through integration events.
- Hosts are the only place modules are composed.
- No MediatR (licence changed to commercial in 2025); plain application services with explicit interfaces, and a small in-house dispatcher for integration events.

## 4. Modules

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

### 4.1 Module interaction

```mermaid
flowchart LR
  ACC[Accounts] -- UserDeleted --> COD[Codes]
  ACC -- UserDeleted --> PAG[Pages]
  ACC -- UserDeleted --> ANA[Analytics]
  COD -- DynamicCodeCreated / DestinationChanged / StatusChanged --> ROU[Routing]
  PAG -- PagePublished / PageUnpublished --> ROU
  COD -- DestinationChanged --> SAF[Safety]
  PAG -- PagePublished --> SAF
  SAF -- DestinationBlocked / Unblocked --> ROU
  ROU -- RouteProjected --> CACHE[(Redis route cache)]
```

Events are written to the publishing module's `outbox` table in the same transaction as the change, then delivered by the worker (§8). Delivery is at-least-once, so every handler is idempotent.

## 5. Data model

PostgreSQL 18. Conventions:
- Primary keys `uuid` v7 (`Guid.CreateVersion7()`), time-ordered so indexes stay compact.
- `snake_case` names, `timestamptz` in UTC, `created_at` / `updated_at` on every table.
- Soft limits and flags as rows or configuration, never hard-coded.
- JSON documents (`jsonb`) only for content that is rendered as a whole (designs, page blocks, rule sets); anything queried or filtered gets real columns.

### 5.1 Core entities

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

### 5.2 Tables (initial)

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
| `rules` | `jsonb` null | Compiled rule set (§6.3) |
| `page_ref` | `uuid` null | For mode 3 |
| `state` | `smallint` | active, paused, expired, blocked, deleted |
| `flags` | `integer` | Bit flags: opt-in GPS, opt-in pixels, password, analytics off |
| `version` | `bigint` | Increments on every change; used for cache invalidation |

**`codes.codes`**

| Column | Type | Notes |
| --- | --- | --- |
| `id` | `uuid` PK | |
| `workspace_id` | `uuid` | Owning workspace (§11); no FK across schemas |
| `folder_id` | `uuid` null | |
| `kind` | `smallint` | static, dynamic |
| `content_type` | `varchar(40)` | `url`, `wifi`, `vcard`, `whatsapp`, … |
| `payload` | `jsonb` | Type-specific content, validated by the `qr-engine` schema |
| `design` | `jsonb` | Design document (§9.2) |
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
| `visitor_hash` | `bytea` | Daily-salted hash (§7.2); unusable after the salt is destroyed |
| `rule_id` | `uuid` null | Which redirect rule matched |
| `latitude`, `longitude` | `numeric(8,5)` null | Only with opt-in GPS and scanner consent |
| `referrer_host` | `varchar(255)` null | Host only, never the full URL |

**`analytics.scan_daily`** (`short_id`, `day`, `country`, `device`, `os`, `browser`, `scans`, `unique_visitors`) — kept as long as the code exists. **`analytics.page_clicks_daily`** for link-in-bio clicks.

**`safety.url_checks`**, **`safety.reports`**, **`safety.flags`**, **`safety.fair_use_counters`** (also mirrored in Redis for speed).

**`accounts.*`** — ASP.NET Core Identity tables in schema `accounts`, plus `api_keys` (`prefix`, `hash`, `scopes`, `last_used_at`) and `deletion_requests`.

**`platform.tool_usage_daily`**, **`platform.ledger_entries`** (date, kind donation/expense, category, amount, currency, fee, source, verified), **`platform.audit_log`**, **`platform.feature_flags`**.

**Every module:** `outbox_messages` (`id`, `type`, `payload jsonb`, `occurred_at`, `processed_at`, `attempts`, `error`) and `inbox_messages` (`message_id`, `handler`) for idempotent handling.

### 5.3 Short ID generation

```csharp
namespace QrPlatform.Modules.Routing;

/// <summary>Generates random, unguessable short IDs for dynamic codes and pages.</summary>
public sealed class ShortIdGenerator : IShortIdGenerator
{
    #region Constants

    private const string Alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz";
    private const int DefaultLength = 7; // 62^7 ≈ 3.5 trillion combinations

    #endregion

    #region Public methods

    public string Next() =>
        new(System.Security.Cryptography.RandomNumberGenerator.GetItems<char>(Alphabet, DefaultLength));

    #endregion
}
```

The registry insert (`ON CONFLICT DO NOTHING`, then retry up to a configured `MaxAttempts`) is the uniqueness guarantee, not the generator. Custom slugs share the same table, are lowercase, 3 to 32 characters, and checked against a reserved-words list (`api`, `admin`, `login`, …) and the URL safety rules.

### 5.4 Account deletion

Implements [[QR-ADR-008 - Account deletion clears everything|ADR-008]]:
1. User confirms; the dialog shows active dynamic codes and pages, and offers an export.
2. Accounts deletes the Identity user and API keys, and publishes `UserDeleted`.
3. Codes, Pages, Analytics and Files delete everything they own for that user.
4. Routing tombstones every short ID of that user (`target_id = null`, `status = tombstone`) and projects state `deleted`.
5. Redirect host serves the neutral page for those IDs. Nothing about the former owner remains.

Handlers are idempotent; a nightly job verifies that no rows remain for deleted users.

## 6. Redirect service

The most important component: a printed code depends on it for years. It is a separate host (`QrPlatform.Redirect`) that references only Routing contracts, the shared page renderer and infrastructure. It never calls the API.

### 6.1 Resolution chain

```mermaid
flowchart LR
  REQ[GET SHORT_DOMAIN/key] --> M{In-process cache}
  M -->|hit| EVAL
  M -->|miss| R{Redis route:key}
  R -->|hit| EVAL
  R -->|miss or down| P{PostgreSQL routing.routes}
  P -->|found| EVAL[Evaluate state, mode, rules]
  P -->|down| S{Stale in-process copy}
  S -->|found| EVAL
  S -->|none| U[503 page, Retry-After]
  P -->|not found| NF[Neutral 404 page]
  EVAL --> OUT[302 redirect, page or system page]
  OUT -.-> REC[Record scan: in-memory channel]
```

- **In-process cache:** `MemoryCache`, 60-second freshness, entries kept up to 24 hours as a stale fallback. Cleared early by a Redis pub/sub message when a route's `version` changes.
- **Redis:** `route:{key}` hash written by the worker's route projector, with a TTL (7 days, refreshed on read) so idle codes fall back to PostgreSQL without wasting memory.
- **PostgreSQL:** read-only database role limited to `routing.routes`.
- If everything is down except the process, recently scanned codes still work from the stale copy.

### 6.2 Responses

| Route state / mode | Response |
| --- | --- |
| Active, direct | `302 Found` to the destination, `Cache-Control: private, no-store` so edits apply instantly and Cloudflare never caches it |
| Active, page | Server-rendered link-in-bio or landing page (plain HTML and CSS, no JavaScript by default) |
| Active, interstitial | Password, consent (opt-in GPS or pixels) or safety warning page, then redirect |
| Paused / expired | Owner's custom fallback page if set, else a neutral system page |
| Blocked | Warning page: reported as unsafe; no link to the destination |
| Deleted (tombstone) | `410 Gone` neutral page: no content here, contact whoever printed this code |
| Unknown | `404` neutral page |

Always `302`, never `301`: browsers cache permanent redirects, which would make destination edits stop working for repeat scanners.

### 6.3 Redirect rules

Rules are compiled by the Codes module into one ordered JSON array on `routing.routes.rules`:

```json
[
  { "id": "…", "when": { "devices": ["ios"] }, "to": "https://apps.apple.com/…" },
  { "id": "…", "when": { "countries": ["CM", "NG"], "languages": ["fr"] }, "to": "https://…/fr" },
  { "id": "…", "when": { "split": 50 }, "to": "https://…/b" }
]
```

First match wins; no match uses the default destination. Conditions available: device/OS, country (from Cloudflare's `CF-IPCountry` header), browser language, local time window, weekday, date range, scan number (Redis `INCR scans:{key}`), A/B split. Geofence rules need GPS, so a code with a geofence rule is automatically interstitial and only applies to scanners who consent.

### 6.4 Endpoint

```csharp
namespace QrPlatform.Redirect.Endpoints;

/// <summary>Resolves a short ID or slug and serves its destination, page or system page.</summary>
public static class RedirectEndpoint
{
    #region Constants

    private const string RoutePattern = "/{key}";
    private const string NoStoreCacheControl = "private, no-store";

    #endregion

    #region Public methods

    public static IEndpointRouteBuilder MapRedirect(this IEndpointRouteBuilder app)
    {
        app.MapGet(RoutePattern, HandleAsync);
        return app;
    }

    #endregion

    #region Private methods

    private static async Task<IResult> HandleAsync(
        string key,
        HttpContext context,
        IRouteResolver resolver,
        IRuleEvaluator ruleEvaluator,
        IScanRecorder scanRecorder,
        IPageRenderer pageRenderer,
        CancellationToken cancellationToken)
    {
        context.Response.Headers.CacheControl = NoStoreCacheControl;

        RouteEntry? route = await resolver.ResolveAsync(key, cancellationToken);
        if (route is null)
        {
            return SystemPages.NotFound();
        }

        return route.State switch
        {
            RouteState.Active => route.Mode switch
            {
                RouteMode.Direct => RedirectAndRecord(route, ruleEvaluator.Evaluate(route, context), context, scanRecorder),
                RouteMode.Page => RenderAndRecord(route, context, scanRecorder, pageRenderer),
                _ => SystemPages.Interstitial(route),
            },
            RouteState.Paused => SystemPages.Paused(route),
            RouteState.Expired => SystemPages.Expired(route),
            RouteState.Blocked => SystemPages.Warning(),
            RouteState.Deleted => SystemPages.Gone(),
            _ => SystemPages.NotFound(),
        };
    }

    private static IResult RedirectAndRecord(RouteEntry route, RuleMatch match, HttpContext context, IScanRecorder scanRecorder)
    {
        scanRecorder.Record(route, match, context); // never awaits I/O; see §7.1
        return Results.Redirect(match.Destination, permanent: false);
    }

    private static IResult RenderAndRecord(RouteEntry route, HttpContext context, IScanRecorder scanRecorder, IPageRenderer pageRenderer)
    {
        scanRecorder.Record(route, RuleMatch.Default(route), context);
        return pageRenderer.Render(route);
    }

    #endregion
}
```

`SystemPages` and `IPageRenderer` use Razor components rendered with `RazorComponentResult`, from a shared project `QrPlatform.Rendering` that the API also uses for the page editor preview, so preview and live page are identical.

## 7. Analytics pipeline

### 7.1 Recording a scan without slowing the redirect

1. The redirect host builds a `ScanEvent`: short ID, time, country from `CF-IPCountry`, device/OS/browser category parsed from the user agent, referrer host, matched rule, visitor hash.
2. It writes the event to a bounded in-memory `Channel<ScanEvent>` (capacity 50,000, drop-oldest when full). The request never waits on I/O.
3. A background flusher in the redirect host sends batches to the Redis stream `scans` (`XADD … MAXLEN ~ 1000000`) every 250 ms or 500 events.
4. The worker reads the stream with a consumer group, bulk-inserts into `analytics.scan_events` with binary `COPY`, upserts `scan_daily`, and acknowledges.
5. Losing a few events during a crash is acceptable; losing a redirect is not.

```mermaid
sequenceDiagram
  participant S as Scanner
  participant R as Redirect host
  participant C as Channel (memory)
  participant X as Redis stream
  participant W as Worker
  participant P as PostgreSQL
  S->>R: GET /x7Kp2Qa
  R->>C: TryWrite(event)
  R-->>S: 302 Location
  C->>X: XADD batch (every 250 ms)
  W->>X: XREADGROUP
  W->>P: COPY scan_events + upsert scan_daily
  W->>X: XACK
```

### 7.2 Privacy mechanics

- **No raw IP is stored anywhere.** Country comes from Cloudflare's header; Nginx restores the real client IP only from Cloudflare ranges, for rate limiting in memory.
- **Visitor hash:** `SHA-256(daily_salt ‖ ip ‖ user_agent ‖ short_id)`, truncated to 8 bytes. The salt is random, created each UTC day, held only in Redis with a 25-hour expiry, and Redis is excluded from backups. Once the salt expires, the hashes can no longer be linked to anyone. Consequence: unique visitors are exact per day only; for longer periods the dashboard shows the sum of daily uniques, labeled as an estimate.
- **Opt-in GPS:** coordinates come only from the consent page's browser geolocation call, rounded to 5 decimals (about 1 m) or coarser if the owner prefers.
- **Opt-in pixels:** the consent page loads the owner's tags only after the scanner accepts; the platform never receives pixel data.
- **Retention:** `scan_events` partitions older than the window (default 30 days) are dropped nightly; `scan_daily` remains while the code exists; everything goes when the code or account is deleted.

### 7.3 Platform analytics

Kept apart from owner analytics. The website sends cookie-less beacons (`POST /v1/platform/usage` with `{ tool, action }`) for tool usage; the API increments Redis counters and the worker flushes them to `platform.tool_usage_daily`. Request rates, errors and latency come from logs and health checks. No third-party analytics script on the platform's pages.

## 8. Background processing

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

## 9. Frontend

### 9.1 Next.js application

```text
apps/web/src/
├─ app/[locale]/
│  ├─ (marketing)/            # home, about, support, transparency
│  ├─ (tools)/                # one route per public tool, statically generated
│  │  ├─ qr-code-generator/
│  │  ├─ wifi-qr-code/  ├─ whatsapp-qr-code/  ├─ qr-code-scanner/ …
│  ├─ (app)/dashboard/        # codes, folders, pages, analytics, account (client-rendered)
│  └─ docs/
├─ features/                  # feature folders: generator, scanner, codes, pages, analytics, account
├─ lib/                       # api client setup, i18n, auth session helpers
└─ messages/ (en.json, fr.json)
```

- **Rendering:** tool, marketing and docs pages are statically generated for SEO and speed, with the generator as a client component. The dashboard is client-rendered behind auth.
- **Data:** TanStack Query over the generated `api-client` (openapi-typescript + openapi-fetch). Forms with react-hook-form and zod; zod schemas for QR payloads come from `qr-engine`, which also exports them as JSON Schema so the backend validates the same rules (§3.3).
- **Styling:** Tailwind CSS with design tokens in `packages/ui`.
- **i18n:** next-intl, English and French from P1, localized tool URLs.
- **Performance budget:** generator page under 200 KB of JavaScript; the decoder (WebAssembly) loads only on the scanner page.

### 9.2 QR engine package

The single source of truth for what a code looks like ([[QR-ADR-014 - Shared TypeScript QR engine, browser-first|ADR-014]]).

| Part | Responsibility |
| --- | --- |
| `content/` | Builders and zod schemas per type: URL, Wi-Fi (`WIFI:T:WPA;S:…;P:…;;` with escaping), vCard, MeCard, email, SMS, phone, WhatsApp, geo, iCal event |
| `encode/` | Wraps a maintained open-source QR encoder; picks version and error correction; raises EC to H when a logo is present |
| `render/` | Own SVG renderer driven by a versioned design document; PNG via canvas |
| `check/` | Scannability: contrast ratio, logo coverage vs EC capacity, then render → decode round trip with zxing-wasm in a Web Worker |
| `decode/` | zxing-wasm wrapper for the scanner (QR and common barcodes, for P4) |
| `bulk/` | CSV parsing, rendering in Web Workers, ZIP creation in the browser; capped by configuration (e.g. 5,000 rows) |

Design document stored in `codes.design`:

```json
{
  "version": 1,
  "errorCorrection": "M",
  "modules": { "shape": "rounded", "fill": { "type": "linear", "stops": ["#111827", "#2563EB"], "angle": 45 } },
  "eyes": { "frame": { "shape": "rounded", "color": "#111827" }, "ball": { "shape": "dot", "color": "#2563EB" } },
  "background": { "color": "#FFFFFF" },
  "logo": { "asset": "files:…", "sizeRatio": 0.2, "padding": 4 },
  "frame": { "id": "scan-me-bottom", "text": "Scan me", "color": "#111827" },
  "quietZone": 4
}
```

Server-side rendering is only needed for the public API (P5). The backend stack then adds a small Node sidecar that installs the published `@qrp/qr-engine`, so API output matches the browser exactly.

## 10. API conventions

| Topic | Convention |
| --- | --- |
| Base URL | `https://API_DOMAIN/v1/…`; major version in the path; breaking changes only in a new version, with `Deprecation` and `Sunset` headers on the old one |
| Resources | Plural, kebab-case nouns: `/v1/codes`, `/v1/codes/{id}/destination-history` |
| Actions | Sub-resources for state changes: `POST /v1/codes/{id}/pause`, `/resume`, `/rollback` |
| JSON | camelCase, enums as strings, ISO 8601 UTC timestamps, ids as strings |
| Errors | RFC 9457 `application/problem+json` with a stable `code` extension (`codes.limit_reached`, `safety.destination_blocked`) and field errors |
| Pagination | Cursor based: `?limit=50&cursor=…` → `{ items, nextCursor }`; maximum limit 100 |
| Concurrency | `ETag` from `xmin`; updates require `If-Match`, otherwise `428` |
| Idempotency | `Idempotency-Key` header on creating POSTs, kept 24 hours |
| Partial updates | `PATCH` with JSON Merge Patch |
| Rate limits | ASP.NET Core rate limiter; `429` with `Retry-After` and `RateLimit` headers |
| Docs | Built-in OpenAPI document (`Microsoft.AspNetCore.OpenApi`) with Scalar UI; the frontend client is generated from it in CI |

### 10.1 Initial endpoints (P1–P2)

| Area | Endpoints |
| --- | --- |
| Session | `POST /v1/auth/register`, `/login`, `/logout`, `/confirm-email`, `/forgot-password`, `/reset-password`, `/2fa/*`, `GET /v1/me` |
| Codes | `GET/POST /v1/codes`, `GET/PATCH/DELETE /v1/codes/{id}`, `POST /v1/codes/{id}/pause\|resume\|duplicate`, `GET /v1/codes/{id}/destination-history`, `POST /v1/codes/{id}/rollback/{versionId}` |
| Folders | `GET/POST /v1/folders`, `PATCH/DELETE /v1/folders/{id}` |
| Pages | `GET/POST /v1/pages`, `GET/PATCH/DELETE /v1/pages/{id}`, `POST /v1/pages/{id}/publish`, `GET /v1/pages/{id}/preview` |
| Analytics | `GET /v1/codes/{id}/analytics?from&to&granularity`, `GET /v1/pages/{id}/analytics`, `POST /v1/analytics/exports` |
| Account | `POST /v1/account/export`, `DELETE /v1/account`, `GET /v1/account/limits` |
| Safety | `POST /v1/reports` (public, from system pages, with CAPTCHA) |
| Platform | `POST /v1/platform/usage`, `GET /v1/platform/transparency` |

## 11. Authentication and authorization

([[QR-ADR-016 - Cookie authentication with ASP.NET Core Identity|ADR-016]])

- **ASP.NET Core Identity** in schema `accounts`: email and password with confirmation, Google sign-in, TOTP two-factor, passkeys (added to Identity in .NET 10) as a later option.
- **Browser sessions:** Identity cookie, `HttpOnly`, `Secure`, `SameSite=Lax`, scoped to the app's registrable domain so `APP_DOMAIN` and `API_DOMAIN` share it. CORS allows only `APP_DOMAIN` with credentials. State-changing requests also require an antiforgery header, defending against CSRF beyond SameSite.
- **Next.js server components** forward the cookie to `GET /v1/me` when they need the session; no tokens in JavaScript-readable storage.
- **API keys (P5):** `qrp_<prefix>_<secret>`; only a hash and the prefix are stored; scopes per key.
- **Workspaces:** every user gets a personal workspace at registration, and resources belong to a workspace, not directly to a user. Teams (P3) then add members and roles to the same workspace without migrating data.
- **Authorization:** policy-based; every query filters by workspace; an `IWorkspaceAccess` check runs in each application service; roles `owner`, `admin`, `editor`, `viewer` per workspace, plus platform role `operator` for the admin area. Integration tests assert that one workspace can never read another's data.

## 12. Redis usage

| Key / structure | Purpose | Lifetime |
| --- | --- | --- |
| `route:{key}` hash | Route cache for the redirect host | 7-day TTL, refreshed on read |
| `route-invalidated` pub/sub | Clear in-process caches | — |
| `scans` stream | Scan events awaiting ingestion | Trimmed to about 1M entries |
| `scans:{key}` counter | Scan-number rules and owner scan limits | No TTL; rebuilt from `scan_daily` if lost |
| `salt:{yyyyMMdd}` | Visitor hash salt | 25 hours |
| `rl:*` | Fair-use and rate-limit counters | Window length |
| `usage:*` | Platform tool counters | Until flushed |

Configuration: `maxmemory 512mb`, `maxmemory-policy volatile-lru` (only keys with a TTL can be evicted, so the stream and counters are safe), AOF `everysec`. Redis can be wiped without losing anything permanent: routes rebuild from PostgreSQL and a few seconds of scan events are lost at most.

## 13. Fair use and abuse prevention

Implements [[QR-ADR-006 - Limits on creation never on scans|ADR-006]] and [[QR-ADR-011 - Automatic abuse thresholds|ADR-011]]. All numbers live in the `FairUse` configuration section; the values below are starting points to tune.

| Rule | Starting value |
| --- | --- |
| Dynamic codes created per day, account younger than 7 days | 20 |
| Dynamic codes created per day, established account | 200 |
| Active dynamic codes per workspace (soft, raised on request or automatically with account age) | 1,000 |
| Destination edits per hour | 100 |
| Pages per workspace | 20 |
| Upload size / storage per workspace | 10 MB per file / 500 MB |
| Browser bulk batch | 5,000 rows |
| Redirect traffic | Never limited per code; Nginx and the redirect host limit per IP only for abusive rates (e.g. above 50 requests per second from one IP) |

**URL safety:** destinations are checked when saved (2-second timeout; if the checker is unavailable, the save succeeds and the check is queued), re-checked every 7 days and on sudden scan spikes. Google Safe Browsing's free Lookup API is limited to non-commercial use; a donation-funded free platform should qualify, but confirm, and keep Google Web Risk as the fallback behind the same `IUrlReputationService` interface.

**Auto-flags:** several unsafe destinations from one account, the same destination across many new accounts, bursts of creation at the limit, many reports on one code. Effects: creation paused for the account, flagged destinations moved to the warning page, admin queue entry. Clean existing codes keep working.

## 14. Deployment

### 14.1 Stacks on the server

```text
/opt/qrp/
├─ edge/       # from qr-platform-infra: nginx, uptime-kuma   (compose project "qrp-edge")
├─ frontend/   # from qr-platform-frontend: web               (compose project "qrp-frontend")
└─ backend/    # from qr-platform-backend: api, redirect, worker, postgres, redis (compose project "qrp-backend")
```

The shared network is created once: `docker network create qrp-edge`. Each stack declares it as `external`.

**Edge (`qr-platform-infra`)**

```yaml
services:
  nginx:
    image: nginx:1.29-alpine
    ports: ["80:80", "443:443"]       # the only published ports on the server
    networks: [qrp-edge]
    mem_limit: 128m
    restart: always
networks:
  qrp-edge: { external: true }
```

Nginx resolves upstreams at request time (Docker DNS `resolver 127.0.0.11` with upstream names in variables). Without this, Nginx refuses to start or reload while any stack is down; with it, a stopped frontend only makes `APP_DOMAIN` return a maintenance page while `SHORT_DOMAIN` keeps redirecting.

**Frontend (`qr-platform-frontend`)**

```yaml
services:
  web:
    image: ghcr.io/OWNER/qrp-web:${TAG}
    environment:
      API_INTERNAL_URL: http://api:8080   # server-side calls over qrp-edge
      NEXT_PUBLIC_API_URL: https://${API_DOMAIN}
    networks: [qrp-edge]
    mem_limit: 768m
    restart: always
networks:
  qrp-edge: { external: true }
```

**Backend (`qr-platform-backend`)**

```yaml
services:
  api:
    image: ghcr.io/OWNER/qrp-api:${TAG}
    networks: [qrp-edge, internal, egress]   # egress: synchronous URL check on save
    mem_limit: 768m
    restart: always
  redirect:
    image: ghcr.io/OWNER/qrp-redirect:${TAG}
    networks: [qrp-edge, internal]
    mem_limit: 384m
    restart: always
  worker:
    image: ghcr.io/OWNER/qrp-worker:${TAG}
    networks: [internal, egress]             # Safe Browsing, email
    mem_limit: 512m
    restart: always
  postgres:
    image: postgres:18
    networks: [internal]
    mem_limit: 2g
    volumes: ["pgdata:/var/lib/postgresql"]
  redis:
    image: redis:8-alpine
    networks: [internal]
    mem_limit: 640m
networks:
  qrp-edge: { external: true }
  internal: { internal: true }               # no route to the internet
  egress: {}                                 # outbound only, no published ports
```

PostgreSQL and Redis sit only on `internal`, which has no route to the internet and is invisible to the other stacks. Backups run on the host (§16), not in a container.

**Moving stacks apart later:** because the frontend talks to the backend only over HTTP, it can move to another server (or a static/edge host) by changing `API_INTERNAL_URL` to the public `API_DOMAIN`. Nothing else changes.

### 14.2 Memory budget (8 GB)

| Component | Limit |
| --- | --- |
| PostgreSQL (`shared_buffers` 512 MB, `effective_cache_size` 1.5 GB) | 2 GB |
| Redis | 640 MB |
| api / web | 768 MB each |
| worker | 512 MB |
| redirect | 384 MB |
| nginx, uptime-kuma | about 400 MB |
| OS, Docker, page cache headroom | about 2.7 GB |

### 14.3 Network and host hardening

- Cloudflare proxies all three domains; origin firewall (ufw) accepts 80/443 only from Cloudflare's IP ranges, and SSH with keys only. Docker bypasses ufw for published ports, which is why only Nginx publishes any. *Alternative:* a Cloudflare Tunnel (`cloudflared`) removes public 80/443 entirely.
- Nginx trusts `CF-Connecting-IP` only from Cloudflare ranges, sets security headers, limits request body sizes, and routes by host.
- Unattended security upgrades, fail2ban on SSH, a non-root deploy user, Docker log rotation (`max-size 20m`, 5 files).

## 15. Security model

| Threat | Mitigation |
| --- | --- |
| Phishing through dynamic codes or pages | URL reputation checks, report link, warning pages, auto-flags (§13) |
| Malicious user content stealing sessions | User content only on `SHORT_DOMAIN`, a different site; strict CSP on pages; no user JavaScript in pages; HTML from blocks is escaped, never raw |
| Account takeover | Identity password hashing, lockout, 2FA, login alerts, email confirmation |
| Cross-workspace data access | Workspace filter in every query, `IWorkspaceAccess` checks, integration tests for isolation |
| Malicious uploads | Size caps, type sniffing (not extension), images re-encoded, files served from `SHORT_DOMAIN` with `Content-Disposition` and `X-Content-Type-Options: nosniff` |
| SSRF (fetching user URLs for previews or checks) | Outbound fetches only through a guarded `HttpClient` that blocks private, loopback and link-local addresses and follows limited redirects |
| Enumeration of short IDs | 7-char random IDs (3.5 trillion), per-IP limits on 404 bursts |
| Leaked secrets | Secrets only in server-side `.env` files (mode 600) and GitHub encrypted secrets; nothing in the repository |
| Vulnerable dependencies | Dependabot, weekly OWASP ZAP baseline scan against production |
| Data loss | §16 |

## 16. Backups and recovery

- **PostgreSQL:** nightly `pg_dump -Fc`, encrypted with `age`, uploaded with `rclone` to an off-site bucket (Cloudflare R2 or Backblaze B2). Kept 7 daily, 4 weekly, 6 monthly. Run by a systemd timer on the host, not by the app.
- **Files volume:** nightly `rclone sync` to the same bucket, encrypted.
- **Server configuration** (`deploy/` plus `.env` files): encrypted copy after every change.
- **Not backed up:** Redis (rebuildable by design, and the visitor salt must not be kept).
- **Restore drill:** monthly, restore the latest dump into a scratch container and run a smoke query; result noted in the vault.
- **Targets:** RPO 24 hours, RTO 4 hours at first. Point-in-time recovery (pgBackRest with WAL archiving) once real users depend on it.

## 17. Observability

- Serilog structured JSON to stdout, collected by Docker with rotation; a correlation id across Nginx, API and worker.
- Health endpoints `/health/live` and `/health/ready` on api, redirect and worker.
- Uptime Kuma checks every minute: the website, the API, and a canary dynamic code on `SHORT_DOMAIN` that must return `302`; alerts by email and Telegram.
- Disk, memory and container restarts reported by a nightly script to the same alert channel.
- OpenTelemetry metrics and tracing later, when the stack moves off the single VPS.

## 18. CI/CD

Each repository has its own pipeline, image tags and deploy script; neither deploy touches the other stack.

```mermaid
flowchart LR
  subgraph Backend repo
    BPR[PR: build, unit, integration,<br/>architecture tests] --> BM[main]
    BM --> BI[Images qrp-api, -redirect,<br/>-worker, -migrator]
    BI --> BD[Deploy backend stack]
    BD --> BMG[Run migrator]
    BMG --> BUP[compose up -d]
    BUP --> BSM[Smoke: canary code 302,<br/>API /health]
    BSM -->|fail| BRB[Previous backend tag]
    BM --> OA[Release openapi.json]
  end
  subgraph Frontend repo
    FPR[PR: lint, typecheck, Vitest,<br/>engine golden tests, Playwright] --> FM[main]
    FM --> FI[Image qrp-web]
    FI --> FD[Deploy frontend stack]
    FD --> FSM[Smoke: home and generator pages]
    FSM -->|fail| FRB[Previous frontend tag]
    FM --> NP[Publish @qrp/qr-engine<br/>when its version changes]
  end
```

- GitHub Actions in each repository; each deploys with its own restricted SSH key to `/opt/qrp/backend/deploy.sh TAG` or `/opt/qrp/frontend/deploy.sh TAG`.
- The infra repository is applied by hand at first (`/opt/qrp/edge`), with Nginx config tested (`nginx -t`) before reload.
- **Migrations are expand-then-contract:** each backend release must work with the previous schema, because the redirect host may run old code for a few seconds and rollbacks only redeploy images. Destructive steps ship one release after the code stops using them.
- **Contract checks:** the frontend pipeline fails if the pinned OpenAPI version's generated client no longer compiles; the backend pipeline validates its fixture designs and payloads against the pinned `qr-engine` schemas.
- Environments: local and production. Locally, the frontend runs `pnpm dev` against the backend's `compose.dev.yaml` (or against production's API for UI-only work, with a test account). Feature flags in `platform.feature_flags` hide unfinished work.

## 19. Testing strategy

| Level | Tools | Covers |
| --- | --- | --- |
| Unit | xUnit, Shouldly (FluentAssertions now needs a paid licence for commercial use), Vitest | Domain rules, rule evaluation, content builders |
| Integration | Testcontainers (PostgreSQL, Redis) | Endpoints, persistence, outbox, workspace isolation, account deletion end to end |
| Architecture | NetArchTest | Module boundaries (§3.4) |
| Engine golden tests | Vitest + zxing-wasm | For every content type and design preset: render → decode → payload must match exactly |
| End to end | Playwright | P1 tools in both languages, sign-up, create dynamic code, scan via HTTP |
| Load | k6 | Redirect throughput and p95 before any release touching routing |
| Security | OWASP ZAP baseline, Dependabot | Weekly and per dependency update |

## 20. Configuration

Strongly typed options classes per module, validated at startup (`ValidateOnStart`), never magic numbers in code:

| Section | Holds |
| --- | --- |
| `Domains` | `AppDomain`, `ApiDomain`, `ShortDomain`, brand display name (placeholder until chosen) |
| `FairUse` | All limits in §13 |
| `Analytics` | Retention days, batch sizes, flush interval |
| `Routing` | Short ID length, max generation attempts, cache freshness and stale windows, reserved slugs |
| `Safety` | Reputation provider, re-check interval, auto-flag thresholds |
| `Storage` | Provider (`Local` or `S3`), paths, bucket |
| `Email` | Provider and sender (SMTP first, behind `IEmailSender`) |

## 21. Implementation plan

### P0 — Foundations
- [ ] `qr-platform-backend`: solution skeleton with hosts, building blocks and empty modules; architecture tests; backend compose (dev and prod)
- [ ] `qr-platform-frontend`: pnpm workspace with Next.js app, `ui`, `qr-engine`, `api-client`; frontend compose; GitHub Packages publishing
- [ ] `qr-platform-infra`: `qrp-edge` network, Nginx with Cloudflare real IP and runtime DNS resolution, maintenance page, firewall
- [ ] PostgreSQL schemas, migrator, outbox and inbox tables
- [ ] Serilog, health checks, Uptime Kuma, problem-details errors
- [ ] CI/CD per repository (images, deploy script, smoke test, rollback); OpenAPI release and schema contract checks
- [ ] Backup timer, off-site bucket, first restore drill

### P1 — Public tools
- [ ] `qr-engine`: content builders for 9 P1 types, encoder, SVG renderer, design document v1, scannability check, golden tests
- [ ] Generator UI with colors, shapes, eyes, logo, frames; PNG and SVG export
- [ ] Scanner page (camera and image) with zxing-wasm
- [ ] Tool pages in English and French, statically generated, SEO metadata
- [ ] Platform module: usage beacons, transparency data, Support and costs pages

### P2 — Accounts, dynamic QR, link-in-bio
- [ ] Accounts: Identity, Google sign-in, 2FA, workspaces, export, deletion flow
- [ ] Codes: saved library, folders, dynamic codes, destination history and rollback, scheduling, pause
- [ ] Routing: short ID registry, route projection, Redis cache
- [ ] Redirect host: resolution chain, system pages, page renderer, scan recording
- [ ] Analytics: ingestion, daily aggregates, dashboard charts, retention
- [ ] Pages: link-in-bio editor, themes, publish, preview
- [ ] Safety: URL checks, report link, fair-use counters, auto-flags, admin queue
- [ ] Load test the redirect on the VPS; set fair-use numbers

## 22. Open questions

- [ ] Brand name and the three domains (all code uses configuration)
- [ ] Confirm Google Safe Browsing terms for this use, else budget for Web Risk
- [ ] Choose off-site backup provider (R2 vs B2) and SMTP provider
- [ ] Cloudflare Tunnel vs firewall allow-list for the origin
- [ ] Confirm current stable versions at P0 start: .NET 10 LTS, Next.js, PostgreSQL 18, Redis 8 (or Valkey if Redis licensing matters)
