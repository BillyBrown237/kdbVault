---
type: standard
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, standard]
---
# FarmPulse - API Style Guide

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Applies to** | Every HTTP endpoint of the project |

## 1. Conventions

| Topic | Convention |
| --- | --- |
| Base URL and versioning | `/v1/…`; breaking changes only in a new major version, with `Deprecation` and `Sunset` headers. **Sync is an exception:** its old formats are accepted for as long as an app that uses them may exist |
| Resources | Plural kebab-case nouns; nest at most one level, not counting the organization. Farm data is always under `/v1/organizations/{organizationId}/…`. The farm is a filter: `?farmId=…` |
| Names | The terms of the [[FarmPulse - Glossary]]: `production-cycles`, `movements`, `sales`. Never `batches` or `chickens`, because a cycle can also be a field |
| JSON | camelCase, enums as strings, ISO 8601 UTC for moments (`enteredAt`) |
| Event dates | `eventDate` is a date without time, `2027-04-12`, in the farm's time zone. Never in the future |
| Money | Whole number in the smallest unit, with its currency: `{ "amount": 420000, "currency": "XAF" }`. Never a decimal, never text |
| Quantities | Animals as whole numbers. Weights in grams, as whole numbers, with the unit in the name: `weightGrams` |
| Identifiers | UUIDv7. The client may send the identifier of a record it creates. That is required in sync |
| Unknown and hidden values | A value that is not known is `null`. A value that this member may not see is **absent**, never `null` and never 0 |
| Calculated values | Live count, profit, death rate and dates calculated by the server are read-only. Sending one is an error |
| No update, no delete | Farm and money records cannot be changed with `PUT`, `PATCH` or `DELETE`. Correct with `POST …/{id}/corrections`, undo with `POST …/{id}/voids`. Names and settings accept `PATCH` |
| Errors | RFC 9457 problem details with a stable `code`, plus `traceId`. For a field: `errors` with the name of the field and its own `code` |
| Language of errors | `title` and `detail` follow `Accept-Language`, French by default. Clients choose their text from `code`, never from `detail` |
| Pagination | Cursor based (`limit`, `cursor` → `items`, `nextCursor`). Default 50, at most 200. No total count unless it is asked for |
| Filters and sorting | `?status=active&from=2027-04-01&to=2027-04-30`, `?sort=-eventDate`. An unknown filter is an error |
| Concurrency | `ETag` / `If-Match` on names and settings changed online |
| Idempotency | `Idempotency-Key` on creating POSTs, kept 24 hours. In sync, the operation identifier plays this role for ever |
| Rate limits | `429` + `Retry-After` |
| Authentication | `Authorization: Bearer …`, access token of 24 hours ([[FP-ADR-017 - Sign in with a phone number and an SMS code\|ADR-017]]). API keys from M6 |
| Who and where | The person, the role and the rights come from the session, never from the body |
| Missing or forbidden | A record of another organization answers `404`, exactly like a record that does not exist. `403` is only for a member who can see the record but may not do this |
| Personal data | Never a phone number, a name, an amount or a code in a URL, because URLs are written in logs |
| Compression | gzip accepted and sent. Requests up to 1 MB after decompression. Photos in parts |
| Time of the server | Every answer has the `Date` header. Sync also gives `serverTime` |
| Long work | `202` with a job address, for an export for example. Never a request that lasts more than a few seconds |

Every endpoint answers 95% of requests in under 300 ms (NFR-003).

**Example of an error**

```json
{
  "type": "https://docs.example/errors/count.below_zero",
  "title": "Plus de sorties que d'animaux vivants",
  "status": 422,
  "code": "count.below_zero",
  "detail": "Le 13/04/2027, il manque 3 animaux.",
  "params": { "date": "2027-04-13", "missing": 3 },
  "traceId": "4bf92f35"
}
```

`params` gives the values, so that the app can write its own sentence. The address in `type` is a placeholder until a public domain is chosen.

## 2. Error catalog

A code never changes its meaning and is never used again for something else. Statuses: `400` the request cannot be read, `401` no valid session, `403` not allowed, `404` not found, `409` the state does not allow it, `422` a farm rule refuses it, `429` too many requests.

In sync, the request itself answers `200` and each operation carries its own code ([[FarmPulse - DD-003 Offline Sync|DD-003]], section 4.3). *Review* means that the record is kept and shown to a person.

