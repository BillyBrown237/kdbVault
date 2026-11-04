---
type: prd
project: "[[QR Platform]]"
status: draft
version: 2.3
created: 2026-11-04
tags: [qr-platform, prd, spec]
---
# QR Platform - Specification

**Product:** QR Technology Ecosystem (working name, final brand TBD) · **Type:** proprietary, free-to-use web platform · **Owner:** Aniki · **Version:** 2.3 · **Infrastructure:** Contabo VPS, 4 vCPU, 8 GB RAM, 200 GB, Ubuntu 24.04

Related: [[QR Platform]] · [[QR Platform v1 - Feature Catalog]] · [[QR Platform - Decision Log]]

> Consolidates v2.1 (foundational spec) and v2.2 (product decisions) with the review fixes of 2026-11-04. What changed is listed in [[#20. Changelog]].

---

## 1. Summary

A platform that brings together everything around QR codes: generation, design, scanning, dynamic codes, link-in-bio pages, analytics, security, barcodes, printing, developer APIs and, later, NFC, credentials and IoT. Every feature is free to use. There are no subscriptions, premium tiers or trials. The software stays proprietary. Running costs are covered by voluntary donations, reported publicly.

The project started from a personal frustration: paying about $30 per month from Cameroon, after a 7-day trial, to keep one social-links QR code working. The platform exists so nobody has to do that.

## 2. Vision

The most comprehensive QR technology ecosystem on the web: generate, customize, scan, manage, analyze, secure, integrate and automate QR codes in one place instead of several disconnected services.

## 3. Mission

- Make QR technology accessible to everyone, for free.
- Give individuals and businesses professional tools without paywalls.
- Give developers free APIs and integrations.
- Encourage secure, privacy-conscious QR use.
- Run sustainably on voluntary support, with open books.

## 4. Product principles

### 4.1 Free forever
- No mandatory subscriptions, premium tiers or paid unlocks.
- Donations never unlock features, privileges or priority.
- Fair-use limits, rate limits and anti-abuse rules are allowed only to protect infrastructure ([[QR-ADR-006 - Limits on creation never on scans|ADR-006]]).

### 4.2 Proprietary ownership
Source code, backend and internal systems stay private. Public APIs, SDKs and docs may be published ([[QR-ADR-001 - Proprietary, free-to-use platform|ADR-001]]).

### 4.3 Code permanence (new in 2.3)
A printed dynamic code keeps working as long as its owner keeps it.
- Limits apply to creating and editing, never to scans of a valid code.
- Redirects run independently of the dashboard.
- Short IDs are never reused ([[QR-ADR-007 - Short IDs are never reused|ADR-007]]).
- A code stops only if its owner pauses, expires or deletes it, deletes the account ([[QR-ADR-008 - Account deletion clears everything|ADR-008]]), or it is blocked for abuse.

### 4.4 Data portability (new in 2.3)
Users can export their codes, pages and analytics at any time, and can point dynamic codes to their own domain so they are never locked in.

### 4.5 Privacy first
User data is never sold or used for advertising profiles. Tracking beyond basic counts is opt-in per code, with scanner consent ([[QR-ADR-009 - Privacy-first analytics with opt-in tracking|ADR-009]]).

### 4.6 Incremental development
Built over several years, feature by feature. Stable, useful releases matter more than feature counts.

## 5. Feature domains

Strategic categories; the detailed list lives in [[QR Platform v1 - Feature Catalog]].

| # | Domain | Scope |
| --- | --- | --- |
| 01 | QR generation and encoding | Static and dynamic codes, 45+ content types, bulk, templates, validation |
| 02 | Design and customization | Colors, gradients, shapes, eyes, logos, frames, brand kits, scannability check |
| 03 | Scanning and decoding | Browser and camera scanner, image decode, batch, diagnostics, safety preview |
| 04 | Dynamic QR management | Editable destinations, scheduling, smart redirect rules, folders, custom domains |
| 05 | Analytics | Scans, estimated uniques, geography, devices, campaigns, exports |
| 06 | Security and privacy | URL reputation, phishing warnings, password codes, abuse detection, audit logs |
| 07 | Barcodes | EAN, UPC, Code 128/39, ITF, Codabar, GS1 DataBar, Data Matrix, PDF417, Aztec |
| 08 | NFC, RFID and identification | NFC encoding and reading, QR-to-NFC workflows (hardware-dependent) |
| 09 | Business applications | Inventory, assets, visitors, events, tickets, menus, catalogs, logistics |
| 10 | Payments and financial QR | Payment QR generation and decoding (Mobile Money, EMV, crypto); no payment processing |
| 11 | Identity and credentials | Digital business cards, tickets, membership, credential verification |
| 12 | Printing and manufacturing | Labels, stickers, posters, sheet layouts, print sizing and contrast |
| 13 | Developer ecosystem | REST API, webhooks, SDKs (JS, .NET, Python), playground, key management |
| 14 | AI and automation | Content and design suggestions, destination safety, natural-language generation |
| 15 | Hardware and IoT | Device identification, onboarding and maintenance workflows |
| 16 | Education and research | Learning tools, standards references, structure visualizations |
| 17 | Platform and infrastructure | Accounts, orgs, permissions, jobs, notifications, admin, transparency |
| 18 | Accessibility and localization | Languages (EN/FR first), screen readers, keyboard, high contrast, mobile-first |
| 19 | **Pages and engagement** (new in 2.3) | Link-in-bio, landing pages, menus, forms, feedback, page analytics ([[QR-ADR-012 - Link-in-bio pages in the first account release\|ADR-012]]) |

## 6. Feature registry

Every feature has an ID (`QR-GEN-001`, `QR-DES-001`, `QR-SCAN-001`, `QR-DYN-001`, `QR-ANA-001`, `QR-SEC-001`, `QR-PAGE-001`, `BAR-GEN-001`, `DEV-API-001`), a name, domain, description, user value, dependencies, security and privacy notes, status, priority, release, docs and test status, and complexity.

Lifecycle: proposed → approved → planned → in development → in testing → released → deprecated.

The registry starts as one note per feature in `Features/` of this vault ([[QR-ADR-013 - Obsidian vault as project source of truth|ADR-013]]), not as a software system. An in-app registry can follow once there is a product to register.

## 7. User types

Anonymous visitors · registered individuals · developers · businesses · organizations · administrators · platform operators.

## 8. Account policy

Accounts are for persistence, not access ([[QR-ADR-005 - Accounts for persistence, not access|ADR-005]]).

**No account needed:** static generation, customization, download, scanning, decoding, barcodes, validation, learning tools, docs. Processing runs in the browser where possible.

**Account needed:** saved library, dynamic codes, link-in-bio and landing pages, persistent analytics, campaigns, organizations, API keys, webhooks, history, templates, preferences.

**Principles:** free registration, no tiers, data export, account self-deletion, secure authentication and recovery.

## 9. Dynamic QR policy

### 9.1 Functions
Create, edit destination, activate and deactivate, schedule changes, expire, folders, names and notes, duplicate, analytics, export, bulk management, redirect rules, redirect history.

### 9.2 Fair use
- Generous allowance of codes per account, set from load tests and real costs, stored as configuration.
- Rate limits on creation, edits and API calls.
- **No scan or redirect cap on valid codes.** Traffic is throttled only when it matches attack or bot patterns, per IP or network, never per code.
- Automatic, rule-based abuse handling instead of manual review ([[QR-ADR-011 - Automatic abuse thresholds|ADR-011]]).

### 9.3 Reliability rule
If an account reaches a limit, new creation pauses; existing codes keep working; the user sees a clear explanation; no donation is ever needed to restore access. A dashboard outage must not affect redirects.

### 9.4 Ownership and lifecycle
Each dynamic code has a public short ID, owner, destination, status, timestamps, optional expiry and optional analytics settings.

### 9.5 Deletion
- Deleting a code warns that printed copies may exist, and shows its scan activity.
- Deleting an account deletes all data. Its codes show a neutral page: nothing here, contact whoever printed the code. The page never names the former owner. The warning shows how many active codes will stop and offers an export first. Stated in the terms of use.
- Short IDs stay reserved forever as tombstones holding no personal data.

## 10. Analytics and privacy

### 10.1 Platform analytics
Visitors, active users, popular tools, codes generated, operations success and failure, feature adoption, API volume, errors, response times, resource use, aggregate retention, coarse geography. Separate data model and permissions from owner analytics.

### 10.2 Owner analytics (default)
Scan events, estimated unique visitors (labeled as estimates), trends, country, device, browser and OS categories, referrer, campaign performance, code comparison.

### 10.3 Opt-in tracking
Precise GPS location and third-party tags (Meta Pixel, Google Ads, GA4) are off by default and enabled per code.
- The owner accepts controller responsibility for that data in the terms.
- Scanners see a consent page before the redirect; GPS also needs their browser permission.
- Scanners who decline are redirected with no tracking.
- The dashboard labels these codes: interstitial page, third-party tracking.

### 10.4 Rules
Never sell data · no ad profiles · no fingerprinting · raw IPs used only to derive country, then discarded · no sensitive query parameters in analytics · no third-party ad trackers on the platform's own pages · clear privacy documentation.

### 10.5 Retention
Raw events 7–30 days depending on purpose · aggregates longer when no longer identifying · security logs per documented policy · account data while the account exists. Review against applicable privacy laws, including Cameroon's.

### 10.6 Pipeline
Scan → validate ID and destination → redirect (from Redis cache) → queue a lightweight event → background worker aggregates → dashboard. The pipeline is never a single point of failure for redirects.

```mermaid
flowchart LR
  S[Scan] --> R[Redirect service]
  R -->|cache hit| C[(Redis)]
  R -->|miss| DB[(PostgreSQL)]
  R --> D[Destination]
  R -.->|event| Q[Queue]
  Q --> W[Analytics worker]
  W --> A[(Aggregates)]
  A --> UI[Dashboard]
```

## 11. Technical architecture

### 11.1 Backend
ASP.NET Core Web API, C#, EF Core, PostgreSQL, Redis, .NET Worker Services, OpenAPI. Modular monolith ([[QR-ADR-002 - Modular monolith on ASP.NET Core|ADR-002]]); the redirect service runs as its own lightweight container from the same solution.

### 11.2 Frontend
Next.js and TypeScript ([[QR-ADR-003 - Next.js frontend|ADR-003]]); server-rendered public tool pages for SEO; client-side QR generation; accessible, reusable components.

### 11.3 Mobile
React Native app later: scanning, creation, management, offline tools, notifications.

### 11.4 Infrastructure
Ubuntu 24.04, Docker Compose, Nginx, Cloudflare in front, PostgreSQL and Redis on a private network, TLS, monitoring, centralized logs, nightly off-server backups ([[QR-ADR-004 - Contabo VPS first, migrate when funded|ADR-004]]).

### 11.5 Storage
Local disk first, behind an interface ready for S3-compatible storage (e.g. Cloudflare R2). Upload size and per-account file caps from day one.

### 11.6 Background jobs
Bulk generation, image processing, analytics aggregation, scheduled expiry, notifications, exports, URL re-checks, maintenance.

## 12. Infrastructure and migration

Stages: 1 initial VPS → 2 stabilization (backups, monitoring, security, performance) → 3 dedicated paid infrastructure → 4 scaling (separate database, scalable workers, object storage, load balancing) → 5 free the VPS for other projects.

Migrate when resource needs justify it, donations cover at least six months of projected costs, backups and restore are tested, the target is secure and reliable, and a rollback plan exists.

## 13. Funding and transparency

- Donations through external services only: Buy Me a Coffee, Selar (confirm payouts to Cameroon) and others ([[QR-ADR-010 - External donations, transparency from launch|ADR-010]]).
- No payment processing, card data or subscriptions on the platform.
- A Support page and a simple monthly costs page ship with the first public release.
- The full dashboard later reports donations, fees, expenses by category (hosting, storage, backups, domains, monitoring, security, third-party services), available funds, reserve, planned investments and history, separating verified figures from estimates.
- Project and personal funds tracked separately; tax and legal obligations checked for the chosen structure.

## 14. Security

Secure authentication and recovery, role-based authorization, input validation, parameterized queries, rate limiting, API abuse prevention, safe file handling, encryption where appropriate, TLS, secret management, audit logs, encrypted backups, dependency updates, vulnerability management. URL reputation checks and a report link ship together with dynamic QR.

## 15. Quality

A feature is released only when it works reliably and is documented: unit, integration, API, frontend, security and performance tests where relevant, error handling and accessibility checks.

## 16. Development method

Each feature: purpose → functional spec → acceptance criteria → technical design → implementation → tests → docs → release notes. Each new feature is weighed on user value, complexity, dependencies, security, privacy, infrastructure cost, performance, testing, docs and maintainability.

## 17. Priorities

Revised in 2.3: link-in-bio, logo insertion, abuse protection and donations move earlier; Priority 0 is lighter.

```mermaid
flowchart LR
  P0[P0 Foundations] --> P1[P1 Public tools]
  P1 --> P2[P2 Accounts, dynamic QR, link-in-bio]
  P2 --> P3[P3 Professional tools]
  P3 --> P4[P4 Barcodes]
  P3 --> P5[P5 Developer API]
  P4 --> P6[P6 Business solutions]
  P5 --> P6
  P6 --> P7[P7 Extended tech]
  P2 -.-> P8[P8 Infrastructure expansion]
```

**P0 — Foundations.** Repository and modular solution, Next.js app, PostgreSQL and migrations, authentication and authorization basics, Docker Compose, CI/CD, logging and error handling, test setup, security basics, off-server backups and a tested restore, basic uptime monitoring. Feature registry as vault notes.

**P1 — Public tools (first public release, no account).** Static QR for URL, text, Wi-Fi, contact/vCard, email, phone, SMS, WhatsApp, location; colors, shapes, eyes, **logo insertion**, frames; scannability check; PNG and SVG export; camera and image scanning; content validation; mobile-responsive pages in English and French; **Support page and static costs page**.

**P2 — Accounts, dynamic QR and link-in-bio.** Registration and login, dashboard, saved library, folders, dynamic QR with editable destination, redirect service, activate/deactivate, expiry, basic analytics, ownership and permissions, **link-in-bio page builder**, **URL reputation checks, report link and abuse thresholds**, data export, account deletion.

**P3 — Professional tools.** Advanced design, brand kits, print-ready PDF, bulk generation and download, templates, campaigns, smart redirect rules, code comparison, advanced analytics, landing pages and forms, opt-in tracking.

**P4 — Barcodes.** EAN, UPC, Code 128, Code 39, Data Matrix, PDF417, Aztec; scanning, validation, batch, conversion.

**P5 — Developer ecosystem.** Public API, keys, docs, generation, decoding, dynamic and analytics endpoints, rate limits, webhooks, JS and .NET SDKs, React and React Native examples, playground.

**P6 — Business solutions.** Inventory, assets, product labels, events and ticketing, restaurant menus, employee IDs, equipment, logistics.

**P7 — Extended technologies (optional, evaluated one by one).** NFC, RFID, digital credentials, IoT, payment QR integrations, automation, AI tools, education and research tools. Identity and authentication features need dedicated security review.

**P8 — Sustainability and infrastructure expansion.** Full transparency dashboard and reports, reserve tracking, dedicated infrastructure, distributed workers, object storage, database expansion, load balancing, advanced monitoring.

Order can change for dependencies, security or user demand.

## 18. Non-goals

A subscription QR generator · artificially restricted free features · open source by default · generic file sharing · a payment processor · a replacement for dedicated hardware.

## 19. Success criteria

Ordered by importance: active users and retention · successful scans and redirect uptime · dynamic QR and page usage · user satisfaction · security incidents (fewer is better) · financial sustainability · API adoption · infrastructure efficiency · documentation quality · features released (counted last, never a goal on its own).

## 20. Changelog

**2.3 (2026-11-04)**
- Added principles 4.3 code permanence and 4.4 data portability.
- Added domain 19, Pages and engagement; link-in-bio moved into P2.
- Removed the redirect request allowance from v2.2 §3.2; scans of valid codes are never capped.
- Defined account deletion, neutral page and never-reused short IDs.
- Replaced manual high-volume review with automatic thresholds.
- Added opt-in GPS and third-party tracking with scanner consent.
- Moved logo insertion to P1; donations and a costs page to P1; abuse protection to P2.
- Lightened P0: feature registry as vault notes.
- Chose Next.js; added Cloudflare and upload caps.
- Reordered success criteria so feature count comes last.

**2.2** Product decisions: account policy, dynamic QR policy, analytics and privacy, external donations, priorities.

**2.1** Foundational specification: vision, 18 domains, registry, architecture, VPS strategy, funding, migration, roadmap.

## 21. Open questions

- [ ] Brand name and primary domain (code uses a configurable placeholder until then).
- [ ] Exact fair-use numbers, set after load tests on the VPS.
- [ ] Selar and Buy Me a Coffee payout support for Cameroon.
- [ ] Legal operating structure for receiving donations.
- [ ] Applicable privacy law review (Cameroon, plus GDPR for EU scanners).
- [ ] P1 acceptance criteria per feature.

## 22. Founding statement

QR technology should be accessible to everyone. Generating, scanning, managing and integrating QR codes should not sit behind paywalls. This platform is privately built and maintained, freely accessible, supported by voluntary contributions and transparent finances, and grows feature by feature with quality first.

*Everything QR. Beyond QR. Free to use. Privately built. Community supported.*
