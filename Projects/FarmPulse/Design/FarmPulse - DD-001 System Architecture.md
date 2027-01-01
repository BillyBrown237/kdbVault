---
type: design-doc
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, design-doc]
doc: "DD-001"
---
# FarmPulse - DD-001 System Architecture

| | |
| --- | --- |
| **Status** | Draft |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | NFR-003, 006, 007, 011, 021 to 024, 026, and the frame for every FR of the [[FarmPulse - PRD]] |
| **Related** | [[FarmPulse - Decision Log\|Decisions]] · [[FarmPulse - Glossary\|Glossary]] · [[FarmPulse - DD-002 Production Engine and Packs\|DD-002]] · [[FarmPulse - DD-003 Offline Sync\|DD-003]] · [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]] · [[FarmPulse - DD-009 Plans, Cooperatives and Channels\|DD-009]] · [[FarmPulse - DD-010 Large-Farm and Partner Modules\|DD-010]] · [[FarmPulse - Capacity Plan\|Capacity Plan]] |

## 1. Context and scope

This document shows FarmPulse as a whole: the programs that run, the modules inside them, how the modules talk to each other, where data lives and what runs outside. It covers all milestones, M0 to M7.

It starts from Aniki's July 2026 architecture and keeps most of it. What changed is listed in section 6.

**Elsewhere:**

| Subject | Document |
| --- | --- |
| Production engine, activity packs, country packs, settings | [[FarmPulse - DD-002 Production Engine and Packs\|DD-002]] |
| Exchange between phone and server | [[FarmPulse - DD-003 Offline Sync\|DD-003]] |
| Broilers, pigs | [[FarmPulse - DD-004 Broiler Batches\|DD-004]], [[FarmPulse - DD-005 Pig Breeding and Litters\|DD-005]] |
| Sales, payments, costs, profit | [[FarmPulse - DD-006 Sales, Payments and Profit\|DD-006]] |
| Sign-in, organizations, roles, consent | [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]] |
| The phone app | [[FarmPulse - DD-008 Mobile App and User Experience\|DD-008]] |
| Plans, cooperatives, USSD, SMS, marketplace | [[FarmPulse - DD-009 Plans, Cooperatives and Channels\|DD-009]] |
| Modules of M6 and M7 | [[FarmPulse - DD-010 Large-Farm and Partner Modules\|DD-010]] |

## 2. Goals and non-goals

**Goals**

- One person can build, deploy, watch and repair the whole platform
- The phone works alone. The server makes the records safe and shares them
- A new farm activity or country is mostly configuration
- Modules can be added for years without breaking the first ones
- Hosting can change without a redesign

**Non-goals**

- Microservices, Kubernetes, or several regions from the start
- Building the modules of later milestones now. This map reserves their place, nothing more
- Real-time updates between phones. Sync is enough

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| NFR-026 Modules only through contracts | One internal project and one contract project per module, checked by the build (4.3) |
| NFR-021 New activity or country without code | Production and Config read packs (4.2); details in DD-002 |
| NFR-011 Separate organizations | Row-level security and a check in the application (4.6); details in DD-007 |
| NFR-006, NFR-007 Available 99.5%, 15 minutes, 4 hours | Deployment and backups (4.8), failure modes (5) |
| NFR-003, NFR-024 Speed, 1,000 people at once | Background work outside the request (4.5), growth path (4.9) |
| NFR-022 Observability without personal data | 4.10 |
| NFR-023 Cost of each organization | Usage counters (4.10) |
| FR-101 Public API | The same contracts and the same rules as the app (4.1) |
| FR-115 The farm in a web view | One web application with two separate areas (4.1); rights in DD-007 |
| FR-116 Balance of cash boxes and Mobile Money accounts ([[FP-254]]) | Finance module (4.2); rules in DD-006 |

## 4. Design

### 4.1 Overview

