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
# FarmPulse - Engineering Notes

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Inherits** | [[Engineering Standards]] (vault-wide); this note lists only additions and exceptions |

## 1. Critical path

These four parts carry the promises made to farmers. A mistake here loses records or gives a false profit.

| # | Part | Why it is critical |
| --- | --- | --- |
| 1 | Saving a record and its line in the change log on the phone | It is the only copy until the next sync |
| 2 | Sync, from the phone to the other phones ([[FarmPulse - DD-003 Offline Sync\|DD-003]]) | A fault here loses or doubles records in silence |
| 3 | Calculations: live count, cost, profit, safe-to-sell date, death alert | The farmer decides with them, and a wrong safe date can harm people who eat the animal |
| 4 | Separation of organizations, and money hidden from workers ([[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]]) | A leak cannot be taken back |

**A change to one of these parts needs, in addition to the usual review:**

- a test that fails without the change;
- a second look at least 24 hours later, because Aniki works alone. Code written with AI follows the same rule;
- a long run of the sync simulator for parts 1 and 2;
- a new or changed calculation case for part 3;
- a written way back: what happens if the change must be removed after phones have used it.

## 2. Stack and versions

Exact versions live in the code (`libs.versions.toml`, `Directory.Packages.props`, lock files), not here. Versions below were read on 2027-01-01 and are the starting point for M0.

| Layer | Choice | ADR |
| --- | --- | --- |
| Server | .NET 11, ASP.NET Core, modular monolith | [[FP-ADR-002 - Modular monolith on .NET 11\|ADR-002]] |
| Data access | EF Core 11 with the Npgsql provider 11.0 and its NetTopologySuite plugin | [[FP-ADR-002 - Modular monolith on .NET 11\|ADR-002]] |
| Database | PostgreSQL with PostGIS, row-level security, one schema per module | [[FP-ADR-008 - PostgreSQL with row-level security per organization\|ADR-008]] |
| Events and jobs | Outbox and job table in PostgreSQL, read by a worker | [[FP-ADR-019 - Background work through a database outbox\|ADR-019]] |
| Phone app | Kotlin Multiplatform, Compose Multiplatform 1.13 | [[FP-ADR-003 - Kotlin Multiplatform with Compose Multiplatform, Android first\|ADR-003]] |
| Phone platforms | Android 8 (API 26) and later, target API 36. iPhone from iOS 14, the lowest that Compose accepts | [[FP-ADR-003 - Kotlin Multiplatform with Compose Multiplatform, Android first\|ADR-003]] |
| Phone database | Room 3 with SQLCipher, if [[FP-123]] proves it. Otherwise SQLDelight with SQLCipher | [[FP-ADR-006 - Room as the encrypted database on the phone\|ADR-006]] (proposed) |
| Phone libraries | Koin (assembly), Ktor client, kotlinx serialization, coroutines and date-time, JetBrains navigation for Compose | Aniki's Kotlin Multiplatform conventions |
| Web console | React, TypeScript, Vite | [[FP-ADR-020 - React and TypeScript for the web console\|ADR-020]] |
| Push messages | Firebase Cloud Messaging, for Android and iPhone, when needed | [[FarmPulse - DD-008 Mobile App and User Experience\|DD-008]], section 4.6 |
| Build and tests | GitHub Actions | None |
| Hosting | Containers. Supplier not chosen | [[FP-ADR-023 - Hosting for the pilot\|ADR-023]] (proposed) |

**On Aniki's Mac on 2027-01-01:** .NET SDK 11.0.101, Xcode 27.3 and Android Studio are installed. Java is not on the path of the terminal. Point `JAVA_HOME` to the copy inside Android Studio before running Gradle in a terminal.

**Installed size of the phone app:** not measured yet. [[FP-102]] writes the first figure here.

## 3. Additions and exceptions to the vault standards

