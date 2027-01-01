---
type: threat-model
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, threat-model]
---
# FarmPulse - Threat Model

| | |
| --- | --- |
| **Status** | Draft, for Aniki's review |
| **Owner** | Aniki |
| **Method** | Data-flow diagram, trust boundaries, STRIDE per element, likelihood × impact |
| **Scope** | M0 to M3 in detail. Threats of M4 to M7 are listed when the first design must prepare for them. Nothing is built yet |
| **Upstream** | [[FarmPulse - DD-001 System Architecture\|DD-001]] · [[FarmPulse - DD-003 Offline Sync\|DD-003]] · [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]] |
| **Related** | [[FarmPulse - Data Protection Impact Assessment\|DPIA]] (harm to people and the law) · [[FarmPulse - Incident Response\|Incident Response]] |

## 1. Assets

| Asset | Why it matters |
| --- | --- |
| A1 Farm records: counts, deaths, feed, treatments | The farmer decides with them. A lost record cannot be recreated |
| A2 Money data: prices, sales, costs, profit | Private, even inside a family or a cooperative |
| A3 Buyers' names, phone numbers and debts | These people never signed up and do not know FarmPulse |
| A4 Accounts: phone numbers, sessions, devices | Whoever controls them controls the farm's data |
| A5 Data about workers and cooperative members | Pay, accidents and member accounts can hurt someone if they leak |
| A6 Activity packs and settings | A wrong dose or a waiting period that is too short can harm animals and people who eat them |
| A7 Change log and audit log | They prove who recorded what, and when |
| A8 Consents and grants | They decide who may see whose data |
| A9 Secrets: signing keys, supplier keys, backup keys, the key that signs the app | One leak can expose everything or block every update |
| A10 Subscription payments (M3) | Money, and access to paid features |

## 2. Actors

| Actor | Capability | Motivation |
| --- | --- | --- |
| Phone thief or finder | Holds the phone, perhaps unlocked | Resale, curiosity |
| Someone close: relative, neighbour, rival farmer | Borrows the phone, may know the PIN | See the profit, the debts, the buyers |
| Worker, or former worker | Valid account on their own phone | See the money, hide a theft, keep the data after leaving |
| Agent | Records for many farmers | Save time, invent records, reach a target |
| Member of another organization | Valid account, guesses identifiers | See another farm |
| Person who takes over a phone number | Swapped SIM card, or a number the operator gave to someone else | Enter the account |
| SMS fraudster | Automated requests for codes | Earn money from the SMS traffic |
| Online attacker | Public addresses of the API and the web console | Theft, blackmail, disruption |
| Cooperative, partner or analyst (M4 to M7) | Has a grant or sees grouped figures | See more than what was agreed |
| Support agent, platform administrator | Strong access | Curiosity, pressure from someone else, mistake |
| The developer and the AI tools | Write all the code and the packs | None: mistakes |

## 3. Data flow and trust boundaries

```mermaid
flowchart LR
  subgraph TB0["On the farm: FarmPulse does not control the phone"]
    F["Farmer or worker"] --> APP["Phone app"]
    APP --> LDB[("Encrypted phone database<br/>and change log")]
  end
  subgraph TB2["Platform"]
    API["API"]
    JOB["Worker for background jobs"]
    WEB["Web console, M3"]
  end
  subgraph TB3["Data"]
    DB[("PostgreSQL")]
    PH[("Photo storage")]
    BK[("Backups")]
  end
  subgraph TB4["Suppliers"]
    SMS["SMS"]
    PUSH["Push messages"]
    MM["Mobile Money, M3"]
  end
  ADM["Support agent or<br/>platform administrator"] --> WEB
  APP -- "changes, photos" --> API
  API -- "only what this member may see" --> APP
  WEB --> API
  API --> DB
  API --> PH
  JOB --> DB
  DB --> BK
  JOB --> SMS
  JOB --> PUSH
  MM -- "callback" --> API
  JOB -- "asks for the payment status" --> MM
```

Two boundaries matter most:

- **Phone to API.** The server never trusts what a phone sends. It checks again who sends it, for which organization and with which role.
- **API to phone.** What reaches a phone can be read by whoever holds it. Money must be removed **before** it is sent to a worker, not hidden on the screen.

## 4. STRIDE analysis

L and I are likelihood and impact from 1 to 5, before mitigation. They are first judgements, not measurements. The links show where each control is designed or built.

