---
type: design-doc
project: "[[Social Proof Platform]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-04
updated: 2027-01-01
tags: [social-proof-platform, design-doc]
doc: "DD-001"
---
# Social Proof Platform - DD-001 System Architecture

| | |
| --- | --- |
| **Status** | Draft, for review |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | FR-001 to FR-051 and NFR-001 to NFR-010 in [[Social Proof Platform - PRD]] |
| **Related** | [[Social Proof Platform - Decision Log\|Decisions]] · [[Social Proof Platform - Glossary\|Glossary]] · [[Social Proof Platform - Threat Model\|Threat Model]] |

## 1. Context and scope

Nothing has been built yet. This document designs the first version (M1): a business collects written testimonials, approves them and shows them on its own site. It leaves room for voice, billing, WhatsApp and video without designing them.

The system has three very different kinds of traffic, and the design follows from keeping them apart:

- **The dashboard:** few users, private data, normal web application.
- **Public collection pages:** anonymous people sending personal data, often on slow connections.
- **Widgets:** the largest and least predictable traffic, on sites we do not control.

## 2. Goals and non-goals
**Goals**
- Keep workspaces strictly separated.
- Keep widgets fast, harmless to the host page and independent of our servers.
- Make permission provable and withdrawal effective within minutes.
- Be cheap and simple enough for one person to run.

**Non-goals**
- Several regions, automatic scaling or zero-downtime failover.
- A public API. The internal API follows the same rules so that it can be opened in M3.

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-001 to FR-004 Accounts | Accounts module with ASP.NET Core Identity and cookie sessions (4.6) |
| FR-010 to FR-017 Collection | Collection module, server-rendered page, repeat-safe submission (4.4) |
| FR-020 to FR-023 Requests, onboarding | Request links, WhatsApp share link and QR code generated in the browser |
| FR-030 to FR-034 Review | Review module and the state machine (4.3) |
| FR-040 to FR-045 Display | Snapshots and the widget script (4.5) |
| FR-050, FR-051 Safety | Safety module; suspension publishes empty snapshots |
| NFR-001, NFR-003, NFR-004 | Static snapshots on the CDN ([[SPP-ADR-003 - Widgets read a static snapshot and render in a shadow root\|ADR-003]]) |
| NFR-005 Isolation | Row-level security plus application filters ([[SPP-ADR-002 - Shared PostgreSQL database with row-level security\|ADR-002]]) |
| NFR-006, NFR-007 Privacy, erasure | Consent records, public-field allowlist, erasure job (4.4) |

## 4. Design

### 4.1 Overview

```mermaid
flowchart LR
  owner["Business owner"] --> web
  author["Author"] --> web
  visitor["Visitor on the business's site"] --> cdn
  subgraph server["Application server"]
    web["Next.js<br/>dashboard, collection page, wall"] --> api["ASP.NET Core API"]
    worker["Worker"]
  end
  api --> db[("PostgreSQL")]
  worker --> db
  api --> r2[("Object storage<br/>photos, snapshots")]
  worker --> r2
  cdn["CDN<br/>widget script, snapshots, photos"] --> r2
  worker --> mail["Email provider"]
```

| Component | Responsibility | Notes |
| --- | --- | --- |
| **Next.js** | Renders the dashboard, collection page, manage page and wall | Holds no secrets beyond its API address and never touches the database |
| **API** | All rules, permissions and data access | One application, five modules: Accounts, Collection, Review, Display, Safety |
| **Worker** | Snapshots, email, erasure, repair checks | Same code as the API, separate process |
| **PostgreSQL** | Source of truth and job outbox | Managed service with daily backups |
| **Object storage and CDN** | Photos, snapshots, widget script | Private bucket for originals, public bucket for published files |

Three host names keep trust levels apart: `app.` for the dashboard with its session cookie, `go.` for public pages, and `cdn.` for static files. The session cookie is never sent to the last two.

### 4.2 Solution structure

```text
src/
  Spp.Api/              HTTP endpoints, authentication, OpenAPI
  Spp.Worker/           job runner
  Spp.Modules/          Accounts, Collection, Review, Display, Safety
                        each: Domain, Application, Persistence
  Spp.Shared/           identifiers, clock, outbox, workspace context
tests/                  unit, integration, isolation

Separate project: Next.js application, end-to-end tests and, later, the widget
```