```mermaid
flowchart TB
  subgraph Clients
    APP["Phone app<br/>Kotlin Multiplatform"]
    WEB["Web application, M3<br/>React, static files"]
    EXT["Other systems, M6<br/>public API"]
    BASIC["Basic phones, M4<br/>USSD and SMS"]
  end
  subgraph Server
    PROXY["Web server<br/>TLS, static files"]
    API["API<br/>.NET 11, all modules"]
    WORK["Worker<br/>same code, background jobs"]
    DB[("PostgreSQL<br/>PostGIS, outbox, jobs")]
  end
  FILES[("Object storage<br/>photos, exports")]
  PROV["Providers<br/>SMS, push, weather,<br/>Mobile Money"]
  APP --> PROXY
  WEB --> PROXY
  EXT --> PROXY
  BASIC --> PROV
  PROV --> PROXY
  PROXY --> API
  API --> DB
  WORK --> DB
  API --> FILES
  WORK --> FILES
  WORK --> PROV
```

- **Two programs, one code.** The API answers requests. The worker sends messages, prepares exports and follows payments. A slow provider therefore never slows a farmer's request.
- **Every client uses the API**, and the API is the only way to the database. The same rule applies to the web application and the public API.
- **No cache server and no message broker at the start.** PostgreSQL does both jobs at this size. February planned Redis for SMS codes: a small table is enough.

**One web application, two areas (M3).** Both are built from the same React code, with the same components and translations.

| Area | For | Shows |
| --- | --- | --- |
| Farm view (FR-115, [[FP-253]]) | Owners, managers and accountants of a farm whose plan includes it | Their own farm, with the rights of their role |
| Platform console ([[FP-192]]) | Platform administrators and support agents | Accounts, packs, platform figures. Never a farm's money |

The two areas have different addresses, different sessions and different API routes. Being signed in to one gives nothing in the other. The browser works online only: recording without internet stays a strength of the phone app.

### 4.2 Modules

The 29 modules of July are kept. A module's project is created when its milestone starts, not before.

| Module | Owns | First milestone | Details |
| --- | --- | --- | --- |
| **Identity** | People, phone numbers, SMS codes, sessions, devices; API keys and company sign-in in M6 | M0 | DD-007, DD-010 |
| **Orgs** | Organizations, memberships, roles, consents; grants in M4 | M0 | DD-007 |
| **Config** | Packs, settings, message templates | M0 | DD-002 |
| **Land** | Farms; plots, soil tests and land rights in M3; sites and satellite index in M6 | M0 | DD-010 |
| **Production** | Units, cycles, groups, movements, activities, health events, yields | M0 | DD-002, DD-004, DD-005 |
| **Sync** | Change log, order of changes, conflicts | M0 | DD-003 |
| **Notifications** | SMS codes and the table of channels in M0, alerts in M1, WhatsApp and email in M3, USSD in M4, webhooks in M6 | M0 | DD-009, DD-010 |
| **Documents** | Files and account export in M0, photos and receipts in M1, export documents in M6 | M0 | DD-006, DD-010 |
| **Inventory** | Feed stock in M1, medicine and other supplies in M3 | M1 | DD-006 |
| **Finance** | Expenses, sales, payments, debts, profit; in M3, the balance of each cash box and Mobile Money account, from recorded figures only | M1 | DD-006 |
| **Advisory** | Weather in M1; advice, questions to an expert and outbreak warnings in M4 | M1 | DD-009 |
| **Entitlements** | Plans, subscriptions, vouchers | M3 | DD-009 |
| **Planning** | Plans, budgets, comparison with reality | M3 | [[FP-203]], [[FP-204]] |
| **Tasks** | Tasks given to people, daily summary | M3 | [[FP-187]], [[FP-190]] |
| **Labor** | Work done, pay, accidents, training | M3 | [[FP-188]], [[FP-189]] |
| **Analytics** | Platform figures in M3; indicators, comparisons, forecasts, signals in M7 | M3 | DD-010 |
| **Cooperative** | Members, accounts, group purchases, collective sales, support programmes | M4 | DD-009 |
| **Marketplace** | Offers, orders, market prices | M4 | DD-009 |
| **Processing** | Recipes, runs, products | M5 | [[FP-224]] |
| **Equipment** | Machines, maintenance, fuel, sensors | M6 | DD-010 |
| **Water** | Sources, irrigation, use | M6 | DD-010 |
| **Storage** | Stores, conditions, losses | M6 | DD-010 |
| **Quality** | Grades, inspections, tests | M6 | DD-010 |
| **Logistics** | Shipments, carriers | M6 | DD-010 |
| **Contracts** | Supply contracts, out-growers | M6 | DD-010 |
| **Traceability** | Lots and their history | M6 | DD-010 |
| **Certification** | Schemes, evidence, audits | M6 | DD-010 |
| **Partnerships** | Credit, insurance, subsidies | M6 | DD-010 |
| **Sustainability** | Practices, carbon data | M6 | DD-010 |