| Topic | Rule | Reason |
| --- | --- | --- |
| Phone modules | The structure and rules of [[FarmPulse - DD-008 Mobile App and User Experience\|DD-008]], sections 4.1 and 4.2. Visibility is always written in Kotlin code | Same rule as C#; a feature stays replaceable |
| One way to save | A feature never writes to the database directly. It uses the one function that saves the record and its change together. A test fails if another way is used | No record without its change ([[FP-125]]) |
| Numbers | No `Float`, `Double` or `float` for money, weight or rates. Money in whole francs, weight in grams. Rounding as in [[FarmPulse - DD-006 Sales, Payments and Profit#4.2 Numbers and rounding\|DD-006]] | Kotlin and C# must agree to the franc |
| Calculations | Pure functions: no clock, no database, no screen. Each one has shared cases ([[FP-ADR-021 - One set of calculation cases for Kotlin and C Sharp\|ADR-021]]) | Same result on the phone and on the server |
| Dates | The event date is a date without time, in the farm's time zone. Moments are in UTC. The current time always comes from a clock that tests can replace | Backdated records and alerts depend on it |
| Identifiers | UUIDv7, made where the record is created, by one function per language | [[FP-ADR-007 - Sync by change log and movements, never totals\|ADR-007]] |
| No overwriting | Farm and money records have no update and no delete in the code. Correcting means voiding and adding | History, and trust |
| Domain words | Names in the code are the terms of the [[FarmPulse - Glossary]]: `ProductionCycle`, `Movement`, `SafeToSellDate` | One word for one idea |
| Texts | No text for users in the code, in Kotlin, C# or TypeScript. French and English are complete, or the build fails | NFR-017 |
| Tenant rule | Every table with farm data has the organization and a row-level security rule. The build fails if one is missing | NFR-011 |
| **Exception:** expand and contract | Fields and formats used by sync are **never** removed, only added. The vault rule removes them one release later | A phone can return after months with an old app |
| Phone database | One tested migration from every released version. Deleting and recreating the database is forbidden | It would erase records not sent yet |
| Feature flags | On the phone, a flag comes from the downloaded settings and keeps its last value without internet. A flag never hides a record that exists | The server cannot be asked |
| Releases of the app | In steps: Aniki, his father, his friends, then a growing share of users. The server accepts every version that was released | An update cannot be taken back from a phone |
| Migrations of the server | Run as their own step before the new version starts. The previous version must still work with them | Going back stays possible |
| Licences | The build checks them. Two tools need attention, see the [[FarmPulse - Test Strategy]] | [[Engineering Standards#6. Dependencies\|Engineering Standards]] |
| Packs | Changed by pull request, like code. No health value without its source | [[FarmPulse - DD-002 Production Engine and Packs\|DD-002]] |
| Code written with AI | Same rules, same tests, read line by line before merging. Never real farm data in a prompt | One person is responsible |

**Names.** Commits and pull requests carry the story key: `feat(sync): hold a second correction (FP-128)`. Feature flags: `area.feature`, for example `batches.merge`.

## 4. Repositories

Proposed: **one repository**. A changed pack or calculation case must be tested at the same moment with the phone app and the server that read it. Aniki decides in [[FP-103]].

| Repository | Contains | Publishes |
| --- | --- | --- |
| `farmpulse` (proposed name, private) | See the folders below | Everything in the next table |

| Folder | Contains | Publishes |
| --- | --- | --- |
| `server/` | API, worker and modules | Container images, tagged with the commit |
| `mobile/` | The phone app and its modules | Android package to Google Play test groups; iPhone build |
| `web/` | Web console, from M3 | Static files |
| `packs/` | Activity packs and country packs | Versioned pack files |
| `calculation-cases/` | Shared cases, and the rounding rules at the top | Nothing: read by both test suites |
| `simulator/` | The sync simulator ([[FP-130]]) | Nothing |
| `deploy/` | Description of staging and production | Nothing |

The documentation stays in this vault. A pull request that changes a rule names the document it changes.

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
