---
type: design-doc
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, design-doc]
doc: "DD-008"
---
# FarmPulse - DD-008 Mobile App and User Experience

| | |
| --- | --- |
| **Status** | Draft |
| **Author** | Aniki |
| **Reviewers** | |
| **Implements** | FR-002, FR-007, FR-022, FR-033, FR-049, FR-050, FR-059, FR-112, FR-114, NFR-001, NFR-002, NFR-005, NFR-010, NFR-016, NFR-017, NFR-018, NFR-025 in [[FarmPulse - PRD]] |
| **Related** | [[FarmPulse - Decision Log\|Decisions]] · [[FarmPulse - Glossary\|Glossary]] · [[FarmPulse - DD-003 Offline Sync\|DD-003]] · [[FarmPulse - DD-004 Broiler Batches\|DD-004]] · [[FP-ADR-003 - Kotlin Multiplatform with Compose Multiplatform, Android first\|FP-ADR-003]] · [[FP-ADR-006 - Room as the encrypted database on the phone\|FP-ADR-006]] · [[FP-ADR-014 - Reminders are scheduled on the phone\|FP-ADR-014]] |

## 1. Context and scope

The phone app is the product for most farmers. It is used outdoors, in full sun, often with one hand, on a low-end Android phone, by people who may read little, and for days without internet.

This document has two halves:

- **how the app is built** (4.1 to 4.7): modules, layers, local database, reminders, work in the background;
- **how the app looks and speaks** (4.8 to 4.17): principles, navigation, screens, flows, colors, components, icons, words, messages.

The second half carries over the design documents of February 2026. What was wrong in them is corrected here, and section 4.18 lists each correction.

**Elsewhere:** the exchange with the server ([[FarmPulse - DD-003 Offline Sync|DD-003]]), the calculation rules ([[FarmPulse - DD-004 Broiler Batches|DD-004]], [[FarmPulse - DD-005 Pig Breeding and Litters|DD-005]], [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]), sign-in rules and roles ([[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]]), the web console ([[FP-ADR-020 - React and TypeScript for the web console|FP-ADR-020]]).

## 2. Goals and non-goals
**Goals**
- A normal day is recorded in two minutes: deaths, feed and one vaccine.
- Deaths are recorded with at most 3 taps and one number.
- Every daily task works without internet, and the farmer never has to wonder whether a record is saved.
- Someone who reads little can find the right button, in the sun.
- The same screens and rules run on Android and iPhone, from one code.

**Non-goals**
- A tablet layout. The app runs on tablets, but is designed for a 360 dp wide phone.
- A dark theme in M1. The app is used in daylight, and one theme is easier to check. To reconsider if farmers ask.
- Alarms at an exact minute (section 4.5).
- Final drawings. Figma files, if they are made, follow this document.

## 3. Requirements

| Requirement | How this design meets it |
| --- | --- |
| FR-002, NFR-017 | All texts in French and English resource files; the build fails on a missing text (4.15) |
| FR-007 | One encrypted database per profile, so a worker's profile never contains the owner's money (4.3) |
| FR-022 | One short question on the home screen (4.11, flow 5) |
| FR-033 | One grouped reminder a day, scheduled on the phone; overdue work stays on the home screen (4.5) |
| FR-049 | Home shows alerts, today's work, batches and quick buttons (4.9) |
| FR-050 | One alert list, and one choice per kind of alert (4.5) |
| FR-059, NFR-010 | Encrypted local database; no screen of daily work calls the server (4.3) |
| FR-112 | Every screen can carry a spoken instruction from M7; the place for the button is reserved now (4.14) |
| FR-114 | Guide of at most 5 screens, sample farm, offline help (4.11, flow 1) |
| NFR-001, NFR-002, NFR-005 | Screens read small indexed queries; results are ready before the screen needs them (4.16) |
| NFR-016 | Design tokens checked by a script, targets of 48 dp, text from 16 sp (4.12, 4.13) |
| NFR-018 | Android 8 and later; the size is measured at each build (4.16) |
| NFR-025 | No permanent background work (4.6) |

## 4. Design

### 4.1 Modules

```mermaid
flowchart TD
  AA[androidApp<br/>thin Android shell] --> CA[composeApp<br/>navigation, assembly]
  IA[iosApp<br/>thin iPhone shell] --> CA
  CA --> F[feature modules<br/>auth, farm, home, batches, feed,<br/>health, money, alerts, sync, help, settings]
  F --> CP[core presentation]
  CP --> DS[core designsystem]
  F --> CD[core domain<br/>models, rules, calculations]
  CDATA[core data<br/>repositories, API client, sync engine] --> CD
  CDATA --> DB[core database<br/>Room, change log]
  REM[core reminders] --> CD
  CA --> CDATA
  CA --> REM
```

Rules, checked by the build ([[FP-102]]):

- A feature never depends on another feature. To open a screen of another feature, it calls a function given by `composeApp`.
- Inside a feature, `presentation` and `data` depend on `domain`. `domain` depends on nothing of the platform.
- What several features need lives in `core`: the farm model, the calculations, the choice of a date, the sync state.
- **There is one local database, in `core:database`.** A record and its line in the change log must be saved in one transaction, and a transaction cannot cross two databases.
- New features arrive with their milestone: `pigs` in M2; `team`, `tasks`, `planning` in M3; and so on.
- Platform code (`expect` and `actual`) is limited to the key store, reminders, background work, camera, location and sharing.

### 4.2 Inside a screen

The pattern is MVI, as in Aniki's Kotlin Multiplatform conventions.

