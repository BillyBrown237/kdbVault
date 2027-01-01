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
# FarmPulse - Test Strategy

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Related** | [[Engineering Standards]] · [[FarmPulse - Engineering Notes\|Engineering Notes]] · [[FarmPulse - DD-003 Offline Sync\|DD-003]] · [[FP-ADR-021 - One set of calculation cases for Kotlin and C Sharp\|ADR-021]] |

## 1. What we optimize for

A screen with a small fault can be corrected next week. These four faults cannot, so each has its own tests:

1. **A record is never lost and never counted twice.**
2. **The phone and the server give the same figures**, and the figures are right.
3. **Nobody sees data that is not theirs:** not another organization's records, not money on a worker's phone.
4. **Daily work never needs the internet.**

Tests follow the risk. There is no target for the number of tests.

## 2. Test levels

| Level | Tools | Covers |
| --- | --- | --- |
| Unit | Server: xUnit with its own assertions. Phone: `kotlin.test` and Turbine, in shared code, run on the Mac and on the iPhone simulator. Web: Vitest | Calculations, rules, states of a screen |
| Calculation cases | The same files read by C# and Kotlin tests | Every rule with a figure ([[FP-115]]) |
| Integration | Server: xUnit and Testcontainers with a real PostgreSQL. Phone: the real encrypted database on a device or emulator | Endpoints, row-level security, outbox, migrations; saving, drafts, migrations of the phone database |
| Architecture | ArchUnitNET for C#; a build rule for Gradle modules | Module boundaries (NFR-026) |
| Sync | The simulator ([[FP-130]]) | Several phones, bad network, wrong clocks |
| End to end | Maestro on Android in airplane mode, then online, against a local server. Web console: Playwright from M3 | The flows of [[FarmPulse - DD-008 Mobile App and User Experience\|DD-008]], section 4.11 |
| Screens | Pictures of each component in French and English, text at 100% and 200%, width of 360 dp | Cut labels, colors, missing texts |
| Load | To choose before [[FP-242]], see the note below | 1,000 people at once, and every phone returning after an outage |
| Security | Tests of access on each endpoint; OWASP ZAP; checks of secrets, licences and known faults in packages | Separation of organizations, hidden money, limits on codes, no personal data in logs |
| Accessibility | Automatic check of contrast, sizes and spoken names; TalkBack and VoiceOver by hand | NFR-016 |
| With people | One farmer, one phone, one task, and no help | Words, icons, time needed |

**Choices to confirm.** Licences and activity were read on GitHub on 2027-01-01.