| Code | Status | Meaning |
| --- | --- | --- |
| `validation.failed` | 400 | A field is missing or has the wrong form. `errors` lists them |
| `request.too_large` | 413 | More than 1 MB after decompression. Send less at a time |
| `request.rate_limited` | 429 | Too many requests. See `Retry-After` |
| `idempotency.key_reused` | 409 | The same key was used with another content |
| `auth.code_invalid` | 401 | The SMS code is wrong |
| `auth.code_expired` | 401 | The SMS code is older than 10 minutes |
| `auth.code_attempts_exceeded` | 429 | Too many wrong codes. Ask for a new one |
| `auth.session_expired` | 401 | The access token is too old. Use the refresh token |
| `auth.sign_in_required` | 401 | The refresh token is not valid any more. Sign in again |
| `auth.device_removed` | 401 | The owner removed this phone. The app erases the farm's data |
| `access.denied` | 403 | The role does not allow this action |
| `access.membership_ended` | 403 | The person is not a member any more. In sync: review by the owner |
| `consent.required` | 403 | The owner has not given consent for this use |
| `resource.not_found` | 404 | Does not exist, or belongs to someone else. Same answer for both |
| `resource.changed` | 412 | `If-Match` does not match. Read again |
| `cycle.closed` | 409 | The batch is closed. Payments are still accepted. In sync: review |
| `cycle.has_live_animals` | 409 | Cannot close: animals are still alive |
| `count.below_zero` | 422 | More exits than animals on a day. `params` gives the day. In sync: review |
| `group.below_zero` | 422 | More animals leave isolation than it holds. In sync: review |
| `record.event_date_in_future` | 422 | The event date has not come yet |
| `record.event_date_before_arrival` | 422 | The event date is before the animals arrived |
| `record.already_voided` | 409 | The record was already undone or corrected |
| `record.corrected_twice` | 409 | Another correction was received first. In sync: review |
| `record.read_only_field` | 400 | The field is calculated by the server |
| `transfer.species_mismatch` | 422 | Animals of two species cannot be merged |
| `payment.exceeds_rest` | 422 | The payment is higher than what is owed. In sync: review |
| `payment.sale_voided` | 409 | The sale was undone. In sync: review |
| `sale.has_payments` | 409 | Undo or move the payments before undoing the sale |
| `treatment.recorded_twice` | 409 | The same planned treatment was marked as given twice. In sync: review |
| `setting.out_of_range` | 422 | The value is outside the limits of the setting |
| `photo.type_not_allowed` | 415 | Not an accepted picture |
| `plan.limit_reached` | 403 | The plan does not include this (M3). Never used to block existing records |
| `server.unexpected` | 500 | Our fault. Nothing was saved. Try again |

**Warnings are not errors.** A sale before the safe-to-sell date, or feed given above the stock, is accepted. The record carries a `warnings` list with codes such as `sale.before_safe_date` and `feed.purchase_missing`, and the name of the person who confirmed.

**What replaced the codes of February:** `AUTH_001` and `AUTH_002` became `auth.*`, `BATCH_002` and `MORT_001` became `count.below_zero`, `FARM_001` and `FARM_002` became `resource.not_found` and `access.denied`. `BATCH_003` (closing refused because of a waiting treatment) and `FEED_001` (feed refused because of low stock) are dropped, because these actions are now allowed.

## 3. OpenAPI requirements
Every endpoint has an `operationId`, examples and its error codes; breaking changes fail CI.

- The description is generated from the code of each module, then joined into one file.
- Examples use the worked example of the project (batch B7, 1,000 chicks) and invented names. Never real farm data.
- Each endpoint states which roles may call it, and which fields disappear without the right to see money.
- The file is private until the public API opens in M6 ([[FP-237]]). The public file then holds only the public endpoints.

## 4. Endpoints

The phone uses sync for all farm records. Ordinary endpoints serve what needs the internet, and later the web console, the web view of the farm and partners. **All of them go through the same modules and the same checks.** A record created by an ordinary endpoint enters the change log like any other, so phones receive it.

Paths marked with `…` start with `/v1/organizations/{organizationId}`.

| Area | Endpoints | Milestone |
| --- | --- | --- |
| Sign-in | `POST /v1/auth/codes` · `POST /v1/auth/sessions` · `POST /v1/auth/sessions/refresh` · `DELETE /v1/auth/sessions/current` | M0 |
| Me | `GET`, `PATCH /v1/me` · `GET /v1/me/organizations` · `GET /v1/me/devices` · `DELETE /v1/me/devices/{deviceId}` | M0 |
| Consent and rights | `GET`, `POST /v1/me/consents` · `POST …/exports` · `POST /v1/me/deletion-request` · `DELETE /v1/me/deletion-request` (to cancel it) | M0 |
| **Sync** | `POST …/sync` · `GET …/sync/snapshot` ([[FarmPulse - DD-003 Offline Sync\|DD-003]]) | M0 |
| Packs | `GET /v1/packs?country=CM` (list of versions); the files are downloaded from file storage | M0 |
| Photos | `POST …/photos` · `PUT …/photos/{photoId}/parts/{number}` · `GET …/photos/{photoId}` | M1 |
| Weather | `GET …/weather?farmId=…` | M1 |
| Members | `GET …/members` · `POST …/invitations` · `PATCH`, `DELETE …/members/{memberId}` | M3 |
| Farm data for the web view | `GET …/farms`, `…/production-cycles`, `…/movements`, `…/sales`, `…/expenses`, `…/reports/{name}` | M3, [[FP-253]] |
| Administration | `/v1/admin/…`, for platform administrators and support agents only, always logged | M3 |
| Payment callbacks | `POST /v1/callbacks/payments/{provider}`. Signature checked, and never taken as proof of payment | M3 |
| Public API and webhooks | Reading all data that the key allows, writing daily records; signed events, sent again when the receiver fails | M6, [[FP-237]], [[FP-238]] |

Health checks of the server (`/health`) are outside `/v1`. They show no detail to the public.

The list for each later milestone is written with its design, before its first story starts.

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
