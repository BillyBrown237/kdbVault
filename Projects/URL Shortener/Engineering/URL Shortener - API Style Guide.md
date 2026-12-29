---
type: standard
project: "[[URL Shortener]]"
status: draft
version: "0.21"
owner: Aniki
created: 2026-12-21
updated: 2026-12-29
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
| The web app | The web app key, a server-side secret that never reaches a browser | Create links from the form, look up a short code that a visitor opens, send click records, store abuse reports |
| Key holders, such as [[QR Platform]] later | One key each, issued by Aniki | Create links, read details and statistics, change destinations and disable links. Only for the links created with their key |
| Aniki, also through the admin dashboard ([[URL-E05]]) | An admin key | Read any link, one at a time, block any link, list and dismiss abuse reports, issue and revoke keys |

Sources: [[URL-ADR-005 - Next.js web app on Vercel|ADR-005]], [[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table|ADR-007]] and the [[URL Shortener - Threat Model|threat model]] (asset A4).

## 1. Conventions

| Topic | Convention | Basis |
| --- | --- | --- |
| Base URL and versioning | `/v1/…`; breaking changes only in a new major version, with `Deprecation` and `Sunset` headers | Template; [[Engineering Standards]] §2 |
| Authentication | Every `/v1` call carries an API key. No key, an unknown key or a revoked key gets `401`. The key travels in the `X-Api-Key` header (Aniki, 2026-12-25). A key is `usk_` followed by 43 random characters. Until the API has read its keys once, a call with a key gets `503` instead | FR-007, [[URL-111]] |
| Key kinds | The web app key, the admin key and the key holders' keys are separate, and each can be rotated alone. §4 says what each may call. A valid key on an endpoint it may not call gets `403` (*proposed*; built in [[URL-111]] for the key endpoints and in [[URL-105]] for creating links, which the admin key may not do). Only a key holder's key reads links and statistics: the web app's key owns every link of the form, and must not open them if it leaks (Aniki, 2026-12-28; [[URL-107]]). The admin key reads one link at a time through a path of its own, `/v1/admin/links/{shortCode}`, and no statistics (Aniki, 2026-12-29; [[URL-129]]) | NFR-012, [[URL-111]], [[URL-105]] |
| Ownership | A key reads and changes only the links created with it. Another key's link answers `404`, the same as a link that doesn't exist | [[URL-107]], [[URL-108]], [[URL-111]], [[URL-112]]; threat T8 |
| Resources | Plural kebab-case nouns; nest at most one level | Template |
| JSON | camelCase, enums as strings, ISO 8601 UTC. Field names use the [[URL Shortener - Glossary\|Glossary]]'s terms: `shortCode`, `destinationUrl` | Template |
| Errors | RFC 9457 problem details with a stable `code` (§2) | Template; [[URL-105]], [[URL-111]] |
| Languages | `title` and `detail` of an error are in English or French, chosen with `Accept-Language` only; any other language, or none, gives English (Aniki, 2026-12-28). The answer has `Content-Language` and `Vary: Accept-Language`. Codes, field names, dates and numbers are the same in every language | FR-011, [[URL-118]] |
| Idempotency | `Idempotency-Key` header on `POST /v1/links`, optional (Aniki, 2026-12-25). A repeat with the same key and the same destination returns the same link, with the same `201`, and creates nothing. The key is kept as long as the link, and it counts per API key: two API keys may use the same value. The same key with another destination gets `422` (`idempotency.key_reused`). A key is 1 to 255 visible ASCII characters with no space. Without the header, every request creates a link | FR-008, [[URL-105]] |
| Rate limits | Per key; `429` with `Retry-After`. 60 calls a minute for a key holder's key and for the admin key, 600 for the web app's key (Aniki, 2026-12-25). The web app's lookups of redirects are counted apart, 6,000 a minute (*proposed*), and so are the clicks it records, 6,000 a minute (Aniki, 2026-12-28). These counts are kept in the memory of the API instance. **Per visitor of the website:** 20 links an hour (Aniki, 2026-12-26) and 10 abuse reports an hour (Aniki, 2026-12-29), each counted apart in Redis; the answer is `429` with a code of its own. All the values are settings | NFR-008, NFR-012, [[URL-111]], [[URL-113]], [[URL-115]] |
| Pagination | Cursor based (`limit`, `cursor` → `items`, `nextCursor`). Version 1 has one paged list: `GET /v1/reports`, with 50 items a page by default and 100 at most (Aniki, 2026-12-29). `nextCursor` is `null` on the last page. `GET /v1/api-keys` returns every key in `items` with no cursor, because there are only a handful | Template; [[URL-111]], [[URL-115]] |
| Updates | `PATCH` with JSON Merge Patch (*proposed*, as in [[QR Platform - API Style Guide\|QR Platform's guide]]; built in [[URL-112]]). The body is sent as `application/json` or `application/merge-patch+json`. A field that cannot be changed is refused with `400`, never ignored (Aniki, 2026-12-29) | [[URL-112]] |
| Concurrency | `ETag` / `If-Match`. *Proposed for version 1:* not required, and the last change wins, because only one key can change a link | Template |
| Privacy | The API never receives a visitor's IP address or user agent: the click endpoint accepts only the fields of ADR-006, and `X-Visitor-Hash` on `POST /v1/links` and `POST /v1/reports` holds a salted hash. A value that does not look like one, such as an address, is refused. Logs never hold an API key or the query string of a destination URL | NFR-007, NFR-008; [[Engineering Standards]] §3.1 |
| Destinations | The API never fetches a destination URL | Threat T14 |
| Documentation | The built-in OpenAPI document (§3). The documentation people read is on the website, not served by the API (Aniki, 2026-12-28): the reference at `/docs`, the errors at `/docs/errors` | FR-012, [[URL-120]], [[URL-121]] |

### 1.1 Links as a resource

- **Fields** (built in [[URL-105]]): `shortCode`, `shortUrl`, `destinationUrl`, `state`, `createdAt`. These are the details FR-004 asks for, plus the short code and short URL that [[URL-105]] returns. `shortUrl` is the public address of short links, a slash and the short code; the address is the setting `Links__PublicBaseUrl` ([[URL Shortener - Engineering Notes|Engineering Notes]] §3). `state` is the link's status in the model, which has four values: `active`, `disabled`, `blocked` and `expired`. `disabled` is set by the link's owner and `blocked` by the admin key ([[URL-108]]); only `active` links redirect. Nothing sets `expired` yet: no link has an end date in version 1. The API shows the state as it is.
- **Short code:** 7 random characters from `a–z A–Z 0–9`, case-sensitive (Aniki, 2026-12-25; Brief open question 6).
- **Address:** a link is addressed by its short code, `/v1/links/{shortCode}` (Aniki, 2026-12-25). The database's own id never appears in a response.
- **Actions:** a state change that is not a plain field update is an action, `POST /v1/links/{shortCode}/disable`. Repeating it succeeds and changes nothing, except that the admin key turns a `disabled` link into a `blocked` one. A blocked link stays blocked, whatever its owner sends. Re-enabling is not in version 1; ADR-007 lists it as needed later for QR Platform.
- **Nothing is deleted:** there is no `DELETE` on links, and a short code stays taken (NFR-004, threat T19).
- **No list of links** in version 1: no requirement asks for one, and the threat model counts on its absence (T12). A test fails when a call that reads links does not name one link ([[URL-129]]).
- **For the admin key** (Aniki, 2026-12-29; [[URL-129]]): `GET /v1/admin/links/{shortCode}` returns the fields above for any link in any state, and also `updatedAt`, `disabledAt`, `source` (`form` or `apiKey`) and `apiKeyName`, the name of the key that created the link. The two dates are `null` until the link is changed or stopped. The path is its own, so the call that is documented for key holders keeps one answer for everybody. Each reading is logged with the id of the key and the short code, never the destination.
- **Responses hold only what the caller can use:** never a key, a key hash or another key's data.

### 1.2 Keys as a resource

- **Fields:** `id`, `name`, `kind` (`keyHolder`, `webApp` or `admin`), `createdAt`, `revokedAt`. The answer to issuing a key also holds `key`, this once. No other response ever holds a key or its hash.
- **Address:** `/v1/api-keys/{id}`. The id is not a secret.
- **Actions:** `POST /v1/api-keys/{id}/revoke`. Repeating it succeeds and changes nothing. A revoked key is never made valid again: a new one is issued.
- **Names are labels:** two keys may have the same name, which is how a key is rotated: issue the new one, then revoke the old one.

### 1.3 The redirect: the lookup and Redis

Built in [[URL-106]]. The web app serves the redirect and asks the API where a link goes. Only the lookup is a contract between the two repositories: what the API keeps in Redis is its own business ([[URL-ADR-011 - The web app reaches Redis only through the API|ADR-011]]).

- **The lookup:** `GET /v1/redirects/{shortCode}` answers `200` with `shortCode` and `destinationUrl`. A code that never existed, one that is not 7 letters or digits, and a link that is not active all get the same `404` (`resource.not_found`).
- **Where the answer comes from:** Redis first, then PostgreSQL. Anything in Redis but an `http` or `https` address is ignored and removed, except the mark of a link that was changed or disabled.
- **In Redis:** the key is `link:` followed by the short code. The value is the destination as plain text, the same URL the lookup returns. An entry has no expiry (Aniki, 2026-12-26). Writing one never replaces what is there.
- **Written** when a link is created, and again when the lookup had to read it from PostgreSQL. Unknown codes and links that are not active are never written.
- **When a link is changed or disabled,** its entry becomes the mark `forgotten`, which Redis deletes after an hour. Until then lookups ask PostgreSQL, and a lookup that read the link just before cannot put the old destination back ([[URL-108]], [[URL-112]]).
- **When Redis is down,** a link is disabled or changed in the database and the call answers `503` (`link.disable_incomplete`, `link.change_incomplete`), so that the caller repeats it (Aniki, 2026-12-28, for [[URL-108]]; [[URL-112]] does the same). Links are still created and still found: a failed read or write is logged with the short code and the Redis client's own error, never with the destination.

### 1.4 Clicks and statistics

Built in [[URL-107]]. The web app records, the owner of a link reads.

- **A click:** `shortCode`, `clickedAt`, `country`, `deviceType`, `browser`, `operatingSystem`, `referrerDomain`, `isBot`. All are required, and any other field is refused. What each one holds is decided in [[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]].
- **What the web app cannot tell is `unknown`;** a visitor who came from no page is `(direct)`. `clickedAt` is a moment of the last hour, kept to the second.
- **The answer is `204`,** also for a link of the public form, whose clicks are not stored. A short code that no link has gets `404`.
- **Statistics:** `shortCode`, `totalClicks`, `includesBots`, `days` (`date` and `clicks`, in UTC, without the days that have none), and five lists of `value` and `clicks`: `countries`, `deviceTypes`, `browsers`, `operatingSystems`, `referrerDomains`. Each list adds up to `totalClicks` and starts with the largest number.
- **Bots are left out,** unless the call asks for them with `?includeBots=true`.
- **The last 12 months:** older clicks are deleted (Aniki, 2026-12-28).
- **A list holds 100 values at most** (Aniki, 2026-12-28); the clicks of all the others are together under `(other)`. Without this, made-up referrers could make an answer grow without end.

### 1.5 Abuse reports

Built in [[URL-115]]. The website sends them, Aniki reads them.

- **To send:** `shortCode` and `reason`, which is `phishing`, `malware`, `spam` or `other` (Aniki, 2026-12-29). Any other field is refused, so that a report never says who sent it.
- **Only an active link** can be reported. A disabled, a blocked and an unknown link get the same `404` (Aniki, 2026-12-29).
- **To read:** `shortCode`, `destinationUrl`, `state`, `reason` and `reportedAt`, the oldest first. The destination and the state are those the link has now.
- **A report is open** until its link is blocked or Aniki dismisses it (Aniki, 2026-12-29). The reports of a link that its owner disabled stay open (Aniki, 2026-12-29). A report that arrives after a dismissal is open.
- **To dismiss:** `POST /v1/links/{shortCode}/reports/dismiss` closes every open report of a link, which keeps working. The answer holds `shortCode` and `dismissedReports`, a number; repeating the call gives `0`.

## 2. Error catalog

Every error is `application/problem+json` (RFC 9457):

```json
{
  "type": "https://go.dekoubrown.dev/docs/errors#validation.failed",
  "title": "The request is not valid",
  "status": 400,
  "code": "validation.failed",
  "detail": "Only http and https destinations are accepted.",
  "instance": "/v1/links",
  "errors": { "destinationUrl": ["destination.scheme_not_allowed"] }
}
```

- Clients switch on `code`, never on `title` or `detail`. A code never changes meaning once published. The two texts are for people: a client may show them as they are ([[URL-118]]).
- When fields are refused, `detail` gives the reason of each in words, one sentence per field, and `errors` gives the same reasons as codes ([[URL-118]]).
- A validation error lists each field in `errors` with a reason code, so the web form can show "the reason from the API" ([[URL-109]], scenario 2). Reason codes for a destination, under the field `destinationUrl` (built in [[URL-105]]): `destination.required`, `destination.not_absolute_url` (a relative path, no scheme, not a URL, or a host that looks like an IP address and is not one, such as `192.168.1.300`), `destination.scheme_not_allowed` (any scheme but `http` and `https`), `destination.own_domain` (the shortener's own domain or a name under it, also when written with a final dot) and `destination.too_long` (more than 2048 characters). They cover the cases of FR-003. For the headers: under `idempotencyKey`, `idempotencyKey.invalid` and `idempotencyKey.too_long`; under `visitorHash`, `visitorHash.invalid`. For a click, which only the web app sends: `shortCode.invalid`, `clickedAt.invalid`, `country.invalid`, `deviceType.required`, `browser.invalid`, `operatingSystem.invalid`, `referrerDomain.invalid` and `isBot.required` ([[URL-107]]). For a report: `shortCode.invalid` and `reason.required`; for the list of reports: `limit.invalid` and `cursor.invalid` ([[URL-115]]).
- A body that cannot be read (cut JSON, a value of the wrong type, a field that the call refuses, no body) gets `validation.failed` with no `errors`. A path that does not exist gets `resource.not_found`. A wrong HTTP method gets `405` with `request.method_not_allowed`, and the `Allow` header names the right ones. A body that is not JSON gets `415` with `request.unsupported_media_type` (Aniki, 2026-12-29; [[URL-120]]).
- `type` is the address where the website explains the error, in English and French: `/docs/errors#<code>`, one page with an entry for each code (Aniki, 2026-12-29; [[URL-120]]). It starts with the address in `Links__PublicBaseUrl`. Clients keep these addresses, so the page and the entries may not move. `instance` holds the path of the request without its query string.
- A new code is explained on the website before the API sends it. A check in the API repository opens the page and fails when a code is missing ([[URL-120]], scenario 3).
- A failure nobody expected, such as a database that is down, gets `500` with `service.unexpected_error`. The answer says nothing about the cause, in development too: the exception is in the log.
- Code names are the same as in [[QR Platform - API Style Guide|QR Platform's guide]] where the meaning is the same, because QR Platform will be a client of this API (ADR-007).

| Code | Status | Meaning | Basis |
| --- | --- | --- | --- |
| `validation.failed` | 400 | The body is malformed or a field is invalid. For a destination: not an absolute `http` or `https` URL, or it points to the shortener's own domain. Nothing is stored | FR-003; [[URL-105]] scenario 2, [[URL-112]] scenario 2 |
| `request.method_not_allowed` | 405 | The path exists, but not with this HTTP method | [[URL-120]] (Aniki, 2026-12-29) |
| `request.unsupported_media_type` | 415 | The `Content-Type` is missing or is not JSON | [[URL-120]] (Aniki, 2026-12-29) |
| `auth.required` | 401 | No key, an unknown key or a revoked key | FR-007; [[URL-111]] scenario 2 |
| `auth.forbidden` | 403 | A valid key called an endpoint reserved for another kind of key | *Proposed* |
| `idempotency.key_reused` | 422 | This API key already used the `Idempotency-Key` to create a link with another destination. Nothing is stored. The comparison is with the link's current destination: after a change, the original request gets this error too ([[URL-112]]) | FR-008; [[URL-105]] (Aniki, 2026-12-25) |
| `resource.not_found` | 404 | The link doesn't exist, or it was created with another key. The response is the same in both cases. On the lookup and on a report: no active link has this short code | [[URL-106]] scenario 3, [[URL-107]] scenario 3, [[URL-108]] scenario 3, [[URL-111]] scenario 3, [[URL-112]] scenario 3 |
| `link.not_active` | 409 | The link is disabled or blocked, so its destination cannot be changed | FR-009; [[URL-112]] (Aniki, 2026-12-28 and 2026-12-29) |
| `link.change_incomplete` | 503 | The new destination is saved, but Redis could not be told and may still send visitors to the old one. Repeat the call until it succeeds. `Retry-After` says when | FR-009; [[URL-112]] (Aniki, 2026-12-29) |
| `safety.destination_blocked` | 422 | Google Safe Browsing lists the destination, a folder above it or its domain. Nothing is stored. The `detail` says "may be unsafe" and credits Google, as its terms require; a client that shows this refusal to people must do the same | NFR-010; [[URL-116]] scenario 1 (Aniki, 2026-12-28) |
| `safety.destination_is_shortener` | 422 | The destination is on another URL shortener. Nothing is stored | NFR-010; [[URL-116]] scenario 3 (Aniki, 2026-12-28) |
| `safety.check_unavailable` | 503 | The Safe Browsing check could not run, so nothing is created or changed. `Retry-After` says when to try again | NFR-010; [[URL-116]] scenario 4 (Aniki, 2026-12-28) |
| `link.disable_incomplete` | 503 | The link is disabled in the database, but Redis could not be told and may bring it back. Repeat the call until it succeeds. `Retry-After` says when | FR-005; [[URL-108]] (Aniki, 2026-12-28) |
| `rate_limit.exceeded` | 429 | The key reached its rate limit. `Retry-After` says when to try again. On the public address, Nginx gives the same status and code to an address that sends more than 10 calls a second, with `title`, `status` and `code` only | NFR-012; [[URL-111]] scenario 4; [[URL-114]] scenario 3 |
| `rate_limit.visitor_exceeded` | 429 | This visitor of the website created too many links, or sent too many reports, in an hour. Nothing is stored. `Retry-After` says when to try again. Only the web app's key can get it | NFR-008; [[URL-113]] scenario 1, [[URL-115]] scenario 3 |
| `service.unavailable` | 503 | The API cannot check keys yet: it has just started, or it cannot read them from its database. `Retry-After` says when to try again | *Proposed*; built in [[URL-111]] |
| `service.unexpected_error` | 500 | The request failed for a reason that is not in the request. Nothing is said about the cause | *Proposed*; built on 2026-12-26, in the review of [[URL-106]] |

## 3. OpenAPI requirements
Every endpoint has an `operationId`, examples and its error codes; breaking changes fail CI.

- The API project already references `Microsoft.AspNetCore.OpenApi` 11.0.1. It serves the document at `/openapi/v1.json`, in Development only (`Program.cs`, read 2026-12-22).
- `operationId` format (*proposed*): resource, underscore, action, such as `links_create` and `links_disable`. The first ones exist: `apiKeys_issue`, `apiKeys_list`, `apiKeys_revoke`, `links_create`, `links_get`, `links_update`, `links_disable`, `adminLinks_get`, `redirects_get`, `clicks_record`, `statistics_get`, `reports_create`, `reports_list`, `reports_dismiss`.
- A second document, `/openapi/public.json`, also in Development only, holds just the public endpoints: those a key holder's key may call. Today they are `links_create`, `links_get`, `links_update`, `links_disable` and `statistics_get`. Each has a summary, an example, the rules of its values and the error codes of each status ([[URL-121]]).
- That document is committed as `docs/public-api.json` in the API repository. The reference on the website, `/docs`, is made from a copy of it, with its own texts in English and French ([[URL-121]]).
- A public endpoint can't change without its documentation: tests compare the API with the committed file, the file with the website's copy, and the copy with the texts ([[URL-121]], scenario 4).
- These tests show that a public endpoint changed, not whether the change breaks a client: that is judged when the change is reviewed. The other endpoints have no examples and no such check.

## 4. Endpoints

The paths are *proposed*. What each endpoint does, and who may call it, comes from the stories unless the row says otherwise.

| Endpoint | Caller | Does | Story |
| --- | --- | --- | --- |
| `POST /v1/links` | Web app key, key holders | Creates a link from `destinationUrl`, after the destination rules and the Safe Browsing check. Returns `201` with the link and a `Location` header. The creating key becomes its owner. The web app also sends `X-Visitor-Hash`, 32 to 128 letters, digits, `-` or `_`, for the limit per visitor; from another key the header is not read. Built in [[URL-105]], the check in [[URL-116]]. A repeated request with the same `Idempotency-Key` is not checked again | [[URL-105]], [[URL-116]] |
| `GET /v1/links/{shortCode}` | The owner's key | Returns the link's details, also when it is disabled. The web app's key and the admin key get `403`. Built in [[URL-107]] | [[URL-107]] |
| `PATCH /v1/links/{shortCode}` | The owner's key | Changes `destinationUrl`, after the same rules and safety check as a new link. Returns `200` with the link. Redirects use the new destination within 30 seconds. A disabled or blocked link gets `409`. The web app's key and the admin key get `403` (Aniki, 2026-12-29). Built in [[URL-112]] | [[URL-112]] |
| `POST /v1/links/{shortCode}/disable` | The owner's key; the admin key for any link | Stops the link: `disabled` for its owner, `blocked` with the admin key. No body; returns `200` with the link. Visitors get the not-found page within 30 seconds. The web app's key gets `403` (*proposed*). Built in [[URL-108]] | [[URL-108]] |
| `GET /v1/links/{shortCode}/statistics` | The owner's key | Returns total clicks, clicks per day, and counts by country, device type, browser, operating system and referrer domain, over the last 12 months. Bots are left out by default. The web app's key and the admin key get `403`. Built in [[URL-107]]; §1.4 has the details | [[URL-107]] |
| `GET /v1/admin/links/{shortCode}` | Admin key | Returns any link, whoever created it and whatever its state, with where it comes from. `404` when no link has the code. Any other key gets `403`. Each reading is logged. Not in the public description. Built in [[URL-129]]; §1.1 has the details | [[URL-129]] |
| `GET /v1/redirects/{shortCode}` | Web app key only | The lookup of the redirect: returns the destination of an active link, from Redis or else from PostgreSQL. Unknown and disabled codes get `404`. Built in [[URL-106]]; §1.3 has the details | [[URL-106]] |
| `POST /v1/clicks` | Web app key only (threat T17) | Stores one click record with exactly the fields of ADR-006. Returns `204`. Built in [[URL-107]]; §1.4 has the details | [[URL-107]] |
| `POST /v1/reports` | Web app key, after the Turnstile check on the server | Stores an abuse report: the short code and a reason. No reporter identity. Returns `204`. The web app also sends `X-Visitor-Hash`, for the limit per visitor. Built in [[URL-115]]; §1.5 has the details | [[URL-115]] |
| `GET /v1/reports` | Admin key | Lists open reports, a page at a time: link, destination, state, reason and time. Built in [[URL-115]] | [[URL-115]] |
| `POST /v1/links/{shortCode}/reports/dismiss` | Admin key | Closes the open reports of a harmless link. Returns `200` with how many. Built in [[URL-115]] | [[URL-115]] |
| `POST /v1/api-keys` | Admin key | Issues a key from `name` and `kind`. Returns `201` with the key, shown this once | [[URL-111]] |
| `GET /v1/api-keys` | Admin key | Lists every key: id, name, kind and dates | [[URL-111]] |
| `POST /v1/api-keys/{id}/revoke` | Admin key | Revokes a key. It stops working at once on the API instance that answered | [[URL-111]] |
| Command line tool, not an endpoint | Aniki | `tools/UrlShortener.Keys` issues, lists and revokes keys straight in the database. It issues the first admin key, and a running API follows within a minute | [[URL-111]] |
| `GET /health`, `GET /alive` | No key | Readiness and liveness, from the service defaults. They are outside `/v1` | [[URL-101]], [[URL-110]] |

`GET /alive` exists in Development only. Outside Development, `GET /health` answers only a call made to `localhost`, for the server's own check: through the public address it is a path that does not exist ([[URL-110]]; [[URL Shortener - Engineering Notes|Engineering Notes]], open question 3).

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Which header carries the API key: `X-Api-Key` (proposed) or `Authorization: Bearer`? **Answered 2026-12-25:** `X-Api-Key` | Aniki | Done |
| 2 | Idempotency keys: how long is one remembered, is the header mandatory, and which error answers the same key sent with a different destination? QR Platform's guide keeps keys 24 hours. **Answered 2026-12-25:** as long as the link; the header is optional; `422` | Aniki | Done |
| 3 | Is a link addressed by its short code (proposed) or by a separate id? ADR-007's mapping table has a `link_id` column next to `short_code`; with the proposal it is not needed. **Answered 2026-12-25:** by its short code | Aniki | Done |
| 4 | Is a changed destination (FR-009) checked against Safe Browsing like a new one? NFR-010 only says "before its link is created". Proposal: yes, otherwise a clean destination can be swapped for a listed one. **Answered 2026-12-28:** yes, with the same answers | Aniki | Done |
| 5 | The threat model (T4) says unknown keys are rejected "before any database work", but key hashes are stored in PostgreSQL. How is a key checked without a query on every call: a key format with a checksum, a short cache of valid key hashes, or accept one query? **Answered 2026-12-25:** the API holds the hashes of all active keys in memory and reads them again every minute, so no call costs a query. A key revoked from the command line can keep working for up to a minute | Aniki | Done |
| 6 | Which statuses do the three Safe Browsing refusals use? Proposed in §2: `422`, `422` and `503`. **Answered 2026-12-28:** as proposed | Aniki | Done |
| 7 | Which domains count as "other URL shorteners" (NFR-010)? No list is defined, so the rule can't be tested yet. **Answered 2026-12-28:** a public list, minus the short domains that open only their own site, such as `youtu.be`; a setting adds more. The list is `url-shorteners.txt` in the API repository | Aniki | Done |
| 8 | `state` shows the model's status, which has four values: `active`, `disabled`, `blocked` and `expired`. The requirements describe only active and disabled links. What sets `blocked` and `expired`, and does the API show them as they are? **Answered 2026-12-28:** the admin key sets `blocked`; nothing sets `expired` in version 1; the API shows the state as it is | Aniki | Done |
| 9 | How does someone outside ask for a key? The reference says that keys are given by hand and that requests are not open yet (Aniki, 2026-12-29) | Aniki | Before outside developers may use the API |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-21 | First draft |
| 0.2 | 2026-12-22 | Filled for version 1 from the Brief, the ADRs and the stories: callers and key kinds, the basis of each convention, links as a resource, error catalog, OpenAPI facts from the code, endpoints. Proposals are marked; 7 open questions |
| 0.3 | 2026-12-25 | From [[URL-111]]: `X-Api-Key`, the rate-limit values, keys as a resource (§1.2), the three key endpoints and the command line tool (§4), `service.unavailable` (§2), what `type` and `instance` hold for now. Open questions 1 and 5 answered |
| 0.4 | 2026-12-25 | From [[URL-105]]: Aniki's answers to open questions 2 and 3 (idempotency, links addressed by short code); the link's fields and the short code format (§1.1); the reason codes as built and `idempotency.key_reused` (§2); `links_create` (§3); what `POST /v1/links` does today (§4). Open question 8 added: the four states of the model |
| 0.5 | 2026-12-26 | From [[URL-106]]: the lookup as built and the Redis contract with the web app (§1.3), `resource.not_found` on the lookup (§2), `redirects_get` (§3), the lookup's row (§4) |
| 0.6 | 2026-12-26 | From the review of the code: `service.unexpected_error` for a `500`, which had an empty body and no `code` (§2); two cases the destination rules missed (§2); what the log holds when a Redis write fails (§1.3) |
| 0.7 | 2026-12-28 | From [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]: the web app reads Redis no more, so only the lookup is a contract (§1.3); the limit per visitor moves to the API with `X-Visitor-Hash` and `rate_limit.visitor_exceeded` (§1, §2, §4); a rate limit of their own for lookups (§1) |
| 0.8 | 2026-12-28 | From [[URL-116]]: the three refusals of the safety check as built (§2, §4). Open questions 6 and 7 answered |
| 0.9 | 2026-12-28 | From [[URL-108]]: the disable action as built (§1.1, §4), what Redis holds for a disabled link (§1.3), `link.disable_incomplete` (§2). Open question 8 answered |
| 0.10 | 2026-12-28 | From [[URL-118]]: the languages of errors (§1), refused fields explained in words and the example as built (§2). Aniki's decision: the documentation is on the website (§1 to §3; [[URL-120]], [[URL-121]]) |
| 0.11 | 2026-12-28 | From [[URL-107]]: clicks and statistics as built (§1.4, §4), their reason codes (§2) and operation ids (§3), the limit of the clicks and who reads a link (§1) |
| 0.12 | 2026-12-28 | After Aniki's review of [[URL-107]]: the limit of the clicks, who reads a link and the 100 values of a list are accepted (§1, §1.4, §4) |
| 0.13 | 2026-12-28 | From [[URL-112]]: changing a destination as built (§1, §4), the mark in Redis renamed `forgotten` (§1.3), `link.not_active` and `link.change_incomplete` (§2), `links_update` (§3). Open question 4 answered |
| 0.14 | 2026-12-29 | After Aniki's review of [[URL-112]]: its error codes, who may change a link and the refusal of other fields are accepted (§1, §2, §4) |
| 0.15 | 2026-12-29 | From [[URL-115]]: abuse reports as built (§1.5, §4), their limit per visitor and the paged list (§1), their reason codes and the wider meaning of `rate_limit.visitor_exceeded` (§2), three operation ids (§3) |
| 0.16 | 2026-12-29 | After Aniki's review of [[URL-115]]: which links can be reported, the reports that stay open and the size of a page are accepted (§1, §1.5) |
| 0.17 | 2026-12-29 | From [[URL-120]]: `type` leads to the explanation on the website, codes for `405` and `415`, and how a new code is added (§2) |
| 0.18 | 2026-12-29 | From [[URL-121]]: the description of the public endpoints, the reference on the website and the checks that keep them the same (§1, §3). Open question 9 added |
| 0.19 | 2026-12-29 | From [[URL-110]]: the health endpoints outside Development (§3) |
| 0.20 | 2026-12-29 | From [[URL-129]]: the admin key reads one link at a time, on a path of its own (§1, §1.1, §4), `adminLinks_get` (§3) |
| 0.21 | 2026-12-29 | From [[URL-114]]: Nginx's own `429` (§2) |
