---
type: design-doc
project: "[[QR Platform]]"
doc: DD-002
status: in-review
version: 1.1
owner: Aniki
created: 2026-11-04
updated: 2026-12-19
tags: [qr-platform, design-doc]
---
# QR Platform - DD-002 Redirect Service

| | |
| --- | --- |
| **Status** | In review |
| **Author** | Aniki |
| **Reviewers** | Wanted: one experienced .NET or SRE reviewer outside the project |
| **Implements** | FR-040, FR-041, FR-043–FR-046, NFR-001–NFR-003 in [[QR Platform - PRD]]; parent [[QR Platform - DD-001 System Architecture\|DD-001]] |
| **Related** | [[QR Platform - Decision Log\|Decisions]] · [[QR Platform - Glossary\|Glossary]] |

## 1. Context and scope

Every dynamic code and link-in-bio page resolves through one service. It is the only part of the platform whose failure is visible on printed material the owner can't take back, so it is designed for availability first, speed second, features third. This doc covers resolution, responses, redirect rules, short ID allocation, route propagation and failure behavior. Recording scans is handed off to [[QR Platform - DD-004 Scan Analytics and Privacy|DD-004]]; deciding whether a destination is safe is [[QR Platform - DD-007 Trust and Safety|DD-007]].

## 2. Goals and non-goals

**Goals**
- Resolve valid codes with 99.9% success per 30 days and p95 under 20 ms at the origin ([[QR Platform - SLOs and Error Budgets]]).
- Keep working when the API, website, worker, database or cache fail, for as long as possible and degrading in a known order.
- Apply an owner's edit to the next scan in practice, and within 60 seconds in the worst case.
- Never reissue a short ID.

**Non-goals**
- Rendering QR images (browser, [[QR Platform - DD-003 Web Client and QR Engine|DD-003]]).
- Deciding destination safety (consumes a `blocked` state from DD-007).
- Global edge delivery (M8 option, see §8).

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-040 dynamic codes | Short IDs allocated in the registry (§4.5); route created with the code |
| FR-041 edits apply on next scan | Synchronous route write through the Routing contract plus cache invalidation (§4.6, [[QR-ADR-021 - Synchronous route and deletion writes across modules|ADR-021]]) |
| FR-043, FR-044 pause, schedule, expiry, owner scan limit | Route `state` and rules (§4.2, §4.3); schedules applied by the worker every minute |
| FR-045 clear pages for non-active codes | System pages (§4.2) |
| FR-046 no reuse | Tombstones in the registry (§4.5) |
| NFR-001–NFR-003 | Fallback chain (§4.1), isolation, failure modes (§5) |

## 4. Design

### 4.1 Resolution chain

The most important component: a printed code depends on it for years. It is a separate host (`QrPlatform.Redirect`) that references only Routing contracts, the shared page renderer and infrastructure. It never calls the API.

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

### 4.2 Responses

| Route state / mode | Response |
| --- | --- |
| Active, direct | `302 Found` to the destination, `Cache-Control: private, no-store` so edits apply instantly and Cloudflare never caches it |
| Active, page | Server-rendered link-in-bio or landing page (plain HTML and CSS, no JavaScript by default) |
| Active, interstitial | Password, consent (opt-in GPS or pixels) or safety warning page (mode 2 with the safety-warning flag, DD-007 §4.4), then redirect. "Continue anyway" on a warning page sets an HttpOnly cookie scoped to that short ID and route version for at most 1 hour; a new route version shows the warning again |
| Paused / expired | Owner's custom fallback page if set, else a neutral system page |
| Blocked | Warning page: reported as unsafe; no link to the destination |
| Deleted (tombstone) | `410 Gone` neutral page: no content here, contact whoever printed this code |
| Unknown | `404` neutral page |

Always `302`, never `301`: browsers cache permanent redirects, which would make destination edits stop working for repeat scanners.

### 4.3 Redirect rules

Rules are compiled by the Codes module into one ordered JSON array on `routing.routes.rules`:

```json
[
  { "id": "…", "when": { "devices": ["ios"] }, "to": "https://apps.apple.com/…" },
  { "id": "…", "when": { "countries": ["CM", "NG"], "languages": ["fr"] }, "to": "https://…/fr" },
  { "id": "…", "when": { "split": 50 }, "to": "https://…/b" }
]
```

