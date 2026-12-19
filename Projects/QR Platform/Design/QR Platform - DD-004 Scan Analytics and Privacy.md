---
type: design-doc
project: "[[QR Platform]]"
doc: DD-004
status: in-review
version: 1.1
owner: Aniki
created: 2026-11-04
updated: 2026-12-19
tags: [qr-platform, design-doc]
---
# QR Platform - DD-004 Scan Analytics and Privacy

| | |
| --- | --- |
| **Status** | In review |
| **Author** | Aniki |
| **Reviewers** | Wanted: one experienced .NET or SRE reviewer outside the project |
| **Implements** | FR-016, FR-060–FR-062, NFR-006, PRD §7 metrics in [[QR Platform - PRD]] |
| **Related** | [[QR Platform - Decision Log\|Decisions]] · [[QR Platform - Glossary\|Glossary]] |

## 1. Context and scope

Owners want to know whether their codes are used. Scanners never agreed to be tracked, and often don't know a platform exists behind the code. This design gives owners useful numbers while making it technically impossible, not just against policy, for the platform to follow an individual across codes or over time. It covers the scan event pipeline, aggregates, the dashboard's metrics, platform usage counters, opt-in tracking and retention. Legal analysis is in the [[QR Platform - Data Protection Impact Assessment]].

## 2. Goals and non-goals

**Goals**
- Recording a scan never slows or blocks a redirect.
- No raw IP address is written to disk, logs included.
- Owner metrics: scans over time, distinct visitors per day, country, device type, OS, browser, referrer host; page views and link clicks.
- Scans visible in the dashboard within 5 minutes (99% of events).
- The platform's own product metrics (PRD §7) computable from aggregates alone.

**Non-goals**
- Individual-level analytics, sessions, cross-code journeys, cohorts of scanners.
- Exact unique visitors over periods longer than a day.
- Precise location or ad pixels by default (opt-in only, M3, §4.5).

## 3. Design

### 3.1 Recording a scan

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

### 3.2 Privacy mechanics

- **No raw IP is stored anywhere.** Country comes from Cloudflare's header; Nginx restores the real client IP only from Cloudflare ranges, for rate limiting in memory.
- **Visitor hash:** `SHA-256(daily_salt ‖ ip ‖ user_agent ‖ short_id)`, truncated to 8 bytes. The salt is random, created each UTC day in Redis with `SET salt:{yyyyMMdd} <random> NX EX 90000` (25-hour expiry), and Redis is excluded from backups. Each redirect host caches the current day's salt in process memory and refreshes it in the background, so recording a scan never waits on Redis. All instances share the same salt: if two create it at once, `SET NX` lets one win and the other reads it back. If Redis is down or the salt cannot be read, the host uses its cached salt if it has one; if it has none (for example, Redis is down at startup or at UTC rollover), the scan is still recorded with `visitor_hash = null`. Scans then count, but distinct visitors are undercounted and shown as an estimate. If Redis is wiped mid-day, a new salt is created and uniqueness restarts for that day; the dashboard also labels that value as an estimate. Once the salt expires, the hashes can no longer be linked to anyone. Consequence: unique visitors are exact per day only when the salt is available; for longer periods the dashboard shows the sum of daily uniques, labeled as an estimate.
- **Opt-in GPS:** coordinates come only from the consent page's browser geolocation call, rounded to 5 decimals (about 1 m) or coarser if the owner prefers.
- **Opt-in pixels:** the consent page loads the owner's tags only after the scanner accepts; the platform never receives pixel data.
- **Retention:** `scan_events` partitions older than the window (default 30 days) are dropped nightly; `scan_daily` remains while the code exists; everything goes when the code or account is deleted.

### 3.3 Platform analytics

Kept apart from owner analytics. The website sends cookie-less beacons (`POST /v1/platform/usage` with `{ tool, action }`) for tool usage; the API increments Redis counters and the worker flushes them to `platform.tool_usage_daily`. Request rates, errors and latency come from logs and health checks. No third-party analytics script on the platform's pages.

### 3.4 Data model

| Table | Grain | Retention | Notes |
| --- | --- | --- | --- |
| `analytics.scan_events` | One row per scan | 30 days (configurable, max 30) | Partitioned by day; dropping a partition is instant |
| `analytics.scan_daily` | Short ID × UTC day × country × device × OS × browser | Life of the code | `scans`, `distinct_visitors` |
| `analytics.page_clicks_daily` | Page × link × UTC day | Life of the page | Clicks per link |
| `platform.tool_usage_daily` | Tool × action × UTC day | Indefinite | No identifiers at all |

