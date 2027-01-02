---
type: standard
project: "[[Social Proof Platform]]"
status: draft
version: 0.3
owner: Aniki
created: 2026-11-04
updated: 2027-01-01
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
| `correction.needs-author` | 409 | More than spelling changes; send again with `askAuthor` to ask the author |
| `correction.no-author` | 409 | The same for an imported testimonial, whose author has no private page |
| `correction.too-much` | 409 | This is rewriting, which is never allowed |
| `correction.kept` | 409 | The author wants exactly their own words |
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
| `testimonial.not-approved` | 409 | Only an approved testimonial can have a link |
| `widget.too-many` | 409 | The business already has 20 widgets |
| `request.phone-invalid` | 400 | Not a complete phone number: 9 digits for Cameroon, otherwise + and the country code |
| `import.declaration-required` | 400 | The owner did not tick the declaration |
| `import.declaration-outdated` | 409 | Its text changed; check the file again and show the new one |
| `import.limited` | 429 | More than 2,000 testimonials imported in a day |
| `tag.exists` | 409 | The business already has a tag with this name; capitals make no difference |
| `tag.too-many` | 409 | The business already has 50 tags |
| `resource.modified` | 412 | Someone changed it since it was loaded |
| `billing.closed` | 409 | Nothing is sold, because no payment provider is set up |
| `payment.phone-invalid` | 400 | Not a mobile number of Cameroon |
| `payment.limited` | 429 | Too many attempts for this number or business in an hour |
| `payment.in-progress` | 409 | Another payment of this business still waits for the phone |
| `payment.notice-refused` | 401 | A message about a payment without the provider's signature |
| `payment.not-checked` | 503 | The provider could not be asked now; it should send its message again |
| `plan.smaller` | 409 | A bigger plan is still paid for |
| `plan.far-ahead` | 409 | The plan would be paid for more than a year ahead |
| `workspace.suspended` | 409 | A suspended business cannot pay |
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
| `GET, POST /v1/forms`, `GET, PUT, DELETE /v1/forms/{id}`, `POST /v1/forms/{id}/close`, `/open` | The business's forms. The main one has the id `main` and can be neither closed nor deleted. `If-Match` carries the `revision` (SPP-046; `/v1/form` before) | FR-010, FR-011, FR-038 |
| `GET, POST /v1/requests`, `DELETE /v1/requests/{id}` | List (`?status=created`, `opened` or `answered`), create or forget named requests | FR-021 |
| `POST /v1/requests/list/check`, `POST /v1/requests/list` | Read a list of up to 200 customers; prepare a link for each. Repeating it asks nobody twice | Capability 19 |
| `GET /v1/requests/unsent` | Requests whose message the owner has not sent yet | Capability 19 |
| `POST /v1/testimonials/import/check`, `POST /v1/testimonials/import` | Read up to 500 lines and say what is wrong; add them, all or none. Repeating it adds nothing | Capability 28 |
| `POST /v1/testimonials/import/one`, `/import/photos`, `/import/screenshots` | Add one by hand or from a screenshot; its pictures are uploaded first (SPP-048) | FR-081 |
| `GET /v1/workspaces/{id}/screenshots/{id}` | A screenshot, for members of the business only | FR-081 |
| `GET /v1/testimonials?status=&tag=&rating=&language=` | Inbox. `tag` is an id or `none`, `rating` is 1 to 5 or `none`. The counts per status follow the other filters | FR-030, capability 36 |
| `GET, POST /v1/tags`, `PATCH, DELETE /v1/tags/{id}` | The business's private tags, each with how many testimonials have it | Capability 34 |
| `PUT /v1/testimonials/{id}/tags` | Replace all tags of a testimonial: `ids` of known ones, `names` of new ones | Capability 34 |
| `GET /v1/testimonials/summary` | Figures for the home page | — |
| `PATCH /v1/me` | Change the language of the person's screens and emails | — |
| `POST /v1/me/password` | Change the password while signed in; other devices are signed out and an email says so | `auth.password-wrong` |
| `GET, DELETE /v1/testimonials/{id}` | Read or delete one | FR-030 |
| `POST /v1/testimonials/{id}/approve`, `/reject`, `/unpublish` | Decide. `If-Match` carries the `revision` from the list; repeating the same decision is harmless | FR-031 |
| `PUT /v1/testimonials/{id}/correction` | Show corrected answers. More than spelling needs `askAuthor` and then waits. Needs `If-Match` | FR-032 |
| `GET /v1/testimonials/{id}/sentences`, `PUT /v1/testimonials/{id}/excerpt` | The sentences of each answer; the ones to show, by number, or `null` for everything. `PUT` needs `If-Match` | FR-032 |
| `POST /v1/public/manage/wording/agree`, `/decline`, `/keep` | The author answers a correction (with `If-Match`), or asks for exactly their own words | FR-032 |
| `GET /v1/workspaces/{id}/photos/{photoId}` | A testimonial's photo, for its own business only | FR-013 |
| `GET /v1/workspaces/{id}/recordings/{recordingId}` | A testimonial's voice recording, for its own business only | SPP-030 |
| `GET /v1/testimonials/export?language=` | Every testimonial as CSV for Excel: `;` between cells in French, `,` in English. Statuses are included by name, so withdrawn ones stay out | FR-034 |
| `GET, POST /v1/widgets`, `GET, PUT, DELETE /v1/widgets/{id}` | Manage widgets. `PUT` replaces all settings and needs `If-Match` | FR-041 to FR-043 |
| `GET /v1/testimonials/by-id?id=…&id=…` | Up to 50 testimonials by id, for the ones picked in a widget | FR-042 |
| `GET /v1/billing`, `PUT /v1/billing/details` | The plan, its limit and what each plan costs now; what invoices say about the buyer | FR-070 to FR-074 |
| `GET, POST /v1/billing/payments`, `GET /v1/billing/payments/{id}`, `POST …/{id}/cancel` | List, start, follow or stop waiting for a payment. The page makes the `key`, so repeating asks for the money once | FR-070 |
| `GET /v1/billing/invoices/{id}` | One invoice, with the payment's id | FR-073 |

A user with several workspaces names the active one in an `X-Workspace-Id` header, which the API checks against their memberships.

There is deliberately no endpoint that changes an author's words (FR-032). A testimonial's `answers` are always the original; `wording` says how it is shown (`shown`, `full`, `corrected`, `proposed`, `declined`, `kept`).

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
| `POST /v1/public/payments/notice` | The payment provider says that something happened. It only makes us ask how the payment stands | FR-070 |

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