Modules call each other only through public interfaces or outbox events, never through each other's tables. An automated test enforces this.

### 4.3 Data model

```mermaid
erDiagram
  USER ||--o{ MEMBERSHIP : has
  WORKSPACE ||--o{ MEMBERSHIP : has
  WORKSPACE ||--o{ COLLECTION_FORM : owns
  COLLECTION_FORM ||--o{ REQUEST : "is sent as"
  COLLECTION_FORM ||--o{ TESTIMONIAL : receives
  REQUEST |o--o| TESTIMONIAL : "is answered by"
  TESTIMONIAL ||--|{ TESTIMONIAL_ANSWER : contains
  TESTIMONIAL ||--o{ CONSENT_RECORD : "is permitted by"
  TESTIMONIAL ||--o| IMPORT_RECORD : "or was brought in with"
  TESTIMONIAL ||--o{ MANAGE_TOKEN : "is managed with"
  TESTIMONIAL ||--o| PHOTO : has
  TESTIMONIAL ||--o| RECORDING : has
  WORKSPACE ||--o{ WIDGET : owns
  WIDGET ||--o{ WIDGET_ITEM : shows
  TESTIMONIAL ||--o{ WIDGET_ITEM : "appears in"
  WORKSPACE ||--o{ AUDIT_EVENT : logs
```

| Table | Main fields beyond `id`, `workspace_id` and timestamps |
| --- | --- |
| `user` | email, password hash, email verified at, language. No `workspace_id` |
| `workspace` | name, slug, logo, accent colour, default language, wall enabled, status (active, suspended, deleting) |
| `membership` | user, role (`owner` in M1) |
| `collection_form` | one per workspace: revision, and as one JSON value the welcome message, which optional fields are asked, and the questions (id, text in French and English, required). Since SPP-037 also up to twelve services (short id used in links, name, its tag) and one language written by the owner (name, code, texts of the page). No row until the owner changes the default form |
| `request` | recipient name, token (readable, because the owner sends the same link again as a reminder, and it only opens the name beside it), sent, opened and answered at, testimonial, id of the service asked about (SPP-037). For reminders: email (erased when none is left to send), language, first and second reminder at, why and when they ended. Phone, only to open the owner's WhatsApp, erased with the answer |
| `reminder_refusal` | fingerprint of a mailbox (half a SHA-256), refused at. No `workspace_id`, because a refusal counts for every business. The application can only ask about one address |
| `testimonial` | proof type, status, rating (1–5 or empty), language, author name, role, company, email, submission key, submitted, decided and withdrawn at |
| `testimonial_answer` | question text as shown, answer text, position |
| `wording` | one per testimonial that was ever corrected or shortened: corrected, agreed and proposed texts, chosen sentences by number, when the author refused or asked for their own words. The answers themselves are never changed |
| `tag`, `testimonial_tag` | name (unique per workspace, ignoring capitals); which testimonial has which tag. Private to the owner, never in a snapshot |
| `consent_record` | purposes, wording version, language, given at, withdrawn at |
| `import_record` | testimonial, source, written on, imported at and by, the owner's declaration word for word with its version and language. Takes the place of a consent record and is never presented as one |
| `manage_token` | testimonial, token hash, last used at |
| `photo` | testimonial (empty until sent), dimensions, uploaded at. The file's key is made from the ids |
| `recording` | testimonial (empty until sent), length in seconds, uploaded at. An MP3 of at most two minutes, about 600 KB. The file's key is made from the ids |
| `widget` | public id, layout, theme, selection (all approved or chosen), content revision, published revision |
| `widget_item` | widget, testimonial, position |
| `report` | page (form or public page), reason, details, reporter email, announced and closed at. The application can add one but not read its details or email |
| `operator_action` | operator name, action, target, note, time. Only the operator's commands can read or add |
| `subscription` | one per workspace that ever paid: plan, paid until, what invoices say about the buyer |
| `payment` | key made by the page, plan, months, amount, method, phone (erased when it ends), its last two digits, status, the provider's reference |
| `invoice` | number without gaps in a year, and a copy of everything it says. It has no link to the workspace, because it outlives it |
| `audit_event` | actor, action, target, time. No testimonial text |
| `outbox` | type, payload identifiers, attempts, next attempt, completed at |

