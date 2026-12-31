---
type: standard
project: "[[Social Proof Platform]]"
status: draft
version: 0.3
owner: Aniki
created: 2026-11-04
updated: 2026-12-31
tags: [social-proof-platform, standard]
---
# Social Proof Platform - API Style Guide

| | |
| --- | --- |
| **Status** | Draft, for review |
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
| State changes | A `POST` to a named action, such as `/testimonials/{id}/approve` |
| Secrets in links | Public page links carry tokens after `#`, so they never reach server logs; the page sends them in a header |

## 2. Error catalog

| Code | Status | Meaning |
| --- | --- | --- |
| `validation.failed` | 400 | One or more fields are invalid; details per field |
| `auth.required` | 401 | Not signed in, or the session has ended |
| `auth.invalid-credentials` | 401 | Wrong email or password, or email not verified yet. The three are never distinguished |
| `auth.password-wrong` | 400 | Changing the password: the current password is wrong. Not 401, because the session is still good |
| `auth.link-invalid` | 400 | The emailed link is wrong, used or expired |
| `auth.password-too-short`, `auth.password-too-long`, `auth.password-breached` | 400 | The password is refused |
| `auth.origin-refused` | 403 | The change was requested from another site |
| `resource.not-found` | 404 | Does not exist, or belongs to another workspace. The two are never distinguished |
| `form.inactive` | 410 | The collection page is closed |
| `testimonial.invalid-transition` | 409 | The action is not allowed from the current state |
| `testimonial.withdrawn` | 409 | The author has withdrawn it; it cannot be published |
| `consent.required` | 400 | Permission was not given |
| `consent.outdated` | 409 | The wording changed while the page was open; show the new wording |
| `form.outdated` | 409 | The business changed its questions while the page was open; show the new ones |
| `form.modified` | 412 | Someone else changed the form since the owner loaded it |
| `form.link-refused` | 400 | The welcome message contains a link or an address |
| `form.required-missing` | 400 | At least one question must be required |
| `photo.expired` | 409 | The uploaded photo is no longer there; the author can choose again or send without it |
| `recording.expired` | 409 | The uploaded voice recording is no longer there; the page uploads it again |
| `recording.too-large` | 413 | Over 1 MB |
| `recording.unsupported` | 415 | Not an MP3 of the kind the page makes, or longer than two minutes |
| `widget.modified` | 412 | Someone else changed the widget since the owner loaded it |
| `widget.too-many` | 409 | The business already has 20 widgets |
| `tag.exists` | 409 | The business already has a tag with this name; capitals make no difference |
| `tag.too-many` | 409 | The business already has 50 tags |
| `resource.modified` | 412 | Someone changed it since it was loaded |
| `media.unsupported` | 415 | Not an accepted image |
| `media.too-large` | 413 | Over 5 MB |
| `submission.refused` | 403 | It looks automated: the hidden field was filled in, or it was sent within 3 seconds |
| `submission.email-limited` | 429 | This address already received several private links in the last hour; send without it |
| `submission.challenge-required` | 403 | It looks suspicious. `challenge` holds a small calculation; send again with `challenge: { token, numbers }` within 10 minutes |
| `rate.limited` | 429 | Too many requests |
| `request.invalid` | 400, 413, 415 | The request cannot be read, for example broken JSON or a repeated field |
| `request.method-not-allowed` | 405 | The address exists but not with this method |
| `server.error` | 500 | Our fault; nothing about the cause is revealed |

## 3. OpenAPI requirements
Every endpoint has an `operationId`, a summary and its error statuses, which a test checks; breaking changes fail CI.

## 4. Endpoints

These serve our own front end in M1. A public API is planned for M3.

**Dashboard (session cookie)**