**Reminders and the death alert are not in Notifications.** The phone calculates them alone, so that they work without internet ([[FP-ADR-014 - Reminders are scheduled on the phone|ADR-014]]).

### 4.3 Inside the solution

```mermaid
flowchart LR
  API["Api"] --> P["Production"]
  API --> F["Finance"]
  W["Worker"] --> P
  W --> F
  F --> PC["Production.Contracts"]
  P --> PC
  P --> FC["Finance.Contracts"]
  F --> FC
  P --> B["Building blocks"]
  F --> B
```

Rules checked by the build ([[FP-101]], with an architecture test library such as ArchUnitNET, licence Apache-2.0):

- A module may reference the **contract** of another module, never its implementation.
- A contract holds only simple data, interfaces and events. It never exposes a database entity.
- Each module has its own PostgreSQL schema, its own EF Core context and its own migrations.
- No query and no foreign key crosses two schemas. A module keeps the identifier of a record that belongs to another one.
- The building blocks hold no farm rule: identifiers, clock, money, errors, outbox, current organization, audit.

Inside a module, one folder per use case: request, checks, work, answer. Simple classes called directly, without MediatR or AutoMapper ([[FP-ADR-002 - Modular monolith on .NET 11|ADR-002]]).

### 4.4 How modules talk

| Need | Way | Example |
| --- | --- | --- |
| An answer now | Call the contract | Finance asks Production for the live count |
| Two changes that must succeed together | Call the contract inside the same database transaction | A sale: Production removes 400 birds, Finance writes the sale |
| A reaction that can wait | An event through the outbox | A batch is closed, so Analytics updates its figures |

**The test:** if the farmer would see a wrong screen when the second step is late, use the same transaction. If not, use an event.

An operation across two modules opens one database transaction and shares it. Each module still writes only to its own schema. Only the API and the worker may start such an operation, never an event handler in the middle of another transaction.

Some events:

| Event | From | Who reacts |
| --- | --- | --- |
| `MembershipChanged` | Orgs | Sync (new access version), Notifications |
| `RecordCorrected` | Production, Finance | Analytics, Notifications (if the owner wants it) |
| `CycleClosed` | Production | Finance (final result), Analytics |
| `SubscriptionChanged` | Entitlements | Notifications |
| `PackPublished` | Config | Sync |
| `CollectiveSaleSettled` | Cooperative | Finance, Notifications |
| `LotCreated` | Traceability | Certification, Notifications (webhooks) |

An event carries identifiers, the organization, the time and a version number. It carries no names, amounts or phone numbers: a handler that needs them asks the contract.

### 4.5 Outbox and jobs

Proposed in [[FP-ADR-019 - Background work through a database outbox|ADR-019]], waiting for Aniki.

```mermaid
sequenceDiagram
  participant A as API
  participant D as PostgreSQL
  participant W as Worker
  participant S as SMS provider
  A->>D: One transaction: record + event in the outbox
  A-->>A: Answer the phone
  W->>D: Read new events
  W->>D: Create one job per reaction
  W->>D: Claim a job (row lock, others skip it)
  W->>S: Send the message
  S-->>W: Accepted
  W->>D: Job done
```

| Table (schema `platform`) | Content |
| --- | --- |
| `outbox` | Event, organization, time, handled or not |
| `jobs` | Kind, data, organization, run at, tries, last error, unique key, state: waiting, running, done, failed |