| # | Element | Threat (STRIDE) | L | I | Mitigations | Residual |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | SMS sign-in | A stranger enters the account with a swapped SIM card, a number given to someone else, or a code the farmer read out (Spoofing) | 3 | 5 | Six digits, 10 minutes, stored hashed, few attempts. The SMS says never to share the code. A sign-in on a new phone is shown on the phones already signed in. Device list ([[FP-116]], [[FP-121]]). See open question 1 | Medium: a farmer who lost their phone and a thief who took their number look the same |
| T2 | SMS sign-in | Thousands of codes requested to earn from SMS fees (Denial of service) | 3 | 3 | Limits per number, device, network address and day; only the country codes of an open country pack; a daily spending limit with an alert | Low. Without limits, 1,000 codes would cost about 317 USD at the list price in the [[FarmPulse - Capacity Plan\|Capacity Plan]] |
| T3 | Sessions | A stolen refresh token is used elsewhere (Spoofing) | 2 | 4 | Each token works once. If an old one comes back, every session of that device ends. Tokens kept in the phone's secure key store ([[FP-116]]) | Low |
| T4 | Lost or stolen phone | The finder reads the farm's data (Information disclosure) | 4 | 4 | Encrypted database, key in the secure key store ([[FP-124]]); removal from another device, and the app erases its data at its next contact ([[FP-121]]) | Medium: an unlocked phone shows everything, and a phone that stays offline cannot be reached |
| T5 | Phone database on iPhone | The file is not encrypted although the code asks for it (Information disclosure) | 3 | 4 | [[FP-123]] must prove that the file cannot be opened without the key. The same test runs on every later build. Fallback in [[FP-ADR-006 - Room as the encrypted database on the phone\|ADR-006]] | Low once proven |
| T6 | Phone backup | Android copies the files of apps to the user's Google account by default (Information disclosure), and the copy is useless without the key | 3 | 3 | Exclude the database and the keys from cloud backup and from phone-to-phone transfer ([[FP-124]]). Farms come back through sync ([[FP-129]]) | Low |
| T7 | Shared phone | A worker or a relative opens the owner's profile (Spoofing, Information disclosure) | 4 | 3 | One profile and one PIN per person, separate data, automatic locking ([[FP-185]], M3) | Medium; high before M3, see section 6 |
| T8 | Worker's phone | Prices, costs or debts reach it (Information disclosure) | 3 | 4 | Money fields are removed on the server. Figures that reveal money, such as the lowest price, are removed too. A test reads the worker's database ([[FP-184]]) | Low |
| T9 | Former worker | Keeps the data after leaving (Information disclosure) | 3 | 3 | Removal ends the sessions; the app erases the farm at its next contact ([[FP-183]]) | Low to medium: a phone that stays offline keeps what it had, without money |
| T10 | API | A member reads or changes another organization's data (Information disclosure, Tampering) | 3 | 5 | Row-level security and application checks, the same answer for "missing" and "forbidden", tests on every change ([[FP-119]]). Background jobs and the web console follow the same rule | Low |
| T11 | Sync | A modified app sends records for another farm, another role or an impossible date (Elevation, Tampering) | 3 | 4 | The server takes the author from the session, never from the message; it checks organization, role, dates and sizes ([[FP-126]]) | Low |
| T12 | Farm records | Someone hides a theft as deaths or losses, or denies an entry (Repudiation, Tampering) | 3 | 3 | Every record keeps its author, its device and both dates. Corrections never erase ([[FP-137]]). The owner sees who recorded what | Medium: the app shows who typed a number, not whether it is true |
| T13 | Dates | A phone with a wrong clock sends wrong dates (Tampering) | 4 | 2 | The server adds its own time of arrival. The app refuses a future event date; the server refuses a date later than tomorrow, to allow for clocks that run fast ([[FP-135]]) | Low |
| T14 | Agent (M3) | Records without the farmer knowing, or still sees the farm when the work has ended (Spoofing, Information disclosure) | 3 | 4 | Both names on each record, SMS confirmation, the farmer can end the access ([[FP-186]]); reports for the cooperative | Medium: a farmer who does not read may not understand the SMS |
| T15 | Support agent, platform administrator (M3) | Opens a farm's figures without need or under pressure (Information disclosure, Repudiation) | 2 | 5 | Named accounts with a second factor, consent limited in time, reason recorded, every opening visible to the owner ([[FP-192]], [[FP-194]], [[FP-195]]) | Medium |
| T16 | Activity packs | A wrong dose or waiting period is published, by mistake or by an attacker (Tampering) | 3 | 5 | No dose and no waiting period without a named source (label or vet); validation ([[FP-109]]); review before publishing; the phone refuses a pack that FarmPulse did not publish ([[FP-112]]); a version can be withdrawn | Medium: [[FP-ADR-015 - Waiting period set per medicine and applied to the whole batch\|ADR-015]] |
| T17 | Grants (M4) | A cooperative, vet, lender or buyer sees more than agreed, or after the end (Information disclosure) | 3 | 4 | Scope, level of detail and end date on every grant, checked at each reading; ends at once; every reading logged ([[FP-207]]) | Medium: files already exported cannot be called back |
| T18 | Grouped figures (M3 to M7) | A small group reveals one farm (Information disclosure) | 4 | 4 | Minimum group size, no farm that dominates the group, no free combination of filters, place never finer than the division ([[FP-197]], [[FP-244]], [[FP-247]]). Worked example in the DPIA | Medium |
| T19 | Photos | A face, a place or a document appears in them; a harmful file is uploaded (Information disclosure, Tampering) | 3 | 3 | Location data removed on the phone, size and type limits, the image is rebuilt on the server, private storage, links that expire quickly ([[FP-164]]) | Low |
| T20 | Receipts and exports | A shared file travels further than intended (Information disclosure) | 4 | 2 | A receipt holds only that sale. A full export asks for a confirmation ([[FP-159]]). Text in a CSV can never run as a formula | Medium: a sent file cannot be called back |
| T21 | Mobile Money (M3) | A false, repeated or late callback (Spoofing, Tampering) | 3 | 4 | A callback never proves a payment: it only makes the platform ask the provider. Each payment counts once. The amount comes from our own records ([[FP-199]]) | Low |
| T22 | Basic phones and WhatsApp (M4) | A faked or shared number records for a farm or reads its balance (Spoofing) | 3 | 3 | Few actions, confirmation SMS, PIN before any balance, provider signature checked ([[FP-210]], [[FP-212]]) | Medium |
| T23 | Web console (M3) | A stolen administrator session, or a script hidden in a farm name (Elevation) | 3 | 5 | Second factor, short sessions, content security policy, no raw HTML ([[FP-192]]) | Low |
| T24 | Public API (M6) | A leaked key reads many farms (Information disclosure) | 3 | 4 | Keys limited to chosen data, stored hashed, replaceable; signed events; limits per key ([[FP-237]], [[FP-238]]) | Low |
| T25 | Code and build | A harmful package, a leaked secret, or a mistake in code written with AI that nobody noticed (Tampering, Elevation) | 3 | 5 | Dependency rules of the [[Engineering Standards]], secret scanning, isolation tests, a second look after 24 hours for risky changes. The key that signs the app has a safe copy | Medium: one person reviews everything |
| T26 | Logs and error reports | They contain phone numbers, names or amounts (Information disclosure) | 3 | 3 | Identifiers only; a test searches the logs for phone numbers ([[FP-105]], NFR-022) | Low |
| T27 | Backups | Stolen, or impossible to restore (Information disclosure, Denial of service) | 2 | 5 | Encrypted, kept under a separate account, restore tried ([[FP-104]], [[FarmPulse - RB-003 Restore the Database\|RB-003]]). Deleted accounts are deleted again after a restore | Low |
| T28 | API | A flood of requests, or every phone returning at once after an outage (Denial of service) | 3 | 2 | Limits; phones wait longer after each failure, with a random delay; daily work does not need the server | Low |
| T29 | Farm web view (M3) | On a shared computer or in a cybercafé, the next person finds an open session or an exported file (Spoofing, Information disclosure) | 4 | 4 | The session ends after a short time without activity, and the back button shows nothing; no "remember me" by default; sessions listed with the devices, so the owner can end them from the phone; no farm data kept in the browser; a warning before each export, because the file stays on that computer ([[FP-253]]) | Medium: a file left on a disk cannot be erased from here |
| T30 | Money accounts (M3) | Someone learns how much cash is on the farm and steals it (Information disclosure) | 3 | 4 | Balances never in notifications, receipts, shared summaries or grants; never sent to a role without money rights; hidden on the screen until the owner asks to see them ([[FP-254]]) | Medium: an unlocked phone still shows them |
| T31 | Private activity in a family (M3) | The amount leaks through a farm total, a report, a search, a notification, an export or the sync of another phone (Information disclosure) | 4 | 4 | The server applies the rule to every reading; the private activity is **left out** of the totals, because "total minus the rest" would reveal it; a test reads every total, export and message ([[FP-255]]) | Medium: the others know that it exists and can ask to see the phone. Feed taken from the common store shows its kilograms, so part of its cost can be calculated |
| T32 | Questions to an expert (M4) | A false expert, or a real one without the right knowledge, gives dangerous advice (Spoofing); an expert reads more than the question (Information disclosure) | 3 | 5 | FarmPulse checks who the expert is before the first answer; name and qualification on each answer; access to the attached records only, for that question only, and logged; an answer never changes a dose or a waiting period in the app; the way to reach a vet is always shown ([[FP-256]]) | Medium: advice without seeing the animal can be wrong |
| T33 | Programme figures (M4) | Two reports compared with each other, or a small village, reveal one member's answer (Information disclosure) | 3 | 3 | Same rules as T18; answers stored apart from the member's file; exports hold totals only ([[FP-257]]) | Low to medium |
| T34 | Message channels (M3) | Someone with access to the console, or a mistake, sends codes or alerts through the wrong channel, or closes all of them (Tampering, Denial of service) | 2 | 4 | Second factor for administrators; codes can only use SMS or WhatsApp; checks before publication; history and return to the previous table; the app keeps every alert ([[FP-259]]) | Low to medium |
| T35 | WhatsApp and email (M3) | A message is read by another person: shared phone, number given to someone else, WhatsApp open on a computer, old email address (Information disclosure) | 4 | 2 | Agreement for each channel, address confirmed by a link, no amount and no buyer name, channel removed when the number changes ([[FP-260]]) | Low to medium |