- **ArchUnitNET** (Apache-2.0, active). July also named NetArchTest, whose last change is from 2024-07-29. The [[Engineering Standards#6. Dependencies|Engineering Standards]] ask for maintenance in the last 12 months.
- **Assertions on the phone.** Aniki's conventions use AssertK (MIT). Its last change is from 2025-12-08, a little more than 12 months. Start with the assertions of `kotlin.test`, which need no package, unless Aniki prefers AssertK.
- **Load tests.** February named k6. Its licence is AGPL-3.0, which is not on the allowed list. It is a tool and is never delivered to users, but the standard asks for an ADR. Locust (MIT) needs none. Decide in [[FP-242]].
- **Fakes, not mocks.** A test uses a simple working version of a dependency, written by us. A mocked database proves nothing about a database.

## 3. Critical-property suites

| Property | Suite | Runs |
| --- | --- | --- |
| No record lost or doubled | Simulator: 20 phones in 5 organizations, 10,000 changes, cuts, repeated messages, restarts, clocks wrong by up to 3 days. The number of changes created = applied + waiting to be checked | Short run on every pull request, long run each night |
| Same | The app is stopped 100 times at random moments of a save | Each night, and before a release |
| Same | A phone with 14 unsent records receives the next version. All 14 arrive once | Before each release, from every version still in use |
| Same | The server is restored to an earlier moment while phones hold confirmed changes | Before M1, then with each restore exercise ([[FarmPulse - RB-003 Restore the Database\|RB-003]]) |
| Right and equal figures | Shared calculation cases, including the worked example: cost 1,853,000, profit 510,000, margin 21.6%, lowest price 1,057, death rate 3.0%, feed conversion 1.79 | Every pull request, in both languages |
| Same | Random histories: the order of typing never changes a result, and a correction gives the same result as no mistake | Every pull request |
| Safe-to-sell date | Cases for one and several medicines, return from isolation, split, unknown waiting days | Every pull request |
| Organizations kept apart | For each endpoint and each sync answer: a member of organization A asks for the records of B and gets `404`. A new table without a row-level security rule fails the build | Every pull request |
| Money hidden | A worker's phone syncs a full farm, and the test searches its database for each amount | Every pull request |
| Works without internet | The daily flows run with the network off. A test fails if a screen of daily work calls the server | Every pull request for the main flow, all flows each night |
| Encrypted on the phone | A known word is saved, the file is copied, the word is not in it, and the file does not open without the key | Android in the build. On a real iPhone at each release |
| No personal data in logs | A phone number, a name and an amount go through a failing request, and the logs are searched | Every pull request |

Each suite was itself tested: break the code on purpose, and see the suite fail ([[FP-130]] asks for this).

## 4. Quality gates

| Gate | Checks |
| --- | --- |
| Pull request | Build of the server and of the Android app · unit, calculation, integration and architecture tests · short simulator run · access and money tests · texts complete in both languages · contrast of colors · packs valid · no breaking change in the API · licences, secrets and package faults · size of the app shown |
| Merge to `main` | All of the above, the iPhone build, its tests on the simulator |
| After deploy | Health check · sign-in with a test number · one sync of a test farm with a known result · error rate compared with the version before. If one fails, go back to the previous version |
| Before a release of the app | Update from older versions with unsent records · airplane mode day on a real low-end phone · encryption on both platforms · size under 40 MB · French and English read |
| Before launch | Restore exercise · speed, size and battery on the farmers' weakest phone ([[FP-167]]) · one week offline then a sync on 2G · security scan · screen reader pass · the [[FarmPulse - Production Readiness Review\|Production Readiness Review]] |

A gate that fails stops the merge or the release. There is no exception for a hurry, except to go back to a previous version.

## 5. Test data and environments

| Environment | Used for | Data |
| --- | --- | --- |
| Local | Daily work. One command starts the server, the worker and PostgreSQL | Generated farms |
| Automatic build | All gates | Generated, created and destroyed by each run |
| Staging | Trying a version before production, restore exercises | Generated. SMS are replaced by a fake sender, except for a few numbers of Aniki |
| Production | Real farms | Real. One test farm, marked as such and left out of all figures |

- **Real farm data never leaves production.** It is not copied to staging, to a test, or to an AI tool.
- A generator creates farms: batches, deaths, feed, isolation, sales in parts, late records and corrections. It starts from a number, so that the same farm can be made again. Sizes: one batch, a normal farm, 10,000 records.
- The **worked example** is a fixed farm, used in tests, in the sample farm of the app and in the documents.
- Medicines, waiting days and prices in tests are invented and named so that nobody takes them for advice: "Vaccine A", "7 days (test value)".
- Time is controlled. No test depends on the real date or waits for real time.
- **Reference phone:** the weakest phone used by the farmer and his friends. Its model is not known yet ([[FP-167]]).

**Results to write here.** Time and size of a 7-day sync on a slowed connection ([[FP-126]]): not measured yet.

## 6. Coverage and flakiness

- Every calculation has at least one case. The build fails for one that has none. This matters more than a percentage.
- February asked for 80% of business logic to be covered. It stays as a signal for the `domain` code, not as a gate: a drop is explained in the pull request.
- Every fault found by a farmer first becomes a failing test, then a correction. A sync fault becomes a permanent history in the simulator.
- A test that fails without a reason is repaired or removed within 2 days. It is never simply run again until it passes. In the sync suite, a random failure is a real fault until proven otherwise.
- The checks of a pull request should take less than 15 minutes (a goal to measure). Longer runs move to the night.

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
