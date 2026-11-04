---
type: standard
project: "[[QR Platform]]"
status: approved
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, engineering, api]
---
# QR Platform - API Style Guide

| | |
| --- | --- |
| **Status** | Approved |
| **Owner** | Aniki |
| **Applies to** | Every HTTP endpoint on `API_DOMAIN`, internal (dashboard) and public (M5) alike |
| **Related** | [[QR Platform - Engineering Standards]] · [[QR Platform - DD-005 Identity and Access\|DD-005]] |

The dashboard and the future public API are the same API. Designing it for outside developers from the start keeps it consistent and avoids a rewrite in M5.

## 1. Conventions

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

## 2. Errors

Every error is `application/problem+json` (RFC 9457):

```json
{
  "type": "https://API_DOMAIN/problems/codes.limit_reached",
  "title": "Daily limit for new dynamic codes reached",
  "status": 429,
  "code": "codes.limit_reached",
  "detail": "You can create more dynamic codes tomorrow. Your existing codes are not affected.",
  "instance": "/v1/codes",
  "traceId": "00-…",
  "errors": { }
}
```

- `code` is stable and documented; clients switch on it, never on `title` or `detail`.
- `detail` is localized from `Accept-Language` (en, fr).
- Validation errors list fields in `errors` with codes, not sentences.

| Code | Status | Meaning |
| --- | --- | --- |
| `validation.failed` | 400 | One or more fields invalid |
| `auth.required` | 401 | Not signed in |
| `auth.forbidden` | 403 | Signed in, not allowed |
| `resource.not_found` | 404 | Doesn't exist or not in your workspace (same response, to avoid leaking existence) |
| `resource.conflict` | 409 | State doesn't allow the action |
| `concurrency.precondition_failed` | 412 | `If-Match` didn't match the current `ETag` |
| `concurrency.precondition_required` | 428 | Update sent without `If-Match` |
| `codes.limit_reached` | 429 | Fair-use creation limit |
| `safety.destination_blocked` | 422 | Destination failed the reputation check |
| `rate_limit.exceeded` | 429 | Too many requests; see `Retry-After` |

## 3. Resource design rules

- Nouns, plural, kebab-case; nest at most one level (`/codes/{id}/destination-history`).
- IDs are opaque strings; never expose database sequences.
- State changes that aren't plain field updates are sub-resource actions (`POST /codes/{id}/pause`), each idempotent.
- Lists support `limit`, `cursor`, filters as query parameters (`status=active&folderId=…`) and `sort` with an allow-list (`sort=-createdAt`).
- Responses never include fields the caller can't use; no internal flags or other workspaces' data.
- Long operations return `202 Accepted` with a job resource (`/v1/jobs/{id}`).

## 4. OpenAPI requirements

- Every endpoint has an `operationId` (`codes_create`, `codes_list`), summary, description, request and response examples, and all error codes it can return.
- The OpenAPI document is generated from code and published with each backend release ([[QR Platform - DD-001 System Architecture#4.3 Contracts between the repositories|DD-001 §4.3]]); a breaking change detected in CI fails the build unless it targets a new major version.

## 5. Webhooks (M5)

Signed with HMAC-SHA256 in a `Signature` header with a timestamp; retried with exponential back-off for 24 hours; events versioned like the API.

## 6. Initial endpoints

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

## 7. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | From TAS §10 (archived); added error catalog, resource rules, OpenAPI requirements |