Rules:
- Identifiers are UUIDv7. Public identifiers (slugs, widget ids) are separate and random where guessing matters.
- The question text is copied into each answer, so later edits to a form never change what an author replied to.
- `(form_id, submission_key)` is unique, which makes retries harmless.
- Every table with `workspace_id` has a row-level security policy, and foreign keys include `workspace_id` so that a row cannot point into another workspace.

**Testimonial states**

```mermaid
stateDiagram-v2
  [*] --> Pending : author submits
  Pending --> Approved : owner approves
  Pending --> Rejected : owner rejects
  Rejected --> Approved : owner changes mind
  Approved --> Unpublished : owner unpublishes
  Unpublished --> Approved : owner approves again
  Pending --> Withdrawn : author withdraws
  Approved --> Withdrawn : author withdraws
  Unpublished --> Withdrawn : author withdraws
  Rejected --> Withdrawn : author withdraws
  Withdrawn --> [*] : erased after 30 days
```

Only `Approved` testimonials with active consent in an active workspace are public. One function decides this, and both the wall and the snapshots use it. An author or owner can also delete from any state, which starts erasure immediately.

### 4.4 Main flows

**Submit a testimonial**

```mermaid
sequenceDiagram
  actor A as Author
  participant W as Collection page
  participant API
  participant DB as PostgreSQL
  participant K as Worker
  A->>W: Opens the link
  W->>API: Get the form by slug
  API-->>W: Questions, brand, current consent wording
  A->>W: Writes and ticks the permission box
  Note over W: Draft kept on the device
  W->>API: Upload the photo (optional)
  W->>API: Submit with a submission key and manage token
  API->>API: Validate, rate limit, spam checks
  API->>DB: Save testimonial, answers, consent and outbox row together
  API-->>W: Saved
  K->>DB: Read outbox
  K-->>A: Email a manage link, if an email was given
  K-->>K: Notify the owner by email
```

- Photos are limited to 5 MB, decoded and re-encoded by the API, which removes location data and anything hidden in the file. Uploads never attached to a testimonial are deleted after 24 hours.
- Voice recordings follow the same path (SPP-030). The page itself makes an MP3 while the author speaks, because phones record in different formats that do not all play everywhere, and MP3 does. So the server converts nothing: it checks the file piece by piece, keeps only the sound and refuses anything else. A testimonial with a recording needs no written answer.
- Turning a recording into text would be one more background job after submission, and one optional column. Nothing else has to change for it.
- The page generates both the submission key and the manage token before sending, and keeps them on the device. If the reply is lost, a retry changes nothing and the author still has the private link.
- The database keeps only token hashes, so the worker creates a second token for the emailed link. Both links work and both stop when the testimonial is erased.
- Spam checks: rate limits by address and form, a hidden field, a minimum fill time, then an invisible challenge only when those look suspicious.

As built on 2026-12-30: the challenge is a calculation on the author's own device (SHA-256, about 130,000 attempts), tied to one testimonial, so nothing is stored and no outside service is used. A report is saved first and announced by email, at most once an hour for each business. The operator's commands use the database owner's connection, which the API and worker never have, and are logged before they run. Suspension needs no empty snapshots: every public lookup finds active businesses only.

**Approve and publish**

```mermaid
sequenceDiagram
  actor O as Owner
  participant API
  participant DB as PostgreSQL
  participant K as Worker
  participant S as Object storage
  participant V as Widget on a site
  O->>API: Approve
  API->>DB: Change state, raise content revision, add outbox row
  API-->>O: Done
  K->>DB: Load public fields only
  K->>S: Write the snapshot
  K->>DB: Record the published revision
  V->>S: Fetch the snapshot through the CDN
```

