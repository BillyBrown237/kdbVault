---
type: standard
project: "[[URL Shortener]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-12-21
updated: 2026-12-22
tags: [url-shortener, standard]
---
# URL Shortener - API Style Guide

| | |
| --- | --- |
| **Status** | Draft. Anything marked *proposed* is a proposal for Aniki to accept or change. Everything else comes from the Brief, the ADRs or the stories |
| **Owner** | Aniki |
| **Applies to** | Every HTTP endpoint of the project |
| **Related** | [[URL Shortener - Brief\|Brief]] · [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis\|ADR-002]] · [[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]] · [[URL Shortener - Engineering Notes\|Engineering Notes]] · [[URL Shortener - Test Strategy\|Test Strategy]] · [[URL Shortener - Threat Model\|Threat Model]] |

The API has three kinds of callers. All of them use the same endpoints and the same rules.

| Caller | Key | Uses the API to |
| --- | --- | --- |
| The web app | The web app key, a server-side secret that never reaches a browser | Create links from the form, look up a short code that is not in Redis, send click records, store abuse reports |
| Key holders, such as [[QR Platform]] later | One key each, issued by Aniki | Create links, read details and statistics, change destinations and disable links. Only for the links created with their key |
| Aniki | The admin key | Disable any link, list abuse reports |

Sources: [[URL-ADR-005 - Next.js web app on Vercel|ADR-005]], [[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table|ADR-007]] and the [[URL Shortener - Threat Model|threat model]] (asset A4).

## 1. Conventions