- The pair (event, reaction) is unique, so an event read twice creates one job.
- A job that has no news from its worker for a set time goes back to waiting.
- Retries wait longer each time. After the last one the job is *failed*, stays visible and raises an alert.
- No handler depends on the order of events.
- A handler runs with the organization of its event, under row-level security.
- Done jobs are deleted after 30 days (proposal).

### 4.6 Data

| Rule | Detail |
| --- | --- |
| Identifiers | UUIDv7, made where the record is born, often on the phone |
| Organization | On every row with a farm's data, with a row-level security policy ([[FP-ADR-008 - PostgreSQL with row-level security per organization\|ADR-008]]) |
| Dates | Event date and entry date ([[FP-ADR-016 - Two dates on every record\|ADR-016]]) |
| Money | A whole number in the smallest unit, with its currency. Never a decimal number of the computer |
| Counts | Calculated from movements, never stored as a total ([[FP-ADR-010 - Animal counts come from movements\|ADR-010]]) |
| Fields of a pack | JSON, checked against the pack |
| Places | PostGIS, standard GPS coordinates |
| Photos and documents | Object storage. The database keeps the address, size, type and fingerprint |
| Audit | One table that can only be added to, written in the same transaction as the action |

**The main links between modules**, by identifier only:

```mermaid
erDiagram
  ORGANIZATION ||--o{ MEMBERSHIP : has
  PERSON ||--o{ MEMBERSHIP : holds
  ORGANIZATION ||--o{ FARM : owns
  FARM ||--o{ PRODUCTION_UNIT : has
  PRODUCTION_UNIT ||--o{ PRODUCTION_CYCLE : hosts
  PRODUCTION_CYCLE ||--o{ MOVEMENT : changes
  PRODUCTION_CYCLE ||--o{ MONEY_LINE : costs
  SALE ||--|{ MOVEMENT : removes
  SALE ||--o{ PAYMENT : "is paid by"
  FARM ||--o{ STOCK_MOVEMENT : stores
```

### 4.7 Outside services, always behind an adapter

A module asks for a result ("send this SMS"). An adapter knows the supplier. The country pack says which adapter a country uses. Changing supplier changes one adapter.

| Service | First use | Adapter does | If it is down |
| --- | --- | --- | --- |
| SMS | M0 | Send, read the delivery result | Try the second supplier. [[FarmPulse - RB-002 SMS Codes Not Delivered\|RB-002]] |
| WhatsApp and email, to send messages | M3 | Send, read the delivery result | The next channel of the table ([[FP-ADR-025 - Message channels chosen by configuration\|ADR-025]]) |
| Object storage | M0 | Save, read, give a short-lived link | Records still sync. Photos wait on the phone |
| Push messages | M1 | Wake the app, show an alert | The app syncs at its next opening |
| Weather | M1 | Forecast for a rounded position | Show the last forecast with its date |
| Mobile Money | M3 | Ask for a payment, read its status | The plan does not close. [[FarmPulse - RB-004 Mobile Money Callbacks Failing\|RB-004]] |
| USSD, WhatsApp, to record | M4 | Turn a message into a record | The farmer uses another channel |
| Market prices | M4 | Read prices with place, date and source | Show the last price with its date |
| Maps and satellite | M3, M6 | Background map, vegetation index | Draw the plot without a background |
| Lenders, insurers, accounting, sensors | M6 | One adapter for each partner | The request waits in the job table |

No supplier is chosen in this document. Each choice is made in its story, after checking price, coverage in Cameroon and where data goes.

### 4.8 Environments and deployment

| Environment | Use | Data |
| --- | --- | --- |
| Local | Development, started with one command ([[FP-101]]) | Invented |
| Staging | Checking a version before farmers get it | **Generated only.** July wanted an anonymized copy of production: not before the anonymization itself has been tested |
| Production | Farmers | Real |

Hosting is proposed in [[FP-ADR-023 - Hosting for the pilot|ADR-023]]: one server with containers in the European Union, first the existing one for M0 with invented data, then a dedicated one before the first real farmer, if the lawyer agrees.

