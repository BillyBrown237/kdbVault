---
type: adr
project: "[[URL Shortener]]"
adr: "007"
status: proposed
date: 2026-12-21
deciders: [Aniki]
tags: [url-shortener, adr, qr-platform, integration]
---
# ADR-007 · QR Platform uses the URL Shortener API and keeps a link mapping table

**Status:** proposed · **Date:** 2026-12-21 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

## Context and problem

On 2026-12-21 Aniki decided that [[QR Platform]] will not reimplement redirects. It will use this service's API and keep a table on its side, and he asked for the best way to do that.

QR Platform's dynamic codes depend on redirects for these requirements ([[QR Platform - PRD]]):
- FR-040: codes encode a short link
- FR-041: a changed destination applies on the next scan
- FR-042: history of destinations
- FR-043: pause and resume
- FR-044: schedule, expiry and scan limit
- FR-045: clear pages for non-active codes
- FR-046: no reuse
- NFR-001: 99.9% availability
- NFR-002: p95 under 20 ms at the origin
- NFR-003: redirects survive outages of other parts

A printed QR code can never be changed, so the domain inside it must work for as long as the code exists.

## Decision drivers

- One redirect implementation, not two
- QR Platform stays independent of the shortener's internals and database
- No lost or duplicated links when a call is retried
- One source of truth for destinations and clicks
- Printed codes never break

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| QR Platform calls the public API with its own API key, through one adapter; keeps a mapping table; reads statistics through the API | Clean boundary; uses the same API as everyone else; the shortener stays the single source of truth; easy to test with a fake | QR Platform's redirects are only as available as the shortener; the API must grow the features QR Platform needs |
| QR Platform reads and writes the shortener's database directly | Fast; no API work | Two apps own one schema; any change breaks the other; bypasses keys and validation |
| A shared .NET library, with each app running its own redirect service | No runtime dependency; QR Platform keeps its own SLO | Still two redirect services to run, which Aniki wants to avoid |
| QR Platform copies every click into its own tables | Its own analytics queries | Duplicate personal data and storage; sync jobs; two sources of truth |

## Decision

Proposed: **QR Platform calls the public API with its own API key, through one adapter, and keeps a mapping table.**

1. **One adapter.** QR Platform's links module talks to the shortener through a single typed client: create, change destination, disable, read statistics. Nothing else in QR Platform knows the shortener's URLs or formats. Contract tests run the adapter against the real API under Aspire.
2. **Idempotent creation.** Each create call sends an idempotency key (FR-008), so a retry after a timeout returns the same link instead of a second one.
3. **The mapping table** in QR Platform's database:

   | Column | Purpose |
   | --- | --- |
   | `qr_code_id` | QR Platform's code (primary key) |
   | `link_id` | the shortener's link id |
   | `short_code`, `short_url` | what the QR image encodes; never changes |
   | `state` | active or disabled, as last set through the API |
   | `idempotency_key` | the key used at creation |
   | `created_at`, `updated_at` | audit |

4. **Destination history.** A second table, `qr_link_events` (code, old destination, new destination, who, when), records each change made through the adapter. It answers FR-042 (history and restore) and keeps a record of every call that changed a link.
5. **Statistics stay in the shortener.** QR Platform fetches aggregates through the API when an owner opens a code's analytics, and caches them for a short time. It never copies raw clicks.
6. **Traces are not a table.** Both apps use OpenTelemetry (Aspire service defaults). The HTTP client passes the trace context, so a QR Platform request and its call to the shortener appear as one trace in the dashboard. Use the events table for business history and traces for debugging.
7. **Links created by QR Platform are tagged** (for example `source = qr`). Their clicks then count as scans, and no per-click QR flag is needed ([[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]]).

**Before QR Platform prints real codes:**
- The short links must use a domain Aniki owns, served by the shortener. Since 2026-12-29 they do: `go.dekoubrown.dev`. Printed codes are tied to that name for as long as they exist (Brief open question 11).
- The shortener must add what QR Platform needs and version 1 lacks: re-enable after disable (pause and resume), schedule and expiry, scan limit, custom status pages.
- QR Platform's SLO (99.9%, p95 under 20 ms at the origin) has to be checked against one server that runs both services ([[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare|ADR-013]]). Either it holds there, or it changes.

## Consequences

- Good: one redirect service; QR Platform stays decoupled and testable; no duplicated click data.
- Bad: QR Platform's availability is capped by the shortener's.
- Bad: QR Platform's own redirect design ([[QR Platform - DD-002 Redirect Service|DD-002]]) and its related ADRs must be superseded by a new QR Platform ADR. That change belongs to QR Platform's documents and is not made here.

## Confirmation

- A QR Platform ADR records this integration and supersedes the parts of DD-002 it replaces.
- QR Platform's adapter passes contract tests against the shortener API.

## Links

- [[URL Shortener - Brief]] · [[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare|ADR-013]] · [[QR Platform]]