| Topic | Convention | Basis |
| --- | --- | --- |
| Base URL and versioning | `/v1/…`; breaking changes only in a new major version, with `Deprecation` and `Sunset` headers | Template; [[Engineering Standards]] §2 |
| Authentication | Every `/v1` call carries an API key. No key, an unknown key or a revoked key gets `401`. The key travels in the `X-Api-Key` header (*proposed*, open question 1) | FR-007, [[URL-111]] |
| Key kinds | The web app key, the admin key and the key holders' keys are separate, and each can be rotated alone. §4 says what each may call. A valid key on an endpoint it may not call gets `403` (*proposed*) | NFR-012, [[URL-111]] |
| Ownership | A key reads and changes only the links created with it. Another key's link answers `404`, the same as a link that doesn't exist | [[URL-107]], [[URL-108]], [[URL-111]], [[URL-112]]; threat T8 |
| Resources | Plural kebab-case nouns; nest at most one level | Template |
| JSON | camelCase, enums as strings, ISO 8601 UTC. Field names use the [[URL Shortener - Glossary\|Glossary]]'s terms: `shortCode`, `destinationUrl` | Template |
| Errors | RFC 9457 problem details with a stable `code` (§2) | Template; [[URL-105]], [[URL-111]] |
| Idempotency | `Idempotency-Key` header on `POST /v1/links`. A repeat with the same key returns the same link and creates nothing (open question 2) | FR-008, [[URL-105]] |
| Rate limits | Per key; `429` with `Retry-After`. The values are not chosen yet (threat model open question 5) | NFR-012, [[URL-111]] |
| Pagination | Cursor based (`limit`, `cursor` → `items`, `nextCursor`). Version 1 has one list: `GET /v1/reports` | Template |
| Updates | `PATCH` with JSON Merge Patch (*proposed*, as in [[QR Platform - API Style Guide\|QR Platform's guide]]) | [[URL-112]] |
| Concurrency | `ETag` / `If-Match`. *Proposed for version 1:* not required, and the last change wins, because only one key can change a link | Template |
| Privacy | The API never receives a visitor's IP address or user agent: the click endpoint accepts only the fields of ADR-006. Logs never hold an API key or the query string of a destination URL | NFR-007; [[Engineering Standards]] §3.1 |
| Destinations | The API never fetches a destination URL | Threat T14 |
| Documentation | The built-in OpenAPI document (§3) | — |

### 1.1 Links as a resource

- **Fields** (*proposed* names): `shortCode`, `shortUrl`, `destinationUrl`, `state` (`active` or `disabled`), `createdAt`. These are the details FR-004 asks for, plus the short code and short URL that [[URL-105]] returns.
- **Address:** a link is addressed by its short code, `/v1/links/{shortCode}` (*proposed*, open question 3). The database's own id never appears in a response.
- **Actions:** a state change that is not a plain field update is an action, `POST /v1/links/{shortCode}/disable`. Repeating it succeeds and changes nothing. Re-enabling is not in version 1; ADR-007 lists it as needed later for QR Platform.
- **Nothing is deleted:** there is no `DELETE` on links, and a short code stays taken (NFR-004, threat T19).
- **No list of links** in version 1: no requirement asks for one, and the threat model counts on its absence (T12).
- **Responses hold only what the caller can use:** never a key, a key hash or another key's data.

## 2. Error catalog

Every error is `application/problem+json` (RFC 9457):

```json
{
  "type": "https://<domain>/problems/validation.failed",
  "title": "The destination URL is not valid",
  "status": 400,
  "code": "validation.failed",
  "detail": "The destination must be an absolute http or https URL.",
  "instance": "/v1/links",
  "errors": { "destinationUrl": ["destination.scheme_not_allowed"] }
}
```

- Clients switch on `code`, never on `title` or `detail`. A code never changes meaning once published.
- A validation error lists each field in `errors` with a reason code, so the web form can show "the reason from the API" ([[URL-109]], scenario 2). Reason codes for a destination (*proposed*): `destination.not_absolute_url`, `destination.scheme_not_allowed`, `destination.own_domain`. They cover the cases of FR-003.
- The `type` URL format is *proposed*. `<domain>` is the service's domain, which is not bought yet (Brief open question 7).
- Code names are the same as in [[QR Platform - API Style Guide|QR Platform's guide]] where the meaning is the same, because QR Platform will be a client of this API (ADR-007).

| Code | Status | Meaning | Basis |
| --- | --- | --- | --- |
| `validation.failed` | 400 | The body is malformed or a field is invalid. For a destination: not an absolute `http` or `https` URL, or it points to the shortener's own domain. Nothing is stored | FR-003; [[URL-105]] scenario 2, [[URL-112]] scenario 2 |
| `auth.required` | 401 | No key, an unknown key or a revoked key | FR-007; [[URL-111]] scenario 2 |
| `auth.forbidden` | 403 | A valid key called an endpoint reserved for another kind of key | *Proposed* |
| `resource.not_found` | 404 | The link doesn't exist, or it was created with another key. The response is the same in both cases | [[URL-107]] scenario 3, [[URL-108]] scenario 3, [[URL-111]] scenario 3, [[URL-112]] scenario 3 |
| `safety.destination_blocked` | 422 | Google Safe Browsing lists the destination. Nothing is stored | NFR-010; [[URL-116]] scenario 1. Status *proposed* |
| `safety.destination_is_shortener` | 422 | The destination is on another URL shortener. Nothing is stored | NFR-010; [[URL-116]] scenario 3. Status *proposed* |
| `safety.check_unavailable` | 503 | The Safe Browsing check could not run, so nothing is created. `Retry-After` says when to try again | NFR-010; [[URL-116]] scenario 4. Status *proposed* |
| `rate_limit.exceeded` | 429 | The key reached its rate limit. `Retry-After` says when to try again | NFR-012; [[URL-111]] scenario 4 |

## 3. OpenAPI requirements
Every endpoint has an `operationId`, examples and its error codes; breaking changes fail CI.

- The API project already references `Microsoft.AspNetCore.OpenApi` 11.0.1. It serves the document at `/openapi/v1.json`, in Development only (`Program.cs`, read 2026-12-22).
- `operationId` format (*proposed*): resource, underscore, action, such as `links_create` and `links_disable`.
- The breaking-change check is not automated yet: the repository has no CI before [[URL-104]].

## 4. Endpoints

The paths are *proposed*. What each endpoint does, and who may call it, comes from the stories unless the row says otherwise.

| Endpoint | Caller | Does | Story |
| --- | --- | --- | --- |
| `POST /v1/links` | Web app key, key holders | Creates a link from `destinationUrl`, after the destination rules and the Safe Browsing check. Returns `201` with the link. The creating key becomes its owner | [[URL-105]], [[URL-116]] |
| `GET /v1/links/{shortCode}` | The owner's key | Returns the link's details | [[URL-107]] |
| `PATCH /v1/links/{shortCode}` | The owner's key | Changes `destinationUrl`. The next redirect uses the new destination (open question 4) | [[URL-112]] |
| `POST /v1/links/{shortCode}/disable` | The owner's key; the admin key for any link | Disables the link and clears its entry in Redis | [[URL-108]] |
| `GET /v1/links/{shortCode}/statistics` | The owner's key | Returns total clicks, clicks per day, and counts by country, device type, browser, operating system and referrer domain. Bots are left out by default | [[URL-107]] |
| `GET /v1/redirects/{shortCode}` | Web app key only (*proposed*) | The lookup on a cache miss: returns the destination of an active link and puts it in Redis. Unknown and disabled codes get `404` | [[URL-106]] |
| `POST /v1/clicks` | Web app key only (threat T17) | Stores one click record with exactly the fields of ADR-006 | [[URL-107]] |
| `POST /v1/reports` | Web app key, after the Turnstile check on the server | Stores an abuse report: the short link and a reason. No reporter identity | [[URL-115]] |
| `GET /v1/reports` | Admin key | Lists open reports: link, destination, reason and time | [[URL-115]] |
| Issue and revoke keys | Aniki | Not designed. [[URL-111]] decides between an admin endpoint and a command run against the database | [[URL-111]] |
| `GET /health`, `GET /alive` | No key | Readiness and liveness, from the service defaults. They are outside `/v1` | [[URL-101]], [[URL-110]] |

The health endpoints exist only in Development unless the code enables them elsewhere. How production exposes one is open question 3 of the [[URL Shortener - Engineering Notes|Engineering Notes]].

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Which header carries the API key: `X-Api-Key` (proposed) or `Authorization: Bearer`? | Aniki | [[URL-111]] |
| 2 | Idempotency keys: how long is one remembered, is the header mandatory, and which error answers the same key sent with a different destination? QR Platform's guide keeps keys 24 hours | Aniki | [[URL-105]] |
| 3 | Is a link addressed by its short code (proposed) or by a separate id? ADR-007's mapping table has a `link_id` column next to `short_code`; with the proposal it is not needed | Aniki | [[URL-105]] |
| 4 | Is a changed destination (FR-009) checked against Safe Browsing like a new one? NFR-010 only says "before its link is created". Proposal: yes, otherwise a clean destination can be swapped for a listed one | Aniki | [[URL-112]] |
| 5 | The threat model (T4) says unknown keys are rejected "before any database work", but key hashes are stored in PostgreSQL. How is a key checked without a query on every call: a key format with a checksum, a short cache of valid key hashes, or accept one query? | Aniki | [[URL-111]] |
| 6 | Which statuses do the three Safe Browsing refusals use? Proposed in §2: `422`, `422` and `503` | Aniki | [[URL-116]] |
| 7 | Which domains count as "other URL shorteners" (NFR-010)? No list is defined, so the rule can't be tested yet | Aniki | [[URL-116]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-21 | First draft |
| 0.2 | 2026-12-22 | Filled for version 1 from the Brief, the ADRs and the stories: callers and key kinds, the basis of each convention, links as a resource, error catalog, OpenAPI facts from the code, endpoints. Proposals are marked; 7 open questions |