## 5. Security requirements
- SR-1: the identity, the organization and the role come from the session on the server, never from the content of a message.
- SR-2: every table with an organization's data has a row-level security rule. The automatic build fails if one is missing.
- SR-3: money fields are removed on the server before a worker's phone receives anything.
- SR-4: the phone database must fail to open without its key, tested on both platforms at every build.
- SR-5: removing a device ends its sessions at once and erases the farm's data at the phone's next contact. Changes that were still waiting on it are then lost, so the app first shows when that phone last synced and how many records it still held ([[FarmPulse - DD-003 Offline Sync#4.11 A new phone|DD-003]]).
- SR-6: no dose and no waiting period enters a pack without the name of its source. An empty value is better than a guessed one.
- SR-7: every time a person who is not a member of the farm reads its data, the reading is logged and the owner can see it. The law also asks for a trace of readings (Article 27, see the DPIA).
- SR-8: no phone number, name, amount, code or token in logs, error reports or addresses of pages.
- SR-9: real farm data is never used in tests, in demonstrations or in AI tools. The July idea of an "anonymized production-shaped" staging copy is replaced by generated data until the anonymization has been checked.
- SR-10: the codes, the keys and the webhooks of suppliers are checked against the supplier's current documentation when each is connected.
- SR-11: support never asks for a code, and the app says so.
- SR-12: a total that leaves something out says so, and never shows the missing amount. Every new total, export and notification is tested against private activities and money rights.

## 6. Accepted risks

Proposed; each one needs Aniki's agreement.

| Risk | Why accepted | Revisit |
| --- | --- | --- |
| An unlocked phone shows the whole farm | A PIN at each opening would slow daily work. The farmer is advised to lock the phone | After the pilot, with what the farmers say |
| No separate profiles on a shared phone before M3 | FR-007 is in M3. During the pilot, the owner is told plainly that whoever uses the phone sees the money | Move [[FP-185]] earlier if pilot phones are shared |
| During M1 and M2, Aniki can technically read the server database, because the consent request for support arrives in M3 | One operator, few farms, people who know it. Rule until then: help on the farmer's own phone first; open server data only after the farmer said yes, and write down the date and the reason | [[FP-194]], before opening to unknown farmers in large numbers |
| The SMS code is the only check for a farmer | A password would exclude people | Open question 1 |
| A removed phone that never goes online keeps its data | Nothing can reach it. The data stays encrypted | No change planned |

## 7. Review log

| Date | Scope | Outcome |
| --- | --- | --- |
| 2027-01-01 | Initial model | Draft |
| 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 | To review by Aniki. Review again when DD-003 and DD-007 are approved, and before each milestone is released |
| 2027-01-01 | FR-115 to FR-119 added to the PRD | T29 to T33, SR-12 and two questions added |
| 2027-01-01 | Aniki's answers: message channels by configuration (FR-121) | T34 and T35 added |

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | When someone signs in on a new phone to a farm that already has data, is the SMS code enough? Options: a short delay with a warning on the old phone, an optional recovery PIN, or a confirmation by another member. Proposed: warning plus optional PIN | Aniki | M0, [[FP-116]] |
| 2 | How soon do MTN, Orange and Camtel give an unused number to someone else? | Aniki, ask the operators | M0, [[FP-116]] |
| 3 | Do the pilot farmers share their phone with their family or workers? | Farmer | M1, [[FP-168]] |
| 4 | Is the SMS code enough to open the farm on a computer that is not the farmer's? Proposed: confirm the sign-in on the phone when it has a connection | Aniki | M3, [[FP-253]] |
| 5 | Who checks the identity and the qualification of an expert, and how? | Aniki | M4, [[FP-256]] |
| 6 | Who reviews changes to sign-in, sync and isolation when Aniki works alone? | Aniki | M0 |

**Source for T6:** [Android Developers, Auto Backup](https://developer.android.com/identity/data/autobackup), read 2027-01-01. On some phones with Android 12 or later, switching the backup off does not stop phone-to-phone transfers, so both must be excluded.
