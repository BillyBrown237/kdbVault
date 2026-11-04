---
type: standard
project: "[[{{Project}}]]"
status: draft
version: 0.1
owner: {{owner}}
created: {{date}}
updated: {{date}}
tags: [{{tag}}, standard]
---
# {{Project}} - API Style Guide

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | {{owner}} |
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
| 0.1 | {{date}} | First draft |