- Snapshots are cached for 60 seconds in the browser and 60 seconds at the CDN, so a change normally shows within two to three minutes. The CDN may serve an old copy for up to one hour if storage fails.
- Withdrawals and deletions go to the front of the queue and also purge the CDN copy of the snapshot and photo.
- The worker writes a snapshot only if its revision is newer than the published one, so late jobs cannot restore old content.
- Every 5 minutes a check looks for widgets whose published revision is behind and rebuilds them.

**Withdraw or delete**

The author opens the manage link and confirms with a button, so that a link preview cannot trigger it. The testimonial leaves every snapshot at once. Withdrawal keeps the text privately for 30 days in case of a dispute, then erases it. Deletion erases the row, answers and photo within 24 hours and keeps only an anonymous audit entry. Backups expire after 35 days. After a restore, the erasure log is replayed before the system reopens.

Pages already copied by search engines or by the business itself are outside our control, and the consent wording says so.

As built on 2026-12-30: the private link is `/m#t=…`. The author's own device makes the token, and we store only its fingerprint, so the link cannot be shown twice; the one sent by email is a second token. The author's email is erased once that link is sent. Withdrawing beats an approval that arrives at the same moment. The business can also delete any testimonial. Deleting an account hides everything at once, then a job erases the data and files.

### 4.5 Widget

```html
<div data-spp-widget="WIDGET_ID"></div>
<script async src="https://cdn.example.com/w/v1.js"></script>
```

- The script finds each placeholder, fetches `cdn.example.com/s/WIDGET_ID.json` and draws inside a shadow root.
- It has no framework, cookies, storage, visitor identifiers or calls to the API. All content is inserted as text, and links accept only `https`.
- On any error it draws nothing and stays silent, so the host page is never damaged.
- It reserves space from the layout settings to limit page jumps, and loads images only when near the screen.
- Views come from aggregated CDN request counts, not from tracking people. As built on 2026-12-30, until there is a CDN: the API adds up openings in memory and writes daily totals per business every 10 seconds (`measurement.daily_counts`). The application can add to them, read totals over all businesses and, since SPP-033, the days of the business that is signed in, but not the table itself. That story also counts forms that someone began to fill in.

As built on 2026-12-30: the snapshot is a row in the database (`display.snapshots`), written in one transaction, so an old job can never overwrite a newer one. The wall at `/t/{slug}` reads it through the API, which keeps the answer in memory for 60 seconds. The wall adds the brand itself. When widgets are built, the CDN caches the same data. Each item also carries the language of the author's words, which screen readers need, and leaves out `id` and `photo` until a feature needs them. With SPP-030 an item can also have `recording` (`url`, `seconds`), and then `answers` may be empty. A check every 30 seconds publishes any snapshot that differs from what is approved.

As built on 2026-12-30 for widgets: `/s/{publicId}.json` is answered by the API from published copies only. A widget that shows the newest ones reads the wall's snapshot; one with picked testimonials keeps its own copy, written in the same transaction. The public fields are the same as the wall's, so nothing new becomes public. The file has `schema`, `layout`, `theme` (`mode`, `accent`, `font`), `language`, `autoplay`, `site` and `items`; items carry `language` and no `id`. Fields the owner hides are not sent. Without a CDN in front, widgets do not yet keep working when the API is down (NFR-004). Nothing is reserved before the file arrives, because the code on the website does not know the layout; the script loads 800 px ahead of the visitor instead.

As built on 2026-12-31 (SPP-034): the layout `badge` sends an empty `items` and a `badge` with `count`, `business`, `page` and up to five `people` (`name`, `photo`), all of them already public on the wall. It never carries ratings, and imported testimonials do not count. One approved testimonial can have a link, `/v/{id}`, kept in `display.shared_links`. It is not a snapshot: each visit looks up whether the testimonial is still approved, so it ends at once. Its preview picture, `/v/{id}/picture`, may be kept for four minutes. The form can be shown inside the owner's website at `/c/{slug}/embed`, in a frame. Only the websites in `accounts.workspaces.form_sites` may show it (`frame-ancestors`); every other page refuses all frames. The widget script only sets the frame's height.

As built on 2026-12-31 (SPP-038): `answers` holds what is shown, corrected and shortened. When that is an excerpt, `full` holds the whole text, and the page or widget must say "Extrait" or "Excerpt" and offer it. One method (`Shown`) decides this for the wall, the widget, the link, its picture and the export, so they cannot differ.