```mermaid
flowchart LR
  GIT["Change accepted"] --> CI["Build and tests"]
  CI --> IMG["Container images<br/>one version number"]
  IMG --> STG["Staging"]
  STG --> OK{"Checks pass?"}
  OK -- yes --> PROD["Production"]
  OK -- no --> GIT
  PROD --> BACK["Return to the<br/>previous version"]
```

- **Migrations are compatible with the previous version.** Add first, move the data, remove in a later release. Otherwise returning to the previous version is impossible.
- **Old phones stay supported.** A farmer may keep an old app for months. The API says which versions it accepts, and a phone that is too old keeps its records until the app is updated.
- Secrets are given to the containers by the server, never stored in the code or the images.
- Backups: the database log is copied continuously to another supplier, and a full copy is made each day. [[FarmPulse - RB-003 Restore the Database|RB-003]] describes the restore.

### 4.9 Growth path

Each step is taken when its sign appears, not before. Numbers and estimates are in the [[FarmPulse - Capacity Plan]].

| Step | Change | Sign |
| --- | --- | --- |
| 0 | One server: API, worker, database | Start |
| 1 | Database on its own machine, or managed | Paying farms depend on the service, or memory is often above 75% |
| 2 | Two copies of the API | Deployments or faults interrupt farmers, or the processor is often above 70% |
| 3 | A read copy of the database | Reports slow down the records |
| 4 | Sync and Notifications as separate programs | They need more machines than the rest |
| 5 | A complete installation per region | A country requires its data at home, or distance makes the app slow |

The signs are proposals, to adjust with real measures. Redis enters at step 2 only if two copies of the API really need to share something that PostgreSQL gives too slowly.

### 4.10 Observability

OpenTelemetry collects traces, measures and logs, so the tool that shows them can change. The choice of tool is open (question 2).

| Signal | Why | Alert |
| --- | --- | --- |
| Time between recording and arrival on the server | The promise to the farmer | Limits in the [[FarmPulse - SLOs and Error Budgets\|SLOs]] |
| Age of the oldest waiting job | The worker is stopped or blocked | Above 5 minutes |
| Share of SMS codes used | Sign-in is broken | See SLO-3 |
| Payments without a final status | Money paid, plan closed | Above 30 minutes |
| Age of the last database log copy | NFR-007 is in danger | Above 15 minutes |
| Free disk space | A full disk stops the database | Below 20% |
| Errors and slow requests | A bad version | See SLO-5 |

The limits that do not come from the SLOs are proposals.

- Logs hold identifiers, never names, phone numbers, amounts or free text.
- One number follows an operation from the phone to the last job.
- **Cost per organization:** four counters are kept per organization and month: messages sent by channel, storage used, changes received, USSD sessions. Multiplied by the prices of the suppliers, they give the cost shown in the console ([[FP-197]]).

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| The server is unreachable | Recording continues. No sync, no sign-in, no web view | Check from outside every minute | Restart, or restore on a new machine in under 4 hours |
| The database is full or stopped | Same | Disk and connection alerts | Limits and alerts; photos are not on this disk |
| The worker stops | Alerts, exports and SMS are late, SMS codes too | Age of the oldest job | Automatic restart. Jobs wait in the database |
| A bad version is deployed | Errors, or wrong figures from the server | Error rate, calculation cases | Return to the previous version; migrations compatible |
| A bad pack is published | Wrong default values for many farms | Checks before publication, reports | Publish a corrected version. Running batches keep their version |
| The SMS supplier fails | Nobody new can sign in | Share of codes used | Second supplier |
| Object storage fails | Photos wait on the phone | Errors of the adapter | Retry; records do not depend on it |
| The whole server is lost | At most 15 minutes of server data lost | Check from outside | Restore, then phones sync again |
| Every phone syncs at once after a fault | Slow answers | Waiting requests | Phones wait a random time; the server limits each organization |