| Method and path | Purpose | Requirement |
| --- | --- | --- |
| `POST /v1/auth/sign-up`, `/sign-in`, `/sign-out`, `/verify-email`, `/forgot-password`, `/reset-password` | Account access | FR-001, FR-002 |
| `GET, POST /v1/workspaces` | List or create businesses; the unique address (`slug`) is made from the name and never changes | FR-003 |
| `GET, PATCH /v1/workspaces/{id}` | Read or change brand and settings | FR-003, FR-040 |
| `PUT, DELETE /v1/workspaces/{id}/logo` | Upload (the image is the request body) or remove the logo | FR-003 |
| `POST /v1/me/delete` | Delete the account with its business; the password is in the body, so this is a `POST` | FR-004 |
| `GET /v1/workspaces/{id}/onboarding` | Which steps of the new owner's guide are done, found out from what was really done | FR-022 |
| `POST /v1/workspaces/{id}/onboarding/link-shared`, `/page-shared` | The owner copied or sent an address. Only the first time is noted | FR-022 |
| `GET, PUT /v1/form` | Read or replace the business's one form. `If-Match` carries its `revision` | FR-010, FR-011 |
| `GET, POST /v1/requests`, `DELETE /v1/requests/{id}` | List (`?status=created`, `opened` or `answered`), create or forget named requests | FR-021 |
| `GET /v1/testimonials?status=&tag=&rating=&language=` | Inbox. `tag` is an id or `none`, `rating` is 1 to 5 or `none`. The counts per status follow the other filters | FR-030, capability 36 |
| `GET, POST /v1/tags`, `PATCH, DELETE /v1/tags/{id}` | The business's private tags, each with how many testimonials have it | Capability 34 |
| `PUT /v1/testimonials/{id}/tags` | Replace all tags of a testimonial: `ids` of known ones, `names` of new ones | Capability 34 |
| `GET /v1/testimonials/summary` | Figures for the home page | — |
| `PATCH /v1/me` | Change the language of the person's screens and emails | — |
| `POST /v1/me/password` | Change the password while signed in; other devices are signed out and an email says so | `auth.password-wrong` |
| `GET, DELETE /v1/testimonials/{id}` | Read or delete one | FR-030 |
| `POST /v1/testimonials/{id}/approve`, `/reject`, `/unpublish` | Decide. `If-Match` carries the `revision` from the list; repeating the same decision is harmless | FR-031 |
| `GET /v1/workspaces/{id}/photos/{photoId}` | A testimonial's photo, for its own business only | FR-013 |
| `GET /v1/workspaces/{id}/recordings/{recordingId}` | A testimonial's voice recording, for its own business only | SPP-030 |
| `GET /v1/testimonials/export?language=` | Every testimonial as CSV for Excel: `;` between cells in French, `,` in English. Statuses are included by name, so withdrawn ones stay out | FR-034 |
| `GET, POST /v1/widgets`, `GET, PUT, DELETE /v1/widgets/{id}` | Manage widgets. `PUT` replaces all settings and needs `If-Match` | FR-041 to FR-043 |
| `GET /v1/testimonials/by-id?id=…&id=…` | Up to 50 testimonials by id, for the ones picked in a widget | FR-042 |

A user with several workspaces names the active one in an `X-Workspace-Id` header, which the API checks against their memberships.

There is deliberately no endpoint that changes an author's words (FR-032).

**Public pages (no account)**

| Method and path | Purpose | Requirement |
| --- | --- | --- |
| `GET /v1/public/logos/{id}` | A business's logo, cached for ever; each upload gets a new id | FR-003 |
| `GET /v1/public/forms/{slug}` | Questions, brand, consent wording | FR-012, FR-014 |
| `POST /v1/public/forms/{slug}/photos` | Upload a photo (the image is the request body) before submitting. Erased after 24 hours if unused | FR-013 |
| `POST /v1/public/forms/{slug}/recordings` | Upload a voice recording (`audio/mpeg` is the request body) before submitting with its `recordingId`. Erased after 24 hours if unused | SPP-030 |
| `POST /v1/public/forms/{slug}/testimonials` | Submit. The page makes the `manageToken` itself; `email` is optional | FR-013 to FR-017 |
| `POST /v1/public/forms/{slug}/requests/open` | Record that a request link was opened, and learn the name to greet; token in `X-Request-Token` | FR-021 |
| `GET, DELETE /v1/public/manage`, `GET /v1/public/manage/photo`, `/recording` | View or delete; manage token in `X-Manage-Token` | FR-015 |
| `POST /v1/public/manage/withdraw` | Withdraw permission | FR-015 |
| `GET /v1/public/walls/{slug}` | Brand and up to 100 approved testimonials for the wall, kept in memory for 60 seconds. 404 when switched off (`PATCH /v1/workspaces/{id}` with `wallEnabled`) | FR-040 |
| `GET /v1/public/walls/{slug}/recordings/{recordingId}` | A voice recording on the wall, only while its testimonial is approved | SPP-030 |
| `POST /v1/public/reports` | Report a page: `page` (`form` or `wall`), `slug`, `reason` (`fake`, `mine`, `offensive`, `illegal`, `other`), optional `details` and `email` | FR-050 |

**Static files (CDN)**

| Path | Content |
| --- | --- |
| `/w/v1.js` | Widget script |
| `/s/{publicId}.json` | What a widget shows. Until the CDN exists, the API answers it |
| `/p/{publicId}/{photoId}.webp` | A photo in that widget, only while its testimonial is approved |
| `/p/{publicId}/{recordingId}.mp3` | A voice recording in that widget, under the same condition |

Suspension (FR-051) is a command on the server and is not part of this API. `GET /v1/workspaces` only says `suspended`.

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-04 | First draft (template) |
| 0.2 | 2026-12-29 | First full draft, written for the owner's review |
| 0.3 | 2026-12-29 | Codes for errors the framework answers itself |