As built on 2026-12-31 (SPP-036): a sixth module, Billing. The public sees the approved testimonials that were approved first, up to the plan's limit. The same method decides this for the wall, widgets, links, photos and recordings, and the check every 30 seconds also publishes snapshots whose plan has ended. `branded` says whether to show our link. A provider's message is never believed: it only makes us ask the provider, and the worker asks too while a payment waits. Without a provider nothing is sold and nothing is limited.

As built on 2027-01-01 (SPP-040): no new tables. `accounts.users` gains `name`; `accounts.workspaces` gains `website`, `whatsapp`, `town`, `wall_listed`, `new_testimonials` (at once, daily, never), `withdrawal_emails` and `weekly_summary`. The daily email and the weekly summary are outbox jobs with a fixed identity per period, so they are queued only once. `GET /v1/me/data` builds the account's file when asked and stores nothing. Every configuration key is described in one list (`SettingsCheck`); in production the API and the worker refuse to start while one is missing or wrong.

As built on 2027-01-01 (SPP-041): three new tables that belong to a person, so no row policy covers them and every query names the user. `accounts.sessions` has one row for each signed-in browser; the cookie names it, and every request looks it up. `accounts.security_events` keeps 90 days of activity. `accounts.two_steps` holds the encrypted secret and the fingerprints of the recovery codes. `accounts.users` gains `pending_email`. The Data Protection keys in the database are encrypted with `Keys:Secret`, which is only on the server.

As built on 2027-01-01 (SPP-042): `accounts.platform_settings` is a single row with what counts for everybody, today `require_two_step`. `accounts.administrators` names who may change it; the application's database role can only read that table, and the operator's command on the server fills it. `/v1/admin/…` answers 404 to everybody else. The check that an open session has its second step is part of the lookup of the session, so the decision counts from the next request. `two_steps` gains `next_secret`, for moving to another phone.

As built on 2027-01-01 (SPP-043): a seventh module, Quiz, which belongs to no business. `quiz.participants` holds one row for each address, with its latest answers, when they agreed to tips, and when the score was sent. `quiz.departures` holds only fingerprints of addresses that want no more emails; the application's role cannot read it, and asks two database functions instead. `POST /v1/public/quiz` counts the points and gives the same kind of answer whether or not an email goes out. `/v1/admin/quiz` lists, exports and erases. The worker sends the emails and erases old addresses, and a restore repeats the erasures.

As built on 2027-01-01 (SPP-044 and SPP-045): a new table, `collection.automations`, holds the owner's texts and the number of days, and is deleted with the account. `collection.requests` gains `served_on`, `ask_on` and `sent_by_us`. `accounts.workspaces` gains `ask_list_emails`.

As built on 2027-01-01 (SPP-046): `collection.added_forms` holds the forms beside the main one, which keeps the business's own address and has no id. `collection.feedback` holds private feedback in a table of its own, and nothing public reads it; it is erased after 365 days. `measurement.form_counts` counts the openings of each form. A closed form answers 404 `form.closed`.

As built on 2027-01-01 (SPP-048): `collection.screenshots` holds the owner's private proof of an imported testimonial. Only members of the business can open it; no public address leads to it, and it is erased with its testimonial. The browser cuts, covers and reads the picture before sending it. Photos and screenshots that are never used are erased after 24 hours.

Example snapshot, which is the complete list of public fields:

```json
{
  "schema": 1,
  "revision": 42,
  "layout": "grid",
  "theme": { "mode": "light", "accent": "#0B6E4F" },
  "language": "fr",
  "items": [
    {
      "id": "k3v9x",
      "answers": ["Une équipe sérieuse et rapide."],
      "rating": 5,
      "author": { "name": "Awa N.", "role": "Gérante", "company": "Exemple SARL", "photo": "https://cdn.example.com/p/k3v9x.webp" },
      "date": "2026-12-01"
    }
  ]
}
```

### 4.6 Access