Columns of `scan_events` are listed in [[QR Platform - DD-001 System Architecture#6.2 Tables (initial)|DD-001 §6.2]].

**Distinct visitors per day** are computed once per day per code from `scan_events` (`COUNT(DISTINCT visitor_hash)`) and written to `scan_daily`; the intraday value in the dashboard is computed on the fly. Scans with a null `visitor_hash` count as scans but not as visitors. Breakdowns (country × device…) store distinct counts per combination, so they don't sum to the daily total; the dashboard shows totals from a separate total row.

### 3.5 Opt-in tracking (M3)

```mermaid
sequenceDiagram
  participant S as Scanner
  participant R as Redirect host
  participant T as Third party (owner's pixel)
  S->>R: GET /key (code has opt-in tracking)
  R-->>S: Consent page (owner named, what is collected, Accept / Continue without)
  alt Accept
    S->>R: POST /key/consent (choice + optional coordinates from browser)
    R-->>S: Page loads owner's tags, then redirects
    S->>T: Pixel request (direct, platform not involved)
  else Continue without
    S->>R: POST /key/consent (declined)
    R-->>S: 302 to destination, no tracking
  end
```

The choice is stored in a cookie scoped to that short ID for 30 days. Coordinates are rounded to the precision the owner selected (at most 5 decimals) and kept like other raw events (30 days).

### 3.6 Data volume

At 1 million scans per day, raw events (about 120 bytes per row with indexes) take roughly 3.6 GB for 30 days; daily aggregates grow by far less. Details and thresholds in [[QR Platform - Capacity Plan]].

## 4. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Distinct visitors | Cookies on `SHORT_DOMAIN`; device fingerprinting; IP stored and hashed long-term; daily-salted hash | **Daily-salted hash, per code.** Cookies need consent and fail across in-app browsers; fingerprinting is invasive and against our principles; a long-term hash is still personal data that links visits over time |
| Country | GeoIP database on the server; Cloudflare `CF-IPCountry` header | **Cloudflare header.** The IP never needs to be processed by our code; GeoIP database kept as fallback if Cloudflare is removed |
| Storage | ClickHouse; TimescaleDB; PostgreSQL partitions + daily aggregates | **PostgreSQL.** Volumes for years fit comfortably; one fewer database to run. Revisit if raw events exceed ~50 million rows per month |
| Platform analytics | Self-hosted Plausible or Umami; Google Analytics; own counters | **Own counters.** Our product metrics are few and aggregate; avoids another service and any third-party script |
| Transport | Write directly to PostgreSQL from the redirect; Redis stream; message broker | **In-memory channel → Redis stream → worker** ([[QR-ADR-017 - PostgreSQL outbox and job queue\|ADR-017]]): no I/O on the request path, survives worker restarts |

## 5. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Privacy | No raw IP stored; salt destroyed daily; per-code hashes; raw events ≤ 30 days; deletion cascades from codes and accounts |
| Security | Owners can read only their workspace's aggregates; no individual event is ever exposed through the API |
| Reliability | Losing a few seconds of events is acceptable (documented in the SLO); redirects never wait on analytics |
| Observability | Stream lag (oldest unacknowledged event age) alerts above 5 minutes ([[QR Platform - RB-008 Analytics Stream Lag|RB-008]]); dropped-event and scans-without-visitor-hash counters from redirect instances |
| Honesty in the UI | "Scans" never called "people"; distinct visitors labeled "per day" or "estimate" |

## 6. Testing and rollout

Integration tests: event round trip from redirect to `scan_daily`; retention job drops only expired partitions; deleting a code removes its rows. Privacy test: grep of logs and tables in CI for IPv4/IPv6 patterns must find nothing. Shipped with M2.

## 7. Open questions

| # | Question | Status |
| --- | --- | --- |
| 1 | Default retention 30 days or shorter (7) for raw events? | 30 until the DPIA review says otherwise |
| 2 | Show referrer host to owners at all? (Usually empty for camera scans) | Keep; cheap and occasionally useful |

## 8. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | From TAS §7 (archived); added data model grain, opt-in flow, volumes, alternatives |
| 1.1 | 2026-12-19 | Defined the visitor-salt path when Redis is down or wiped, including null hash behavior and counters |