First match wins; no match uses the default destination. Conditions available: device/OS, country (from Cloudflare's `CF-IPCountry` header), browser language, local time window, weekday, date range, scan number (Redis `INCR scans:{key}`), A/B split. Geofence rules need GPS, so a code with a geofence rule is automatically interstitial and only applies to scanners who consent.

### 4.4 Endpoint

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
        scanRecorder.Record(route, match, context); // never awaits I/O; see DD-004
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

### 4.5 Short ID allocation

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

The registry insert (`ON CONFLICT DO NOTHING`, then retry up to a configured `MaxAttempts`) is the uniqueness guarantee, not the generator. Custom slugs share the same table, are lowercase, 6 to 32 characters, and checked against a reserved-words list (`api`, `admin`, `login`, …) and the URL safety rules. A slug is a public identifier chosen by the owner, not a secret: it can be guessed and may include the owner's name, and the UI says so. Content that must not be guessed uses a random short ID.

The registry table `routing.short_ids` and the projection `routing.routes` are defined in [[QR Platform - DD-001 System Architecture#6.2 Tables (initial)|DD-001 §6.2]].

### 4.6 Route propagation

*Changed from the archived TAS, which projected routes only through the outbox; that made every edit depend on the worker being up. This is a deliberate exception to the default cross-module write rule in DD-001 §4.4, recorded in [[QR-ADR-021 - Synchronous route and deletion writes across modules|ADR-021]].*

1. When the Codes or Pages module changes anything that affects resolution, it calls the Routing contract `IRouteWriter` **inside the same database transaction** (shared connection and transaction across the two `DbContext`s). Routing writes `routing.routes`; the calling module never writes Routing's schema directly. `routing.routes` is therefore never behind the source of truth.
2. After commit, the API writes the new route to Redis and publishes `route-invalidated` with the short ID and version. Redirect instances drop that key from their in-process cache.
3. If step 2 fails (Redis down), the outbox event `RouteChanged` makes the worker's `RouteProjector` retry until Redis is updated.
4. Worst case without Redis and without pub/sub: in-process entries expire after 60 seconds and are re-read from PostgreSQL. Propagation is therefore bounded at about 60 seconds even with the cache and worker down.

```mermaid
sequenceDiagram
  participant O as Owner (dashboard)
  participant A as API (Codes + Routing)
  participant P as PostgreSQL
  participant R as Redis
  participant X as Redirect instances
  O->>A: PATCH /v1/codes/{id} (new destination)
  A->>P: BEGIN; update code; update routing.routes (version+1); outbox; COMMIT
  A->>R: HSET route:key …; PUBLISH route-invalidated
  R-->>X: invalidation message
  X->>X: drop in-process entry
  Note over X: next scan reads Redis (new version)
```

### 4.7 Destination rules

- Only `https` and `http` destinations; `javascript:`, `data:`, `file:` and other schemes are rejected when saved. App-store and `mailto:`/`tel:` behaviors are encoded as static codes or handled by the page renderer, never as redirect targets.
- Destinations are normalized (IDN to punycode for display and checks) and limited to 2,048 characters.
- A destination pointing to `SHORT_DOMAIN` itself is rejected to prevent loops.

## 5. Failure modes

| Failure | Effect on scanners | Detection | Mitigation |
| --- | --- | --- | --- |
| API or website down | None | Uptime probes | Redirect host doesn't depend on either |
| Worker down | None for redirects; schedules and expiries delayed; analytics delayed | Health check, stream lag alert ([[QR Platform - RB-008 Analytics Stream Lag|RB-008]]) | Synchronous route writes (§4.6); scan events buffered in Redis stream |
| Redis down | Slightly slower (PostgreSQL reads); scan events buffered in memory then dropped when the channel is full; scan-number rules use last known counter; visitor hash uses the cached salt, or null when none is cached | Health check | Fallback to PostgreSQL; counters rebuilt from `scan_daily`; salt fallback in DD-004 §3.2 |
| PostgreSQL down | Codes in Redis or in-process cache keep working; uncached codes get a 503 page | Health check | Redis TTL 7 days covers active codes; stale in-process copy up to 24 h |
| Redis and PostgreSQL down | Recently scanned codes keep working from the in-process copy | Health check | Stale-on-error window 24 h |
| Redirect process crash | Requests fail until restart (seconds) | Probe, container restart count | `restart: always`; two replicas once memory allows |
| Bad redirect deploy | All codes affected | Smoke test on canary code | Automatic rollback ([[QR Platform - DD-006 Infrastructure and Deployment\|DD-006]]); redirect host changes are rare and small |
| VPS down | Everything down | External probe | Restore runbook ([[QR Platform - RB-002 Restore From Backup\|RB-002]]); edge layer in M8 |
| Cache stampede on a hot code | Many concurrent PostgreSQL reads | Latency alert | Per-key single-flight on cache misses |
| Clock skew | Schedules off by the skew | NTP monitoring | `chrony` on host; schedules are minute-granular |

## 6. Capacity and performance

A cache hit is a dictionary lookup plus a 302; the budget is dominated by TLS (terminated at Cloudflare and Nginx) and logging. Target: at least 1,000 redirects per second on the VPS with p95 < 20 ms at the origin, verified by load test before M2 launch. Traffic model and headroom in [[QR Platform - Capacity Plan]].

## 7. Observability

- **SLIs** from Nginx access logs for `SHORT_DOMAIN`: share of non-5xx responses for known short IDs; latency histogram ([[QR Platform - SLOs and Error Budgets]]).
- **Metrics** (logged counters every minute): requests by response type, cache hits by layer (memory, Redis, PostgreSQL, stale), dropped scan events, invalidations received.
- **Canary:** a dedicated dynamic code probed every minute must return 302 to a known URL.

## 8. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Status code | 301, 302, 307, 308 | **302.** 301/308 are cached by browsers and break edits for repeat scanners. 307 preserves the method, irrelevant for GET scans, and is less widely handled by older in-app browsers |
| Where routes live | PostgreSQL only; Redis only; layered memory → Redis → PostgreSQL | **Layered.** PostgreSQL only adds latency and a hard dependency; Redis only loses routes on eviction or wipe |
| Propagation | Outbox only; synchronous write + invalidation | **Synchronous + invalidation, outbox as retry** (§4.6). Outbox-only made edits depend on the worker |
| Short ID format | Sequential/encoded ids (Hashids), random base62, word-based | **Random base62, 7 chars.** Sequential ids are enumerable and reveal volume; 7 chars give ~3.5 trillion combinations, keeping codes small (shorter content = lower QR version = easier to scan) |
| Edge redirects | Cloudflare Workers + KV in front | **Deferred to M8.** Strong availability gain, but eventual consistency for edits and per-request cost; can be added without changing the route model |
| Interstitial for every scan (like link previews) | Show destination before every redirect | **Rejected.** Adds a tap and a page load for every scanner; safety is handled by checks and warnings only where needed |

## 9. Security and privacy

- A redirect service is an open redirect by design; abuse is handled by [[QR Platform - DD-007 Trust and Safety|DD-007]] (checks on save, periodic re-checks, reports, warning pages).
- Redirect host database role: `SELECT` on `routing.routes` only.
- No cookies are set on `SHORT_DOMAIN` except on consent and warning interstitials, which store the scanner's choice for that code only (a warning cookie lasts at most 1 hour and is tied to the route version).
- Scan recording rules: [[QR Platform - DD-004 Scan Analytics and Privacy|DD-004]].

## 10. Testing and rollout

- Unit tests for rule evaluation and state handling; integration tests for the full chain with Testcontainers, including Redis and PostgreSQL killed mid-test.
- Load test with k6 on the VPS before M2 launch and before any release touching the redirect host.
- Rollout: shipped dark in M2 (internal canary codes only) for one week, then opened.

## 11. Open questions

| # | Question | Status |
| --- | --- | --- |
| 1 | Two redirect replicas from day one (about 380 MB more) or one with fast restart? | Decide after load test |
| 2 | Should `SHORT_DOMAIN` responses carry `Referrer-Policy: no-referrer` so destinations don't see the short link? | Leaning yes |

## 12. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | From TAS §5.3 and §6 (archived); added synchronous propagation, destination rules, failure modes, alternatives |
| 1.1 | 2026-12-19 | Added ADR-021 reference; clarified warning interstitial and continue cookie; custom slugs 6–32 and public; Redis-down salt path; RB-008 link |