| Caller | Proves identity with | Can reach |
| --- | --- | --- |
| Owner | Session cookie: secure, HTTP-only, same-site, 14 days sliding | Their own workspaces |
| Author | Random 256-bit manage token; only its hash is stored | One testimonial |
| Public | Nothing | Active forms, walls, snapshots, report form |
| Operator | Separate role with two-factor sign-in, not exposed in the dashboard | Reports, suspension; each access is logged |

The API finds the workspace from the membership or the public slug, never from a value the caller can choose freely, and sets it for the database transaction. Slug lookups go through one narrow database function that returns only the workspace and form identifiers. State-changing calls are refused unless the browser's `Origin` header is the dashboard itself. The session cookie is also same-site, so no separate anti-forgery token is needed.

### 4.7 API

Endpoints and error codes are listed in the [[Social Proof Platform - API Style Guide]].

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| Application server down | Dashboard and new submissions stop; widgets continue | External probe | Automatic restart; rebuild from containers; drafts stay on the author's device |
| Database down | Same | Health check | Managed service; restore within 4 hours |
| Worker stopped or stuck | Approvals and withdrawals do not appear; emails wait | Age of the oldest job above 5 minutes | Automatic restart; repair check |
| Object storage or CDN down | Widgets draw nothing; photos missing | External probe on a test widget | Silent failure in the script; old copy served for up to an hour |
| Email provider down | No notifications; password reset delayed | Failed job rate | Retries; the dashboard still shows new testimonials |
| Bad widget release | Broken display on every customer's site | Test widget on real site builders | Release to our own site first; one-step return to the previous file |
| Payment provider down | Nobody can pay; plans keep running, with 14 days of grace | Failed or waiting payments | The worker keeps asking; the operator can enter a payment by hand |
| Junk flood on one form | Owner's inbox fills | Submissions per form | Limits per form; challenge; pause the form |
| Wrong workspace set in code | Possible data leak | Isolation suite | Database policy refuses the query |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Application shape | Monolith and Next.js, Next.js only, microservices | Monolith and Next.js: least to operate while rules stay in one place (ADR-001) |
| Isolation | Row-level security, application filters, separate databases | Row-level security: a second safety net at no extra cost (ADR-002) |
| Widget delivery | Static snapshot, iframe, live API | Static snapshot: speed and independence (ADR-003) |
| Media | R2, S3 with CDN, own disk | R2: outgoing traffic is free (ADR-004) |
| WhatsApp | Share link, API, email only | Share link: useful on day one (ADR-005) |
| Media types | Text, voice or video first | Text first: smallest useful loop (ADR-006) |
| Permission | Consent record, flag, author accounts | Consent record and private link (ADR-007) |
| Jobs | Outbox, broker, in the request | Outbox: reliable with nothing new to run (ADR-008) |
| Hosting | One EU server, container platform, local hosting | One EU server, subject to legal advice (ADR-009) |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | See the [[Social Proof Platform - Threat Model]]. Strict content security policy on our own pages, secrets outside the repository, dependency scanning in CI |
| Privacy | See the [[Social Proof Platform - Data Protection Impact Assessment\|DPIA]]. Public-field allowlist, no visitor tracking, short retention |
| Reliability | Static widgets, repeat-safe jobs, repair check, tested restore |
| Observability | OpenTelemetry traces and metrics, structured logs with identifiers only, and alerts on job age, error rate, probes and backups |
| Cost | One server, one managed database, storage and CDN. Set the monthly budget when the supplier is chosen |
| Accessibility and localization | WCAG 2.2 AA; French and English message files; carousel can be paused and used by keyboard |

## 8. Testing and rollout

Test levels are in the [[Social Proof Platform - Test Strategy]]. Rollout: our own site first, then three businesses, then the rest of the beta group. Database changes are always compatible with the previous release so that a rollback needs no data change.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Which server, database and email suppliers? | Aniki | Start of M0 |
| 2 | May Cameroonian personal data be hosted in the EU, and with what authorisation? | Aniki, with a lawyer | Before real beta data |
| 3 | Product name and domain, because snippet URLs are permanent | Aniki | Before the first external snippet |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-04 | First draft (template) |
| 0.2 | 2026-12-29 | First full draft, written for the owner's review |