After a restore, a phone may have records that the server has forgotten. How they are sent again belongs to [[FarmPulse - DD-003 Offline Sync|DD-003]] and [[FarmPulse - RB-003 Restore the Database|RB-003]].

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Shape of the backend | Modular monolith · microservices · one layered application | Modular monolith: [[FP-ADR-002 - Modular monolith on .NET 11\|ADR-002]] |
| Background work | Outbox and jobs in PostgreSQL · Hangfire · a broker | PostgreSQL, proposed: [[FP-ADR-019 - Background work through a database outbox\|ADR-019]] |
| Separation of organizations | Row-level security · filters only · one database each | Row-level security: [[FP-ADR-008 - PostgreSQL with row-level security per organization\|ADR-008]] |
| Style of the API | REST · GraphQL · gRPC | REST, as in July. Simple to read, to cache and to open to partners. See the [[FarmPulse - API Style Guide]] |
| Cache | Redis from the start · none | None. One more program to run without a need |
| Hosting | One server · managed platform · Cameroon | One server, proposed: [[FP-ADR-023 - Hosting for the pilot\|ADR-023]] |
| Web application | React · Next.js · Blazor | React: [[FP-ADR-020 - React and TypeScript for the web console\|ADR-020]] |
| Farm view and platform console | One application with two areas · two applications | One, with separate sessions and routes. Two would repeat components and translations. Separate sessions keep administrators' rights away from the farm view |

**What changed since July 2026:** .NET 11 instead of .NET 8; Kotlin Multiplatform instead of Flutter; no MediatR and no Hangfire, because of their licences; no Redis at the start; settings resolved on the phone as well; generated data in staging.

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | TLS everywhere. The database is not reachable from the internet. The application is not the owner of the tables. See the [[FarmPulse - Threat Model]] |
| Privacy | Names and phone numbers stay in the modules that need them, such as Identity, Orgs, Finance, Labor and Cooperative. Other modules keep identifiers. No personal data in events or logs. See the [[FarmPulse - Data Protection Impact Assessment\|DPIA]] |
| Reliability | The phone does not need the server to record. Every job can be repeated |
| Observability | Section 4.10 |
| Cost | Few programs, no paid platform needed at the start, a counter per organization. SMS is the cost to watch: see the [[FarmPulse - Capacity Plan]] |
| Accessibility and localization | The server sends codes and values, and the client shows the words. Texts made by the server (SMS, documents) come from templates in French and English |

## 8. Testing and rollout

- **Architecture tests** on every change: modules, schemas, policies ([[FP-101]], [[FP-103]]).
- **Tests with a real PostgreSQL** in a container, never a replacement, because row-level security and locks are part of the design.
- **Stop tests:** kill the worker and the API in the middle of an operation, then compare.
- **Restore test** in M0, then every month ([[FP-104]]).
- **Load test** at 1,000 people in M6 ([[FP-242]]). A smaller one before M3 opens to new farmers is advised.

Order in M0: solution and modules (FP-101), build (FP-103), deployment and restore (FP-104), measures (FP-105), then the first record from phone to server. General rules are in the [[FarmPulse - Test Strategy]].

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Accept the outbox in PostgreSQL instead of Hangfire ([[FP-ADR-019 - Background work through a database outbox\|ADR-019]])? | Aniki | M0, [[FP-101]] |
| 2 | Which tool shows errors, crashes and measures, and where does it keep the data? It needs an allowed licence, or must be a service to which data may lawfully be sent | Aniki | M0, [[FP-105]] |
| 3 | Accept the hosting proposal ([[FP-ADR-023 - Hosting for the pilot\|ADR-023]])? | Aniki | M0, [[FP-104]] |
| 4 | Which library creates PDF files on the server? QuestPDF has its own community licence. MigraDoc is MIT up to 6.2.4 and AGPL from 6.5.0 (NuGet, read 2027-01-01). No decision is needed if the phone creates the first receipts | Aniki | M1, [[FP-159]] |
| 5 | Which PostgreSQL version do PostGIS and the host both support? | Aniki | M0, [[FP-101]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers on managers, pay, the death alert, birds given away and message channels |
