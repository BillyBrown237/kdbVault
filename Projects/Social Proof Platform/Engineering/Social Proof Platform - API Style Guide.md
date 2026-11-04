---
type: standard
project: "[[Social Proof Platform]]"
status: draft
version: 0.1
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [social-proof-platform, standard]
---
# Social Proof Platform - API Style Guide

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Applies to** | Every HTTP endpoint of the project |

## 1. Conventions

| Topic | Convention |
| --- | --- |
| Base URL and versioning | `/v1/…`; breaking changes only in a new major version, with `Deprecation` and `Sunset` headers |
| Resources | Plural kebab-case nouns; nest at most one level |
| JSON | camelCase, enums as strings, ISO 8601 UTC |
| Errors | RFC 9457 problem details with a stable `code` |
| Pagination | Cursor based (`limit`, `cursor` → `items`, `nextCursor`) |
| Concurrency | `ETag` / `If-Match` |
| Idempotency | `Idempotency-Key` on creating POSTs |
| Rate limits | `429` + `Retry-After` |

## 2. Error catalog

| Code | Status | Meaning |
| --- | --- | --- |
| `validation.failed` | 400 | |

## 3. OpenAPI requirements
Every endpoint has an `operationId`, examples and its error codes; breaking changes fail CI.

## 4. Endpoints

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-04 | First draft |