```mermaid
flowchart LR
  S[Screen] -->|action: save 3 deaths| VM[ViewModel]
  VM --> UC[Rule in core domain:<br/>is the count possible on every day?]
  UC --> R[Repository]
  R -->|one transaction| DB[(Record + change log)]
  DB -->|the query runs again| VM
  VM -->|state| S
```

- The screen receives a **state** and sends **actions**. It has no rule and no access to data.
- The database is the single source of truth. A screen observes it and never waits for the server.
- A rule that fails returns a typed error, never an exception. The text shown to the farmer is chosen at the edge, from resources.
- **A form survives.** What is typed is kept as a draft in the database, because Android can stop the app at any time, and an iPhone restores nothing after the app is closed.
- Money and counts are whole numbers. Averages use decimal arithmetic, never `Float` or `Double`. The rules are shared with the server through the calculation cases ([[FP-ADR-021 - One set of calculation cases for Kotlin and C Sharp|FP-ADR-021]]).

### 4.3 Local database

- Room with SQLCipher, if [[FP-123]] proves the encryption on both platforms. Otherwise SQLDelight with SQLCipher ([[FP-ADR-006 - Room as the encrypted database on the phone|FP-ADR-006]]).
- **One database file per signed-in person.** In M0 a phone has one. From M3, profiles on a shared phone each have their own file and key ([[FP-185]]).
- The key is random, made on the phone, and protected by the Android Keystore or the iPhone Keychain. On iPhone it uses the class "after first unlock, this device only", so that sync can run while the phone is locked, and the key is never copied to another phone ([Apple](https://developer.apple.com/documentation/security/ksecattraccessibleafterfirstunlockthisdeviceonly), read on 2027-01-01).
- The database, the key and the session are excluded from the cloud backup **and** from the copy between two phones, which are two separate rules on Android ([Auto Backup](https://developer.android.com/identity/data/autobackup), read on 2027-01-01). A farm comes back through sync.
- **Changes of structure:** one tested migration from every version that was released. The automatic "delete and recreate" option of the library is forbidden, because records not yet sent would disappear.
- If the key is missing or the file is damaged, the app says it and offers to get the farm back from the server. It keeps the damaged file aside instead of deleting it.
- Live counts, costs and dates are calculated from records. A stored result is only a cache that can be rebuilt at any time.

### 4.4 Alerts

The phone calculates alerts itself, from its own records, after each save and each sync. The rules are in [[FarmPulse - DD-004 Broiler Batches|DD-004]]. An alert has a fixed identity (batch, rule, first day), so two phones show the same one once.

| Kind | Example | First milestone |
| --- | --- | --- |
| Deaths keep coming | "Batch B7: 6 deaths on 10/04, 5 on 11/04" | M1, [[FP-153]] |
| Treatment late | "Vaccine B, batch B7: 1 day late" | M1, [[FP-149]] |
| Feed low | "Grower feed: 5 days left" | M1, [[FP-144]] |
| Payment due | "A payment is due today" | M1, [[FP-156]] |
| To check | "2 records do not agree" | M0, [[FP-128]] |
| Not sent for a long time | "14 records exist only on this phone" | M0, [[FP-127]] |
| Farrowing near | "Sow 12: farrowing expected on 20/06" | M2, [[FP-178]] |

The alert list has two parts, *open* and *settled*. An alert closes by itself when its cause is gone. Turning a kind off stops its sound, not its line in the list ([[FP-162]]). **The death alert has one more choice: completely off.** A window first says: "You will not be warned when many birds die. Deaths are still counted." The main button is "Keep it on". Once it is off, there is no sound and no line, and the alert settings say so with a button to turn it on again.

### 4.5 Reminders

**Reminders do not need the internet or the server** ([[FP-ADR-014 - Reminders are scheduled on the phone|FP-ADR-014]]). Each phone schedules its own, from the plans stored on it.

**One notification a day, not one per task.** At the farm's reminder hour (08:00 by default), the phone shows one message about today, tomorrow and what is late. With one task, it names it: "Vaccine B, batch B7, tomorrow". With several, it says "3 things to do" and opens the home screen. This is calmer for the farmer, and it survives the limits that phones set:

| Fact (read on 2027-01-01) | Consequence |
| --- | --- |
| Android 14 and later do not give the exact alarm permission to most new apps. The other permission is reserved for alarm clocks and calendars ([exact alarms](https://developer.android.com/about/versions/14/changes/schedule-exact-alarms), [Play policy](https://support.google.com/googleplay/android-developer/answer/16558241)) | No exact alarm. The reminder uses `setAndAllowWhileIdle`, which also works while the phone sleeps |
| An inexact alarm normally arrives within one hour, and later when battery saving is on ([alarms](https://developer.android.com/develop/background-work/services/alarms)) | The app promises "in the morning", never "at 08:00" |
| After 8 days without opening the app, Android can limit it to one alarm a day ([App Standby Buckets](https://developer.android.com/topic/performance/appstandby)) | One grouped alarm a day still works. Many small ones would be lost |
| After a few months without use, Android can stop the app and its alarms completely ([hibernation](https://developer.android.com/topic/performance/app-hibernation)) | Nothing can be done from the app. With a running batch, it is opened often |
| From Android 13, a new app may not show notifications until the person agrees ([permission](https://developer.android.com/develop/ui/views/notifications/notification-permission)) | The app asks when the first treatment plan is saved, and explains why. It does not ask at the first opening |
| Alarms disappear when the phone is switched off | The app schedules them again after a restart, an update, a change of clock or time zone, and each time it opens |
| An iPhone keeps at most 64 waiting notifications per app ([Apple](https://developer.apple.com/documentation/uikit/uilocalnotification), confirmed by an [Apple engineer in January 2026](https://developer.apple.com/forums/thread/811171)) | The app schedules one message a day for the next 30 days, and refills the list each time it runs |
| Some phone makers add their own limits | Tested on the farmers' real phones in [[FP-167]] |

- **On Android**, the text is made when the alarm rings, from the database. So a vaccine recorded at 06:00 is not announced at 08:00.
- **On iPhone**, the text is fixed when it is scheduled. The list is rebuilt after every record and every sync. The last message of the 30 days says "Open FarmPulse to keep your reminders".
- **The home screen is the reliable list.** A reminder that did not ring is still there, marked late.
- If notifications are refused or blocked, the home screen says "Reminders cannot ring" with a button to the phone's settings.
- A notification never shows an amount or a buyer's name, because a locked phone can be read by anyone.
- The app notes the planned and the real time of each reminder, so that the pilot can measure how often they ring ([[FarmPulse - SLOs and Error Budgets|SLOs]]).

Android notification channels, so that the farmer can silence one kind in the phone's settings: *Daily work*, *Animals in danger*, *Money*, *Other*.

### 4.6 Work in the background

| Work | Android | iPhone |
| --- | --- | --- |
| Send and receive records | WorkManager, once after a save and when the network returns, and every few hours | `BGAppRefreshTask`, when the system allows it |
| Send photos | WorkManager, on Wi-Fi by default | Background upload by the system |
| Download packs | With the sync | With the sync |
| Daily reminder | Alarm | Local notification |

Nothing runs all the time, which protects the battery (NFR-025). Background work is only a bonus: opening the app always does everything that was missed ([[FarmPulse - DD-003 Offline Sync|DD-003]], section 4.14).

**Push messages** are useful when several people share a farm, so they are proposed for M3. The app must work without them. When they are built, use Firebase Installation IDs and not registration tokens: Firebase has deprecated all functions based on tokens ([migration guide](https://firebase.google.com/docs/cloud-messaging/migrate/tokens-to-fids), read on 2027-01-01).

### 4.7 Platforms

- **Android first** ([[FP-ADR-003 - Kotlin Multiplatform with Compose Multiplatform, Android first|FP-ADR-003]]). Lowest version: Android 8, API 26. Target: API 36, which Google Play requires for new apps and updates since 31/08/2026 ([Google](https://developer.android.com/google/play/requirements/target-sdk), read on 2027-01-01).
- **iPhone:** the app is built and tested on the simulator at every change from M0, so that the shared code never drifts. Compose Multiplatform 1.13 needs iOS 14 or later ([JetBrains](https://kotlinlang.org/docs/multiplatform/compose-compatibility-and-versioning.html), read on 2027-01-01). The date of its publication is an open question.
- iPhones have no back button, so every screen except the four main ones shows a back arrow.

### 4.8 Principles

| Principle | In practice |
| --- | --- |
| One task per screen | A form asks one thing. Optional fields are behind "More" |
| Safe without internet | "Saved on this phone" appears at once. Being offline is normal, never shown as an error |
| Recognize, do not read | Icon and word together, the number first and large |
| The app proposes, the farmer confirms | Today, the last feed type and the only running batch are already chosen |
| Every mistake can be repaired | Undo right after saving, correct later. Nothing is deleted |
| Honest numbers | A missed day is shown as missing. A figure that cannot be calculated says why |
| The same word everywhere | The [[FarmPulse - Glossary\|Glossary]] decides the words |
| Readable in the sun | Dark text on light backgrounds, no thin letters, no meaning carried by color alone |

**The people:** P1 to P7 in the [[FarmPulse - PRD|PRD]]. February described two of them for the phone: a farm owner of 35 to 60 years with a low-end Samsung, Tecno or Itel phone, and a worker of 20 to 40 years who reads little and should need 2 or 3 taps. These descriptions come from the February document, not from interviews.

### 4.9 Navigation

Four tabs at the bottom, kept from February:

| Tab | French | Holds | Seen by a worker |
| --- | --- | --- | --- |
| **Home** | Accueil | Alerts, today's work, running batches, quick buttons | Yes |
| **Stats** | Chiffres | Reports, comparisons, closed batches, search | Yes, without money |
| **Money** | Argent | Sales, buyers, money owed, expenses, profit | No: the tab does not exist for a worker |
| **Profile** | Profil | Farms, settings, devices, language, sync page, help | Yes |

- The name of the open farm is always at the top, and a tap changes the farm (FR-004). The sync state is beside it.
- A batch opens as a page above the tabs. Forms open above the page and return to it.
- **Short choices** (cause, feed type) use a sheet from the bottom. **Decisions with a consequence** (close a batch, sell before the safe date) use a full message with two named buttons, never "OK".
- Back from a form that has content keeps the draft.
- No action exists only as a swipe or a long press, because nobody would find it.

**Home screen**, batch B7 of 1,000 chicks that arrived on 01/03/2027, on 12/04/2027:

```text
+--------------------------------------+
| Ferme Alpha  v          2 to send    |
+--------------------------------------+
| (!) Deaths keep coming, batch B7     |
|     10/04: 6      11/04: 5           |
|     [ See what to do ]               |
+--------------------------------------+
| TODAY                                |
| [ ] Vaccine B, batch B7     [ Done ] |
| [?] 08/04: no deaths, or not recorded|
+--------------------------------------+
| B7  Broilers                  Day 43 |
| 980 live, 12 isolated                |
| [ Deaths ]   [ Feed ]   [ Expense ]  |
+--------------------------------------+
|  Home     Stats     Money    Profile |
+--------------------------------------+
```

At most 2 alerts and 3 tasks are shown, with a button for the rest ([[FP-161]]). "Day 43" counts the arrival day as day 1, which is still a question for the farmer.

### 4.10 Screens by milestone

| Milestone | Screens | Stories |
| --- | --- | --- |
| **M0** | Language · phone number · SMS code · name · consent · farm list and farm form · four tabs · sync page · list and page "to check" · devices · settings · export and account deletion | [[FP-102]], [[FP-107]], [[FP-116]] to [[FP-122]], [[FP-127]] to [[FP-129]] |
| **M1, batch** | Home · start a batch · batch page · how the count was reached · recount · deaths · isolation in and out · missed days · record history and correction · split and merge · weighing · close and summary · closed batches · compare | [[FP-131]] to [[FP-141]], [[FP-161]] |
| **M1, feed** | Feed purchase · feed given · feed left · feed conversion | [[FP-142]] to [[FP-145]] |
| **M1, health** | Treatment plan · treatment given · medicine list and waiting periods | [[FP-148]] to [[FP-153]] |
| **M1, money** | Expense, monthly expense, farm costs · sale · home use, given away, lost · payment · buyers and money owed · profit and cash · receipt and export · reports | [[FP-146]], [[FP-147]], [[FP-154]] to [[FP-160]] |
| **M1, around** | Alert list and choices · guide and help · sample farm · photo · weather | [[FP-162]] to [[FP-165]] |
| **M2** | Pig batch · sow and boar record · heat and mating · farrowing · litter, fostering, weaning · transfer · sow comparison · tag scan · family of an animal | [[FP-170]] to [[FP-182]] |
| **M3** | Members and roles · profiles and PIN · tasks · work and pay · accidents · summary of the day · share with a vet · medicine stock · production plan and budget · map of plots · cash boxes and Mobile Money accounts · private activity · subscription | [[FP-183]] to [[FP-191]], [[FP-198]] to [[FP-205]], [[FP-254]], [[FP-255]] |
| **M4** | Cooperative, member account · group purchase and collective sale · sharing of data · market prices, offers and orders · advice and warnings · question to an expert · programme questions | [[FP-206]] to [[FP-215]], [[FP-256]], [[FP-257]] |
| **M5** | The same pages with the words and fields of each activity pack; new pages for egg, milk and harvest collection and for processing | [[FP-216]] to [[FP-225]] |
| **M6** | Field entry for equipment, water, storage, shipments and traceability lots. Most of the work is in the web console | [[FP-226]] to [[FP-236]] |
| **M7** | Comparison with similar farms · forecasts · spoken instructions · local languages · voice entry | [[FP-243]] to [[FP-250]] |

### 4.11 Main flows

All examples use the same batch: 1,000 chicks, 30 deaths in the end, 10 birds eaten at home.

**Flow 1. First opening and first batch** (J1)

```mermaid
flowchart TD
  A[Choose the language<br/>French is selected] --> B[Phone number, +237 proposed]
  B --> C[6-digit code by SMS]
  C --> D[My name]
  D --> E[Consent, in short sentences]
  E --> G[Short guide, can be skipped]
  G --> H{What first?}
  H -->|My farm| I[Name and place of the farm]
  I --> J[Activity, arrival date, number, cost<br/>1,000 chicks, 600,000 FCFA]
  J --> K[Batch page: 1,000 live]
  K --> L[Choose a treatment plan<br/>then allow reminders]
  H -->|Try first| M[Sample farm]
  M --> I
```

- Only the steps from the phone number to the code need the internet, one time.
- February asked "are you an owner or a worker?". This is removed: who creates a farm is its owner, and a worker joins by invitation (M3).
- No waiting screen. The app opens as fast as it can.

**Flow 2. A normal day** (J2), on 12/04/2027

```mermaid
flowchart LR
  A[Open the app] --> B[Vaccine B: tap Done<br/>check the number, save]
  B --> C[Deaths: 3, save]
  C --> D[Feed: 2 bags, save]
  D --> E[Home: nothing left for today]
```

The batch, the day and the last feed type are already chosen. After each record the message "Saved on this phone" appears with *Undo*.

**Flow 3. Record deaths** (J2)

```text
+--------------------------------------+
| <  Deaths, batch B7                  |
|    980 live, 12 isolated             |
|                                      |
|  Day      [ Today v ]                |
|                                      |
|  How many died?                      |
|      [  -  ]      3      [  +  ]     |
|                                      |
|  Nothing recorded yet today          |
|  Where?  (o) In the batch            |
|          ( ) In isolation            |
|  More: cause, note, photo            |
|                                      |
|  [              Save              ]  |
+--------------------------------------+
```

- Result: **977 live**, 23 deaths, death rate 2.3%.
- A tap on the number opens a number keypad. Nobody should tap "+" 40 times.
- "Where?" appears only when the batch has isolated birds.
- If deaths are already recorded for that day, the form says it first: "2 already recorded today". This prevents two people from recording the same birds.
- More deaths than live birds is refused next to the number, and the form stays filled.
- If the limit of the death alert is reached, the next screen shows the alert at once, with what the farmer can do: look at the days, isolate birds, call a vet. It gives no medical advice.

**Flow 4. Sick birds** (J3)

```mermaid
flowchart TD
  A["980 live"] --> B["Isolate 12 birds<br/>980 live, 12 isolated"]
  B --> C["Treatment for the isolated birds<br/>medicine, last dose, 6,000 FCFA<br/>cost goes to the batch"]
  C --> D{"Each day"}
  D -->|"3 die in isolation"| E["977 live, 9 isolated"]
  D -->|"9 are healed"| F["Return 9<br/>977 live, none isolated"]
  E --> D
  F --> G["The batch shows:<br/>safe to sell from ..."]
```

The rule for the safe-to-sell date is in [[FP-ADR-015 - Waiting period set per medicine and applied to the whole batch|FP-ADR-015]]. The screen always shows the date with its reason: the medicine and the last dose.

**Flow 5. An earlier day, and the missed-day question** (J6)

```mermaid
flowchart TD
  A[Open the app on 09/04] --> B{"08/04: no deaths,<br/>or not recorded?"}
  B -->|No deaths| C[08/04 = 0 deaths]
  B -->|There were deaths| D[Deaths form, day 08/04 chosen]
  B -->|Not recorded| E[08/04 stays a missed day<br/>not asked again]
  B -->|No answer| F[The question stays on the home screen]
  E -.->|later| D
```

- The question never blocks the work of today. It is asked once for several missed days, with an answer for all or day by day ([[FP-136]]).
- Every form has the same choice of day: **Today, Yesterday, Another day**. Days before the arrival and after today cannot be chosen.
- A late record shows both dates: "08/04, entered on 12/04".
- If a late record makes an earlier count impossible, the message names the day on which the count would fall below zero ([[FP-135]]).
- In charts, a missed day is an empty space with a dotted border, never a zero.

**Flow 6. A sale with part payment** (J4). 960 live: 30 died, 10 were eaten at home. Sale A (400 birds, 1,000,000) is already recorded, so 560 are left.

```text
+--------------------------------------+
| <  Sale, batch B7                    |
|    560 live                          |
|    Covers your costs from 1 524 FCFA |
|                                      |
|  Buyer       [ Buyer B           v ] |
|  Birds       [ 150                 ] |
|  Price       (o) each  ( ) total     |
|              [ 2 800          FCFA ] |
|  Total       420 000 FCFA            |
|                                      |
|  Paid now    [ 200 000        FCFA ] |
|  Left to pay 220 000 FCFA            |
|  Pays on     [ 15/05/2027        v ] |
|                                      |
|  [              Save              ]  |
+--------------------------------------+
```

- Result: **410 live**, Buyer B owes 220,000. The price that covers the costs becomes 1,057 FCFA.
- The lowest price is calculated with the costs recorded so far: (1,853,000 - 1,000,000) / 560 = 1,523.2, rounded up to 1,524. The screen says that future costs are not included.
- "Paid now" is empty by default. Empty means not paid, and the sale says so.
- Before the safe-to-sell date, a full message names the medicine and the date. The buttons are "Do not sell yet" and "Sell anyway".

**Flow 7. Close a batch** (J5)

```mermaid
flowchart TD
  A[410 live: sale C of 410 at 2,300] --> B[0 live]
  B --> C["The app proposes: close the batch?"]
  C --> D["2 reminders will be cancelled<br/>Cancel them and close"]
  D --> E[Summary]
  E --> F[Buyer B pays 220,000 later:<br/>accepted, the batch stays closed]
  X[Birds still alive] --> Y["410 birds are still here.<br/>Sold, died, eaten, given, lost?"]
```

```text
+--------------------------------------+
| Batch B7, closed                     |
|                                      |
| Profit                510 000 FCFA   |
| 21.6% of sales                       |
| Cash received       2 143 000 FCFA   |
| Still owed            220 000 FCFA   |
|--------------------------------------|
| Sales               2 363 000 FCFA   |
| Costs               1 853 000 FCFA   |
|--------------------------------------|
| 1 000 chicks: 960 sold, 30 died,     |
| 10 eaten at home                     |
| Death rate 3.0%                      |
| Feed for 1 kg of growth: 1.79 kg     |
+--------------------------------------+
```

Profit, cash and money owed are always shown together, because a profit that nobody has paid yet is not money in the hand.

**Flow 8. A new phone** (J6): sign in, choose the farm, watch the running batches arrive first, work. The app says when the old phone last sent its records, because what was recorded after that is not here ([[FP-129]]).

Flows of M2 and later are written with their milestone, when the farmer's answers are known.

### 4.12 Colors, sizes and text

Contrast is calculated with the WCAG formula. Level AA asks for 4.5:1 for text and 3:1 for large text, icons and borders of fields ([WCAG 2.2](https://www.w3.org/TR/WCAG22/)).

| Token | Color | Used for | Contrast |
| --- | --- | --- | --- |
| `primary` | `#2E7D32` green | Main button, active tab. White text | 5.13 with white |
| `primaryDark` | `#1B5E20` | "Saved" message. White text | 7.87 with white |
| `primaryContainer` | `#E8F5E9` | Selected item | 7.00 with `#1B5E20` text |
| `accent` | `#F57C00` orange | Fill of one strong button. **Dark text or icon only** | 5.95 with `#212121`; white would be 2.70 |
| `text` | `#212121` | Main text and numbers | 16.10 on white, 14.77 on `#F5F5F5` |
| `textSecondary` | `#616161` | Dates, hints | 6.19 on white, 5.68 on `#F5F5F5` |
| `background` | `#F5F5F5` | Behind cards | |
| `surface` | `#FFFFFF` | Cards, forms | |
| `outline` | `#757575` | Border of fields and unselected choices | 4.61 on white, 4.23 on `#F5F5F5` |
| `divider` | `#E0E0E0` | Lines between rows, decoration only | 1.32, so never a field border |
| `warning` | `#BF360C` on `#FFF3E0` | Icon and title of a warning. Body in `text` | 5.11 |
| `error` | `#B71C1C` on `#FFEBEE` or white | Error icon and text | 5.75 and 6.57 |
| `info` | `#1565C0` on `#E3F2FD` or white | Information | 5.03 and 5.75 |

The script that checks these pairs becomes part of the build ([[FP-106]]). AA is a minimum: the numbers a farmer needs (live count, amounts) always use `text`.

**Text sizes.** The system font of the phone, so that no font is added to the app.

| Style | Size | Weight |
| --- | --- | --- |
| Big number (live count, profit) | 32 sp | Bold |
| Screen title | 24 sp | Bold |
| Section title | 20 sp | Semi-bold |
| Card title, button | 18 sp | Semi-bold |
| Body, fields | 16 sp | Regular |
| Secondary text, tab names | 14 sp | Medium |

Nothing is smaller than 14 sp, and nothing the farmer must read to act is smaller than 16 sp. Screens must stay usable with the system text size at 200%: content scrolls, and labels take a second line instead of being cut.

**Spacing:** 4, 8, 16, 24, 32, 48 dp. **Screen margin:** 16 dp. **Corners:** 8 dp for cards and fields. **Touch targets:** at least 48 x 48 dp, 56 dp high for main buttons, with at least 8 dp between two targets. **Designed for** a width of 360 dp.

**Movement:** short and useful, at most 250 ms. None when the phone is set to remove animations. A light vibration confirms a save, and a stronger one an error.

### 4.13 Components and their states

| Component | Rules |
| --- | --- |
| Main button | One per screen, full width, 56 dp, at the bottom. Words in normal letters, not capitals, starting with a verb |
| Second button | White, border `primary`, text `primary` |
| Dangerous button | `#B71C1C` with white text (6.57), only in a confirmation |
| Number entry | Large "-" and "+" of 56 dp, the number between them opens a keypad. Never below 0 |
| Money entry | Number keypad, spaces added while typing, "FCFA" always visible |
| Choice of day | Today, Yesterday, Another day |
| Batch card | Name, day, live count, isolated count, the quick buttons |
| Alert card | Icon, title in words, what happened, one button |
| Message after saving | "Saved on this phone", with *Undo* for 8 seconds. It is also read aloud by screen readers |
| Lists | The name on the left, the number on the right. Days as titles |
| Chart | One subject per chart, values written on it, and the same figures as a list below |

| State | How it looks |
| --- | --- |
| Pressed | Darker fill |
| Cannot be used | Avoided. The button stays active and explains what is missing when tapped |
| Saving | Immediate. No spinner for a local save |
| Loading (first download only) | Progress with words: "Batches: 2 of 5" |
| Empty | One sentence and one button: "No batch yet. Start a batch" |
| Error in a field | Red border, icon, and the reason under the field. What was typed stays |
| To send | Small arrow icon and the words "to send" |
| To check | Question icon, the words "to check", and the page that explains |

**Sync state at the top** ([[FP-127]]): "2 to send", "Sending", "All sent, 18:42", "1 to check". Without internet the same words are used. After 3 days without sending, the state says "Only on this phone for 3 days".

### 4.14 Icons and sound

- One icon set: Material Symbols (licence Apache-2.0), with drawn animals in the same style where it has none.
- **No emoji in the app.** The February drawings used emojis as icons, and each phone draws them differently.
- An icon always has a word beside or under it, except for back and close, which have a spoken name.
- Sizes: 24 dp in lists, 32 dp on quick buttons, 48 dp on alerts and empty screens.

| Meaning | Icon idea | Word (FR / EN) |
| --- | --- | --- |
| Deaths | Bird lying down, to test with farmers. No skull | Mortalité / Deaths |
| Feed | Feed bag | Aliment / Feed |
| Medicine, vaccine | Syringe | Traitement / Treatment |
| Isolation | Fence around a bird | Isolement / Isolation |
| Money | Banknotes | Argent / Money |
| Sale | Hand with a bird | Vente / Sale |
| Home use | Cooking pot | Consommé à la maison / Home use |
| To send | Arrow up | À envoyer / To send |
| To check | Question mark in a triangle | À vérifier / To check |

**Spoken instructions** come in M7 ([[FP-248]]). From M0, the title bar keeps the place of a loudspeaker button, and each screen has one identifier, so that a recording can be attached without changing the screens.

**Screen readers:** each card is read as one sentence, for example "Batch B7, day 43, 980 live birds, 12 of them isolated". Tested with TalkBack in M1 and with VoiceOver before the iPhone app is published.

### 4.15 Words

**Rules for texts**

- At most 15 words in a sentence, one idea each.
- The farmer's words, not the accountant's. An uncommon word is explained on the spot.
- Say what to do, not what failed.
- The subject is the animal or the money, not the system: "3 deaths recorded", not "Operation successful".
- Numbers in digits, with a space between thousands. Dates as 12/04/2027 in both languages.
- French uses *vous*. French texts are usually longer than English ones, so each screen is checked in both, and no label has a fixed width.
- No text in the code. Plurals follow the rules of each language. Names of activities, causes and units come from the packs.
- On the first opening, French is selected, even if the phone is in English.

| French | English |
| --- | --- |
| Enregistrer | Save |
| Annuler (leave without saving) | Cancel |
| Défaire (just after saving) | Undo |
| Corriger | Correct |
| Continuer | Continue |
| Retour | Back |
| Ajouter | Add |
| Rechercher | Search |
| Filtrer | Filter |
| Aujourd'hui, Hier, Autre jour | Today, Yesterday, Another day |
| Cette semaine | This week |
| Enregistré sur ce téléphone | Saved on this phone |
| Tout est envoyé | All sent |
| Commencer un lot | Start a batch |
| Clôturer le lot | Close the batch |
| Combien de morts aujourd'hui ? | How many died today? |
| 980 vivants, dont 12 isolés | 980 live, 12 isolated |
| Aucun mort, ou pas enregistré ? | No deaths, or not recorded? |
| Aliment distribué | Feed given |
| Aliment bientôt fini : 5 jours | Feed is low: 5 days left |
| Traitement à faire aujourd'hui | Treatment due today |
| En retard de 1 jour | 1 day late |
| Vente possible à partir du 17/04/2027 | Safe to sell from 17/04/2027 |
| Reste à payer | Left to pay |
| Argent reçu | Cash received |
| Bénéfice | Profit |
| Perte | Loss |
| Consommé à la maison | Home use |
| Prix minimum pour couvrir les dépenses | Lowest price that covers the costs |

"Supprimer / Delete" from February is not used for records, because nothing is deleted. It stays for the account only.

**Error messages.** Each says what happened and what to do. The codes are in the [[FarmPulse - API Style Guide|API Style Guide]].

| Situation | French | English |
| --- | --- | --- |
| More deaths than live birds | Il reste 410 vivants. Vérifiez le nombre de morts. | 410 are alive. Check the number of deaths. |
| Impossible on an earlier day | Le 11/03, il ne restait que 2 vivants. Vérifiez la date ou le nombre. | On 11/03 only 2 were alive. Check the date or the number. |
| Date in the future | Cette date n'est pas encore arrivée. | This date has not come yet. |
| Date before the arrival | Le lot est arrivé le 01/03/2027. Choisissez une date après. | The batch arrived on 01/03/2027. Choose a later date. |
| Internet needed (sign-in only) | Il faut internet une seule fois, pour recevoir le code. Votre numéro est gardé. | You need the internet once, to receive the code. Your number is kept. |
| Wrong code | Ce code n'est pas le bon. Encore 3 essais. | This code is not right. 3 tries left. |
| Code too old | Ce code est trop vieux. Demandez un nouveau code. | This code is too old. Ask for a new one. |
| Session ended | Vos 14 saisies sont gardées ici. Connectez-vous pour les envoyer. | Your 14 records are kept here. Sign in to send them. |
| Payment too high | Il reste 220 000 FCFA à payer. Vérifiez le montant. | 220 000 FCFA is owed. Check the amount. |
| Sold before the safe date | Médicament donné le 10/04. Attendez le 17/04/2027 pour vendre ou manger. | Medicine given on 10/04. Wait until 17/04/2027 to sell or eat. |
| Birds left at closing | Il reste 410 vivants. Que sont-ils devenus ? | 410 are still alive. What happened to them? |
| Records that do not agree | Deux saisies ne vont pas ensemble. Choisissez la bonne. | Two records do not agree. Choose the right one. |
| Phone full | Pas enregistré : le téléphone est plein. Libérez de la place. Votre texte est gardé. | Not saved: the phone is full. Free some space. Your text is kept. |
| Wrong phone date | Votre téléphone dit 01/01/2015. Quelle est la date d'aujourd'hui ? | Your phone says 01/01/2015. What is today's date? |
| Unexpected error | Un problème est arrivé. Vos saisies sont gardées. Réessayez. | Something went wrong. Your records are kept. Try again. |

Aniki reads all French texts once, then a farmer explains the ten most used words ([[FP-107]]).

### 4.16 Speed, size and battery

| Limit | How |
| --- | --- |
| Opens in under 3 s (NFR-001) | The first screen reads the database only. Packs, sync and photos start afterwards. No splash delay |
| Lists in under 1 s (NFR-002, NFR-005) | Indexes by farm, batch and event date. Lists load page by page. Figures of running batches are kept ready and updated after each record |
| 1 GB of memory | Small photos in lists. No image wider than the screen |
| Under 40 MB (NFR-018) | Not proven yet with Compose and SQLCipher. Measured at each build from [[FP-102]]; the encryption part is measured in [[FP-123]] |
| Under 5% of battery a day (NFR-025) | No permanent service, no location in the background, grouped sync |

Measured on the reference phone in [[FP-167]], the weakest phone used by the farmer and his friends.

### 4.17 Checklist for a new screen

- [ ] One task, one main button, a back arrow
- [ ] Works in airplane mode and keeps a draft
- [ ] French and English, with the text size at 100% and 200%, on a width of 360 dp
- [ ] Only tokens of 4.12; no meaning by color alone
- [ ] Names for screen readers
- [ ] Empty, error and "to check" states
- [ ] No money when the role is Worker
- [ ] Words from the Glossary, and examples whose figures are right

### 4.18 What changed from the February design

| February 2026 | Now | Why |
| --- | --- | --- |
| 485 of 500 alive shown as 92% | 97.0% | Wrong calculation |
| 28 of 30 piglets shown as 88% | 93.3% | Wrong calculation |
| Sold birds counted in the mortality figure | Death rate from deaths only ([[FarmPulse - DD-004 Broiler Batches\|DD-004]]) | A sold bird is not dead |
| White icon on orange, white text on `#4CAF50` | Dark icon on orange, white text on `#1B5E20` | 2.70:1 and 2.78:1 fail. February claimed 3.9:1 for orange |
| Borders of fields in `#E0E0E0` | `#757575` | 1.32:1 cannot be seen in the sun |
| Labels of 12 sp, buttons in capitals | 14 sp or more, normal letters | Easier to read |
| Choice "keep mine or keep the other" for every conflict | Movements add up. The farmer is asked only when the app cannot decide | Keeping one would lose the other ([[FP-ADR-007 - Sync by change log and movements, never totals\|FP-ADR-007]]) |
| Closing needs a sale and no waiting treatment | Needs 0 live animals | All birds can die or be eaten |
| Separate batch for sick birds | Isolation inside the batch | The farmer's own practice ([[FarmPulse - Farmer Research\|Farmer Research]]) |
| Swipe left to delete | Removed | Hidden and dangerous |
| First screen shown for at least 3 seconds | Removed | The app must open in under 3 seconds |
| Role asked at sign-up | Removed | The role belongs to each farm |
| Emojis as icons, skull for deaths | One icon set, no skull | Emojis differ between phones; the skull is harsh on a daily screen |

## 5. Failure modes

| Failure | Effect on users | Detection | Mitigation |
| --- | --- | --- | --- |
| The phone stops background work | Reminders come late or not at all; records leave later | Planned and real time of each reminder | One alarm a day; the home screen lists everything; sync at opening |
| Notifications refused | Nothing rings | Checked at each opening | A line on the home screen with a button to the settings |
| The app is stopped during a form | The form could be lost | Automated test | Draft in the database |
| A migration fails after an update | The farm does not open | Crash report; the app catches the error | Old file kept; the previous structure is never deleted; correction by a new version |
| The database key is lost | The file cannot be opened | Error when opening | Get the farm back from the server; records not sent are lost, and the app says so |
| The encryption does not work on iPhone | Data readable on a stolen phone | Automatic check that the file cannot be opened without the key | [[FP-123]] before any real data; fallback in [[FP-ADR-006 - Room as the encrypted database on the phone\|FP-ADR-006]] |
| The app is too large or slow on low-end phones | Farmers cannot install or use it | Size at each build; measures in [[FP-167]] | Remove unused code and images; replace the heaviest library |
| A text is missing in one language | A word in the wrong language | The build fails | No release without both |
| The phone is borrowed | Someone reads the money | None | Advice to lock the phone; profiles with a PIN in M3 |
| The phone date is wrong | Wrong day proposed | Compared with the server and the last record | The app asks for the date ([[FarmPulse - DD-003 Offline Sync\|DD-003]], section 4.15) |

## 6. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Shared screens or native screens | **Compose Multiplatform for both** · Compose on Android and SwiftUI on iPhone | One set of screens, because one person builds them ([[FP-ADR-003 - Kotlin Multiplatform with Compose Multiplatform, Android first\|FP-ADR-003]]) |
| Local database | **One file per person** · One file with a filter by person · One per feature | One file per person. A filter can be forgotten, and a file per feature breaks the single transaction |
| Reminders | One per task · **One a day** | One a day. Android may allow only one, and a farmer with five batches would receive too many |
| Navigation | **Four tabs of February** · One menu · A central "+" button | Four tabs. Everything is visible. The quick buttons are on the batch card, where the batch is already known |
| Missed day | Count it as zero · Force an answer · **Ask without blocking** | Ask. Zero would be false, and a forced answer would be invented |
| Font | **System font** · Own font | System font: no extra size, and it follows the phone's settings |

## 7. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | Encrypted database, key in the phone's key store, session encrypted, screens of money hidden in the list of recent apps. See [[FarmPulse - Threat Model]] |
| Privacy | No contact list, no microphone before M7, location only when the farmer places the farm. The camera opens only to add a photo or, from M2, to scan a tag. A buyer can be a nickname, and the phone number is optional |
| Reliability | Save first, in one transaction. Confirm only after it. Nothing waits for the server |
| Observability | Crash reports and measures without names, phone numbers or amounts ([[FP-105]]). "Report a problem" shows what will be sent |
| Cost | No paid library. Every addition has an allowed licence ([[Engineering Standards]]). SQLCipher's licence asks for a notice in the app ([Zetetic](https://www.zetetic.net/sqlcipher/license/), read on 2027-01-01), shown on the "Licences" page |
| Accessibility and localization | Sections 4.12 to 4.15. Local languages (Fulfulde, Bamileke, Ewondo) in M7 |

## 8. Testing and rollout

- **Each component** has pictures in all its states, at 100% and 200% text size, in both languages.
- **Each flow** of 4.11 has one automated test in airplane mode.
- **Calculations** run the shared cases ([[FP-115]]).
- **With people:** the farmer records a normal day alone while someone watches the time and says nothing. Outdoors, at midday. Then one other farmer who has never seen the app.
- **Questions to ask them:** What does this number mean? Is your record lost? Which button would you press if five birds died?
- **Releases** go to Aniki's phone, then the father's, then his friends ([[FP-168]]). A farmer's phone with unsent records must survive every update.

Levels, tools and gates are in the [[FarmPulse - Test Strategy|Test Strategy]].

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | When is the iPhone app published: with the pilot (M1), or later? The code is ready for both, but publishing needs an Apple account and tests on a real iPhone | Aniki | M1 |
| 2 | Which phones and Android versions do the farmer and his friends use? | Farmer | M1 |
| 3 | Is a reminder "in the morning", up to an hour late and sometimes more, good enough? [[FP-149]] speaks of 08:00 | Farmer | M1 |
| 4 | Is the arrival day "day 0" or "day 1"? | Farmer | M1 |
| 5 | Does the farmer say *lot* or *bande* for a batch? | Farmer | M1 |
| 6 | Which picture for deaths is clear and acceptable? | Farmer | M1 |
| 7 | Do pilot farmers share their phone? If yes, profiles ([[FP-185]]) should come before M3 | Farmer | M1 |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers on managers, pay, the death alert, birds given away and message channels |
