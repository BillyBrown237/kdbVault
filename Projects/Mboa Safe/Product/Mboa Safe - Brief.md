---
type: brief
project: "[[Mboa Safe]]"
status: draft
version: 0.5
owner: Aniki
created: 2026-11-13
updated: 2026-11-13
tags: [mboa-safe, brief]
---
# Mboa Safe - Brief

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Client / sponsor** | None (personal project) |
| **Upstream** | [[Mboa Safe - Competitor Research\|Competitor Research]] |
| **Downstream** | [[Mboa Safe - Decision Log\|Decision Log]] · [[Mboa Safe - Backlog]] · [[Mboa Safe - Production Readiness Review\|Production Readiness Review]] |

## 1. Problem and goal
People in Cameroon have no app that tells them, in French and in English, what to do in the emergencies they actually meet, without an internet connection. The Cameroonian apps found send alerts (Traveler, Sipoh, SOS Cameroon); the closest guide is the international IFRC First Aid app, which is not built around Cameroon (see [[Mboa Safe - Competitor Research|Competitor Research]]).

**Goal:** Mboa Safe is a free, offline emergency guide for Cameroon on Android and iOS, modeled on Boreas (the Polish app built on Poland's official safety guide). A person under stress opens it, finds their situation in two taps, and reads a few short steps, what not to do, and who to call.

**Who it is for:** any adult in Cameroon with a smartphone, including low-end Android phones, who witnesses or lives an emergency; and the same person on a calm day, reading ahead.

**Decisions.** Aniki answered twice on 2026-11-13, after the first planning report and after the revision. Then he answered the remaining questions. The table says who decided each point; every design decision of version 1 is now his.

| # | Decision | Status | Where it is detailed |
| --- | --- | --- | --- |
| D1 | The app is bilingual, French and English, from version 1 | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-004 - French and English, one file per guide entry\|MBS-ADR-004]] |
| D2 | The app is free: no price, no ads, no in-app purchase | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-006 - Both stores, Google Play first, Cameroon first\|MBS-ADR-006]] |
| D3 | The app uses Firebase Analytics and Firebase Crashlytics. This replaces the earlier proposal that the app collect nothing and make no network request | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-007 - Firebase for analytics and crash reporting\|MBS-ADR-007]] |
| D4 | Version 1 covers the 16 guide entries of §7; conflict and security situations are left out | **Decided by Aniki, 2026-11-13** | §2, §7 |
| D5 | Success is defined by the criteria of §5, with no download target | **Decided by Aniki, 2026-11-13** | §5 |
| D6a | Google Play is released first, then the App Store | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-006 - Both stores, Google Play first, Cameroon first\|MBS-ADR-006]] |
| D6b | Version 1 is published in Cameroon only at first | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-006 - Both stores, Google Play first, Cameroon first\|MBS-ADR-006]] |
| D7 | The stack is Kotlin Multiplatform with Compose Multiplatform, with one shared UI | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-001 - Kotlin Multiplatform with Compose Multiplatform as the tech stack\|MBS-ADR-001]] |
| D8 | No emergency number is shown in the app until it is confirmed from an official Cameroonian source; a release build refuses placeholder numbers | **Decided by Aniki, 2026-11-13** | NFR-006, [[MBS-121]] |
| D9 | Analytics and crash reporting are off until the user turns on a switch on the first-launch screen (opt-in), and can be turned off in Settings | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-007 - Firebase for analytics and crash reporting\|MBS-ADR-007]], FR-011 |
| D9b | No advertising identifier, no search terms and no dial taps are ever sent; analytics events are limited to the list of story MBS-142 | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-007 - Firebase for analytics and crash reporting\|MBS-ADR-007]], NFR-002 |
| D10 | Of the other Firebase services, only Remote Config is used, and only to withdraw a guide entry or a number and to announce an update; it never delivers new text or numbers | **Decided by Claude on Aniki's delegation, 2026-11-13** ("make your decision") | [[MBS-ADR-009 - Remote Config to withdraw content, no other Firebase service\|MBS-ADR-009]], FR-012 |
| D11 | Guide content is written and bundled as JSON, with no YAML and no conversion step; a schema check in the build guards against writing mistakes | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-003 - Guide content authored and bundled as JSON\|MBS-ADR-003]] |
| D12 | Implementation starts with the MacBook. The Android target could be built on Windows, but Aniki does not want to start before the MacBook | **Decided by Aniki, 2026-11-13** | §4 |
| D14 | Withdrawal flags are fetched for every user, including those who declined analytics and crash reporting; stated in the privacy policy; still subject to the legal check of story MBS-144 | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-009 - Remote Config to withdraw content, no other Firebase service\|MBS-ADR-009]], DPIA |
| D15 | Any OCR feature (version 2 candidate) uses on-device text recognition; no VPS, no cloud OCR, photos never leave the phone | **Decided by Aniki, 2026-11-13** | [[MBS-ADR-010 - On-device text recognition for OCR features\|MBS-ADR-010]] |
| D13 | Three shared modules (`content`, `telemetry`, UI with feature packages); Firebase called through our own interface | **Decided by Aniki, 2026-11-13** (ADR-005 and ADR-008 accepted) | [[Mboa Safe - Decision Log\|Decision Log]] (ADR-005, ADR-008) |

## 2. Scope
**In scope (version 1)**
- A guide to the 16 emergency situations listed in §7, each as a guide entry with the same structure
- An emergency numbers screen that opens the phone's dialer
- Everything works fully offline; the content ships inside the app
- French and English, switchable in the app
- Android and iOS apps, published on Google Play first, then on the App Store
- Offline search and favourites (lower priority)
- Firebase Analytics and Crashlytics, with the user's agreement (D3, D9)
- Remote withdrawal of a wrong guide entry or number through Firebase Remote Config (D10, lower priority)

**Out of scope (version 1)**
- Alerts, panic buttons, SMS or location sharing (what Traveler, Sipoh and SOS Cameroon already do); push notifications
- Accounts, sign-in, any server or backend of our own
- New guidance text or numbers delivered without an app release (see [[MBS-ADR-003 - Guide content authored and bundled as JSON|MBS-ADR-003]])
- Advertising, and any Firebase service other than Analytics, Crashlytics and Remote Config ([[MBS-ADR-009 - Remote Config to withdraw content, no other Firebase service|MBS-ADR-009]])
- Maps, nearest hospital or pharmacy finders, live weather or flood warnings
- Video and audio content; languages other than French and English (Pidgin, Fulfulde and others are candidates for later)
- Guidance for armed conflict, kidnapping, civil unrest or crime: sensitive, hard to source, and risky to get wrong
- Medical diagnosis, medicine doses beyond what a cited reference states, and anything that replaces a call to the emergency services
- Tablets as a designed layout (the phone layout must simply work on them)

## 3. Requirements
| ID | Requirement | Priority | Verified by |
| --- | --- | --- | --- |
| FR-001 | A user can read step-by-step guidance for an emergency situation | Must | Manual test on both platforms |
| FR-002 | The home screen lists every emergency situation, grouped by category; any guide entry is reachable in at most two taps from the home screen | Must | Manual test; navigation test |
| FR-003 | Every guide entry shows the same parts in the same order: title, when it applies, numbered steps, what not to do, who to call, and its sources with the last reviewed date | Must | Automated content validation; manual check of every entry |
| FR-004 | A user can open a screen of emergency numbers and tap one to open the phone's dialer with the number filled in; the app never places a call by itself | Must | Manual test on a real phone of each platform |
| FR-005 | The app is available in French and English: it starts in the device language (French if the device is in French, otherwise English) and the user can switch language in the app at any time | Must | Manual test on both platforms; automated check that every text exists in both languages |
| FR-006 | A user can search guide entries by words of the title or keywords, offline | Should | Automated test of the search function; manual test in airplane mode |
| FR-007 | An About screen shows the disclaimer, the sources and credits, the content version and date, the licence of the content, and a contact address | Must | Manual test |
| FR-008 | On first launch the app shows, once, that it does not replace the emergency services and is not medical advice; the user must acknowledge it before the home screen | Must | Manual test with a fresh install |
| FR-009 | A user can mark guide entries as favourites and see them first on the home screen | Could | Manual test; automated test of the stored list |
| FR-010 | The app follows the system light or dark theme | Should | Manual test on both platforms |
| FR-011 | The user chooses whether usage and crash data are sent: one switch on the first-launch screen, off by default, explained in plain words; the choice can be changed at any time in Settings and takes effect at once | Must | Manual test with a fresh install; network monitor (story MBS-119) |
| FR-012 | A guide entry or an emergency number found to be wrong can be withdrawn remotely: from the next launch after the phone has been online, it is replaced by an "under review, call the emergency services" notice. No new text or number is ever delivered this way | Should | Manual test with a flag set in the console; test with the network blocked |
| NFR-001 | Every guide screen works with the device in airplane mode | Must | Manual test in airplane mode on both platforms |
| NFR-002 | Data protection. The app has no account and no advertising, and never asks for a name, phone number, contact or location. The only data that leaves the device is what Firebase Analytics, Crashlytics and Remote Config send to Google: app-instance and installation identifiers, device and app information, the events listed in story MBS-142, crash reports. Analytics and crash data are sent only after the user agreed (FR-011). The advertising identifier, search terms, dial taps and any text typed by the user are never sent. Everything sent is listed in the DPIA and the privacy policy | Must | Network monitor run with consent off and on (story MBS-119); review of the DPIA inventory against the build; CI check on dependencies |
| NFR-003 | Readability under stress: body text is at least 18 sp / 18 pt at default settings (design target); a step is one action in one short sentence; the main action of every screen is reachable with the thumb of the hand holding the phone; no screen needs horizontal scrolling | Must | Design review against the checklist of §6.3; content validation of step length |
| NFR-004 | Accessibility: every control has a screen-reader label (TalkBack, VoiceOver); text and essential icons meet a contrast ratio of 4.5:1 (WCAG 2.1 level AA); touch targets are at least 48 × 48 dp on Android and 44 × 44 pt on iOS; layouts hold with the system font size at its largest setting | Must | Manual pass with TalkBack and VoiceOver; contrast check of the palette; test at largest font size |
| NFR-005 | The app is usable on low-end Android phones: design targets (estimates, to be confirmed on a real device) are a cold start to the home screen in at most 3 seconds and a download size of at most 30 MB; it uses no background work and keeps no screen awake | Should | Measurement on the reference low-end phone chosen in [[MBS-116]]; size read in the Play Console |
| NFR-006 | Content integrity: every guide entry and every emergency number carries a named source and a last reviewed date; the build fails if an entry lacks a required part, a source, or one of the two languages; placeholder numbers can never reach a release build | Must | Automated content validation in the build; release checklist |
| NFR-007 | Android and iOS are built from one codebase and behave the same, except where a platform convention differs (back navigation, status bar, safe areas) | Must | Same manual test script passes on both platforms |
| NFR-008 | Each store release meets the store's rules: complete listing in French and English, privacy declarations that match NFR-002 and the DPIA, a published privacy policy, content rating questionnaire answered, and the disclaimer in the listing | Must | [[Mboa Safe - Production Readiness Review\|Production Readiness Review]] signed off per store |
| NFR-009 | Network independence. Every screen works fully with Firebase unreachable; the app never waits on the network: start-up, navigation and every guide entry behave the same online, offline, and with Google's endpoints blocked; remote flags are fetched in the background and applied from the cache at the next launch | Must | Manual test with the endpoints blocked (stories MBS-120 and MBS-143); start-up time compared with and without network |

## 4. Constraints and assumptions
- **Deadline / budget:** No deadline. Implementation starts when Aniki has his MacBook (he works on Windows today): he confirmed on 2026-11-13 that he does not want to start the Android part on Windows, although the stack would allow it. Until then: planning and the no-code stories (outreach, reading, the privacy law check). Known costs, from [[Mboa Safe - Competitor Research#F. Store accounts and tooling facts|Competitor Research §F]]: Google Play account US$25 once (not paid yet); Apple Developer Program $99 per year. Firebase is used on its no-cost Spark plan ([[Mboa Safe - Competitor Research#I. Firebase and Kotlin Multiplatform facts|Competitor Research §I]]). No other paid service is planned
- **Technology:** Kotlin Multiplatform with Compose Multiplatform and one shared UI, decided by Aniki ([[MBS-ADR-001 - Kotlin Multiplatform with Compose Multiplatform as the tech stack|MBS-ADR-001]], [[MBS-ADR-002 - One shared UI for both platforms|MBS-ADR-002]]). Everything for iOS needs the MacBook, and by Aniki's choice the Android work waits for it too. Firebase has no official Kotlin Multiplatform SDK ([[MBS-ADR-008 - Firebase behind our own interface, official SDKs per platform|MBS-ADR-008]])
- **People:** Built alone by Aniki (tier S). His skills: Angular, React and Next.js, .NET, Express, React Native, Kotlin
- **Content:** No official public guide exists to copy. Content is written in our own words from named references and must be reviewed by a qualified person before release; that reviewer is not found yet (open question 4, deferred by Aniki; task in the home note). The sourcing strategy is §7.5
- **Privacy and law:** The project now processes personal data in the legal sense (device and installation identifiers sent to Google), so the home note's `personal_data` flag is true and a [[Mboa Safe - Data Protection Impact Assessment|DPIA]] exists. Cameroon's law n° 2024/017 of 23 December 2024 applies; its text has not been read yet, only summaries (story [[MBS-144]])
- **Engineering:** The vault's [[Engineering Standards]] apply, in particular §3.3 (Kotlin) extended to shared code, and the Definition of Done
- **Assumptions:** Users have Android or iOS smartphones, often low-end Android with little free storage and intermittent data; French is the more common device language and English the second. These are assumptions, not measured facts
- **Decisions:** listed as D1 to D15 in §1, all decided or confirmed by Aniki on 2026-11-13, each marked as decided by Aniki or still to confirm

## 5. Success criteria
Proposed for Aniki (decision D5, to confirm). No download target is set: none could be justified with a source.

- Version 1 is live on Google Play and on the App Store for Cameroon
- All 16 guide entries of §7 exist in French and in English, each with named sources and a last reviewed date
- Every emergency number shown was confirmed from an official Cameroonian source and tested from a phone
- A qualified person reviewed the content before release and is credited (with their agreement) on the About screen
- Every screen passes the airplane-mode test and the accessibility pass on both platforms
- The store privacy declarations and the privacy policy describe exactly what the app sends, and a network check confirms it (story MBS-119)
- Every screen works offline and with Firebase unreachable

## 6. Design brief

No mockups; this section is the brief a design or implementation session works from. Decisions behind it: [[MBS-ADR-002 - One shared UI for both platforms|MBS-ADR-002]].

### 6.1 Screens

| # | Screen | What it shows | Main actions |
| --- | --- | --- | --- |
| S1 | First-launch screen | App name, two or three sentences: this app does not replace the emergency services and is not medical advice; call first when you can. Language choice (Français / English). One switch, off by default: send usage and crash data to help improve the app, with one line saying what is sent and to whom | Choose language; set the switch or leave it; "I understand" |
| S2 | Home | A fixed "Emergency numbers" button at the top; a search field; favourites if any; then the categories (First aid, Disasters and accidents, Health) each with its guide entries as large rows with an icon and a title | Open a guide entry; open numbers; search |
| S3 | Guide entry | Title; "When this applies" in one or two lines; numbered steps, one action each; a clearly separated "Do not" list; "Who to call" with dial buttons; at the bottom, sources and last reviewed date; a favourite toggle in the header | Scroll; dial; mark favourite; back |
| S4 | Emergency numbers | One large row per service: name, number, a dial button; a line with the source and the date each number was verified | Dial |
| S5 | Search results | The search field and matching guide entries as rows; a clear empty state that offers the full list | Open a guide entry |
| S6 | Settings | Language (Français / English); the usage and crash data switch; theme follows the system (shown, not editable in version 1) | Switch language; turn data sending on or off |
| S7 | About | Disclaimer in full; sources and credits; content version and date; content licence; what data the app sends and the privacy policy address; contact address; app version | Read |

### 6.2 Navigation

```mermaid
flowchart TD
  S1[S1 First-launch screen] -->|once| S2[S2 Home]
  S2 --> S3[S3 Guide entry]
  S2 --> S4[S4 Emergency numbers]
  S2 --> S5[S5 Search results]
  S5 --> S3
  S3 -->|Who to call| DIAL([Phone dialer])
  S4 --> DIAL
  S2 --> S6[S6 Settings]
  S6 --> S7[S7 About]
```

- One stack, no tab bar and no drawer: Home is the hub, everything is one or two taps away, and Back always returns towards Home
- The Emergency numbers button is on Home and at the "Who to call" part of every guide entry; it never moves
- No screen asks for a permission. Dialing hands the number to the phone's own dialer

### 6.3 Rules for readability under stress

These rules are the checklist that verifies NFR-003.

1. **Large type.** Body text at least 18 sp / 18 pt; step numbers and titles larger; never below 16 for secondary text. Text scales with the system font size
2. **Few words.** One step is one action in one short sentence that starts with a verb. A guide entry aims for at most 7 steps before the first scroll; details go after the essential steps, never before
3. **One-handed.** Primary actions sit in the lower two thirds of the screen; rows are full width; nothing needs two fingers or a long press
4. **Life-saving step first.** Where calling is the first thing to do, the first step says so and carries the dial button
5. **"Do not" stands apart.** Its own block with a distinct icon and label, never mixed into the steps, and never signalled by colour alone
6. **No surprises.** No animation longer than a screen transition, no carousel, no pop-up after the first-launch screen, no sound. Nothing on screen ever waits for the network
7. **Low battery, low-end phones.** A true-dark theme on dark mode, no background work, no video, images only as small vector icons; lists render without loading spinners because everything is local
8. **Plain language.** Everyday words in both languages, no medical jargon without an explanation in the same sentence, no abbreviations

### 6.4 Accessibility

The targets of NFR-004 apply to every screen: screen-reader labels and a logical reading order (title, when it applies, steps in order, do not, who to call); headings marked as headings; contrast of 4.5:1 or better in both themes; touch targets of 48 dp / 44 pt or more; layouts that reflow at the largest system font size; information never carried by colour alone; the language of each text declared so the screen reader pronounces French and English correctly.

### 6.5 Visual direction

Calm, serious and plain: closer to a road sign than to a lifestyle app. A near-white background in light mode and a near-black one in dark mode; one strong signal colour reserved for calling and for "Do not" warnings, and one calm colour for navigation; no gradients, no decorative illustration, no photos. One sans-serif typeface that the system already provides, in two weights. Icons are simple line pictograms, always paired with a text label. The name and icon must not imitate any state emblem, the Red Cross or Red Crescent, or any emergency service, so that the app is never mistaken for an official one. The exact palette and icon set are chosen in story [[MBS-104]] and checked for contrast.

## 7. Content plan

Decisions behind it: [[MBS-ADR-003 - Guide content authored and bundled as JSON|MBS-ADR-003]] (format: JSON files written by hand, checked by a schema in the build, bundled as they are) and [[MBS-ADR-004 - French and English, one file per guide entry|MBS-ADR-004]] (languages).

### 7.1 Structure of one guide entry

| Part | Content | Rule |
| --- | --- | --- |
| Identifier and category | A stable identifier (for example `flood`) and one of the three categories | Never changes once published |
| Title | The situation in the user's words | At most about 5 words |
| When it applies | How to recognise the situation | One or two short sentences |
| Steps | What to do, in order | One action per step; verb first; essential steps first |
| Do not | Common dangerous mistakes | Short list; each item starts with "Do not" / "Ne pas" |
| Who to call | Which service to call, by reference to the emergency numbers list | Never a number typed inside the entry: numbers live in one place |
| Keywords | Words people may search for, per language | Used by the offline search |
| Sources | The references the entry was checked against, with links | At least one named source |
| Last reviewed | Date of the last review, and by whom | Shown at the bottom of the entry |

### 7.2 Guide entries for version 1

Status values: **sourced** (relevance and guidance both have a named, read source), **needs permission**, **needs writing**, **needs translation**. Every entry also needs the review by a qualified person. "Relevance" sources are in [[Mboa Safe - Competitor Research#E. Emergencies that matter in Cameroon|Competitor Research §E]]. The guidance references named here are candidates to write from and check against; none was copied, and those marked "to read" were not opened during the planning session.

| # | Category | Guide entry | Guidance reference to write from | Status |
| --- | --- | --- | --- | --- |
| 1 | First aid | Unconscious but breathing | IFRC international first aid guidelines (to read); IFRC First Aid app as a model of scope | needs writing · needs translation |
| 2 | First aid | Not breathing (CPR) | IFRC international first aid guidelines (to read) | needs writing · needs translation |
| 3 | First aid | Choking | IFRC international first aid guidelines (to read) | needs writing · needs translation |
| 4 | First aid | Severe bleeding | IFRC international first aid guidelines (to read) | needs writing · needs translation |
| 5 | First aid | Burns | IFRC international first aid guidelines (to read); WHO fact sheet on burns (to read) | needs writing · needs translation |
| 6 | First aid | Fracture or bad fall | IFRC international first aid guidelines (to read) | needs writing · needs translation |
| 7 | First aid | Snakebite | WHO guidance on snakebite envenoming (to read) | needs writing · needs translation |
| 8 | First aid | Drowning | WHO fact sheet on drowning (to read); IFRC guidelines (to read) | needs writing · needs translation |
| 9 | First aid | Electric shock | IFRC international first aid guidelines (to read) | needs writing · needs translation |
| 10 | First aid | Convulsions | IFRC international first aid guidelines (to read) | needs writing · needs translation |
| 11 | Disasters and accidents | Flood | IFRC public awareness key messages for disaster risk reduction (to read); any DPC or Croix-Rouge camerounaise leaflet obtained through open question 4 | needs writing · needs translation |
| 12 | Disasters and accidents | Landslide | Same as flood | needs writing · needs translation |
| 13 | Disasters and accidents | Fire at home or at the market | Corps National des Sapeurs-Pompiers advice if obtained (open question 4); IFRC key messages (to read) | needs writing · needs translation |
| 14 | Disasters and accidents | Road accident | WHO road-safety and post-crash guidance (to read); IFRC guidelines (to read) | needs writing · needs translation |
| 15 | Disasters and accidents | Storm and violent wind | IFRC public awareness key messages (to read) | needs writing · needs translation |
| 16 | Health | Cholera and severe diarrhoea | WHO cholera fact sheet and the Ministry of Public Health's cholera messages (to read) | needs writing · needs translation |

No entry is **sourced** yet and none is blocked on **needs permission**, because nothing will be copied: permission becomes necessary only if text or pictures from the IFRC, the Croix-Rouge camerounaise or the DPC are reused as they are.

**Candidates for a later version** (in the DPC classification or suggested by the context, not planned): volcanic eruption and gas emission, earthquake, domestic gas leak, poisoning, childbirth emergency, malaria danger signs, heatstroke. The last five have no source in the research yet.

### 7.3 Emergency numbers list

One list, shown on screen S4 and referenced by every "Who to call" part. Each row: service name in both languages, number, source, date verified, date tested from a phone. Candidate rows are police, fire and rescue, medical emergency, gendarmerie and the public health line; **no number is recorded here**, because none of the first four is confirmed from an official Cameroonian source yet, and the one official finding (1510 on the Ministry of Public Health portal) still needs its purpose confirmed ([[Mboa Safe - Competitor Research#D1. Emergency numbers: status on 2026-11-13|Competitor Research §D1]], open question 3).

### 7.4 Writing and review process

How one guide entry goes from sources to a user's phone:

```mermaid
flowchart LR
  R[Read the references<br/>log them: MBS-137] --> D[Draft in French<br/>our own words]
  D --> T[Translate to English<br/>compare step by step]
  T --> Q[Qualified review<br/>MBS-127]
  Q --> S[Sign-off record<br/>reviewer, date]
  S --> B[Build validates<br/>and bundles]
  B --> A[App shows sources,<br/>review date, content version]
```

1. **Read and log.** For each entry, at least two named references are read in full and logged with the date read and their reuse terms ([[MBS-137]]; table in [[Mboa Safe - Competitor Research#G. Content sources: websites|Competitor Research §G]])
2. **Draft in French, in our own words,** following §6.3 and the entry structure of §7.1 ([[MBS-123]], [[MBS-124]], [[MBS-125]]). Nothing is copied. Where a source's terms allow adaptation (WHO, CDC), its required attribution and statements are added
3. **Translate into English** and compare the two versions step by step ([[MBS-126]])
4. **Qualified review.** A first-aid trainer or health professional reads every entry in both languages; an entry they do not approve does not ship ([[MBS-127]])
5. **Sign-off record.** For each entry: reviewer, date, version of the text reviewed; kept in the repository and reflected in the entry's last reviewed date
6. **Build and show.** The build refuses entries without sources, review date or one of the languages (NFR-006). In the app, each entry ends with its sources and last reviewed date; the About screen lists all sources, credits and the content version
7. **Cadence.** All content and all numbers are re-checked at least once a year, and at once when a reference changes, when a user or an office reports a problem, or when a remote withdrawal is used (targets, to confirm)

### 7.5 Sourcing strategy

**Where the content comes from** (Aniki's question of 2026-11-13). Three kinds of source, in this order of authority for a Cameroonian user:

1. **Cameroonian public bodies and the Croix-Rouge camerounaise.** Nothing usable was found on their websites, so this material is obtained by asking: in writing and, in Douala, in person. They are also where the emergency numbers are confirmed, where a reviewer is found, and where a later endorsement could come from
2. **International health and humanitarian organisations** (WHO, IFRC, CDC, UNICEF). Their websites give the technical substance. WHO and CDC publish terms that allow adaptation; IFRC material is read and cited, and reused only with permission
3. **Context sources** (ReliefWeb, ONACC, press). They show which emergencies matter and when, and are never the source of a step

The detailed tables live in the research note: **22 websites** with what each offers, its language, its reuse terms and whether it was opened ([[Mboa Safe - Competitor Research#G. Content sources: websites|Competitor Research §G]]), and **13 offices** with what to ask each one and the contact details that were found on official pages ([[Mboa Safe - Competitor Research#H. Offices and organisations to approach|Competitor Research §H]]).

**Sources per theme**

| Theme | Guide entries (§7.2) | Websites (§G numbers) | Offices to ask (§H numbers) |
| --- | --- | --- | --- |
| First aid | 1 to 10 | 3, 5, 6 as references; 1 for burns, drowning and snakebite; 9 for French wording | 2, 3, 9 for permission and a trainer; 12 for review |
| Fire | 13 | 4, 20 | 4 |
| Flood, landslide, storm | 11, 12, 15 | 4 for household messages; 12, 13, 17 for context | 1, 7, 11 |
| Road accident | 14 | 1, 3, 19 | 4, 2 |
| Cholera and severe diarrhoea | 16 | 1, 2, 10, 14, 15, 16 | 5, 6, 8, 10 |
| Emergency numbers | all | none is sufficient | 1, 4, 5, 6 (in writing) |

**How emergency numbers get confirmed:** each service is asked in writing for its own number (fire corps in Douala: [[MBS-138]]; public health offices: [[MBS-139]]; DPC for the national list: [[MBS-122]]); the answer, or an official page or poster, is recorded with its date in the research note; the number is then checked from a phone in a way the service accepts ([[MBS-121]]). A number without such a record does not ship (D8).

**Outreach order for Aniki** (none needs code or the MacBook): the Croix-Rouge camerounaise first (contact details found, and it can open the other doors), then the fire corps and the health delegation in Douala in person, then the DPC in Yaoundé in writing. Each contact is logged in the outreach log of the research note.

## Open questions
Closed or answered questions keep their number.

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | **Partly answered.** No official public guide exists online; the sourcing strategy is §7.5. Still open: will the DPC or the Croix-Rouge camerounaise share material or allow reuse? | Aniki | Story MBS-122 |
| 2 | **Closed 2026-11-13.** The 16 guide entries of §7.2 are confirmed by Aniki (D4) | — | — |
| 3 | **Still open.** The official emergency numbers. Canada's government page and Cameroon Tribune point to police 117, fire 118, medical 119; the Ministry of Public Health portal shows 1510 for its emergency operations centre; no Cameroonian official source was read for the first three (Competitor Research §D1) | Aniki | Story MBS-121 |
| 4 | **Deferred by Aniki, 2026-11-13.** Who is the qualified person who reviews the content (a first-aid trainer of the Croix-Rouge camerounaise, a doctor, a firefighter)? Covered by stories MBS-122, MBS-138 and MBS-139; listed in the home note's tasks | Aniki | Before story MBS-127 |
| 5 | **Closed 2026-11-13.** Bilingual French/English (D1), free (D2), the success criteria of §5 (D5) and Cameroon only at first (D6b) are all confirmed by Aniki | — | — |
| 6 | **Closed 2026-11-13.** Stack decided by Aniki; ADR-004, ADR-005 and ADR-008 accepted by him. Every ADR is now accepted | — | — |
| 7 | **Still open.** Is "Mboa Safe" free to use as a store name and not a registered trade mark in Cameroon (OAPI)? | Aniki | Before story MBS-133 |
| 8 | **Closed 2026-11-13.** Aniki has a Play Console account whose registration fee is not paid yet, so the 12-tester rule applies; he will recruit friends as testers | — | — |
| 9 | Which contact address appears in the app and the store listings, and under which developer name is the app published? | Aniki | Before story MBS-118 |
| 10 | **Deferred by Aniki, 2026-11-13.** Where is the privacy policy page hosted (both store consoles ask for a link)? Covered by story MBS-134 and the Production Readiness Review; listed in the home note's tasks | Aniki | Before story MBS-134 |
| 11 | Which low-end Android phone is the reference test device, and which iPhone is available for tests? | Aniki | Before story MBS-116 |
| 12 | **Closed 2026-11-13.** Opt-in (D9) and the exclusions (D9b: no search terms, no dial taps, no advertising identifier; events limited to the list of story MBS-142) are confirmed by Aniki | — | — |
| 13 | **Closed 2026-11-13.** Remote Config only withdraws; it never replaces a number or a text. Decided by Claude on Aniki's delegation (MBS-ADR-009) | — | — |
| 14 | **Closed 2026-11-13.** The withdrawal flags are fetched for every user, including those who declined data sending (D14, decided by Aniki). Still subject to the legal check of story MBS-144 | — | — |
| 15 | What does law n° 2024/017 require exactly (consent, formalities with the authority, sending data to Google abroad)? Only secondary sources were read | Aniki, with a lawyer or the authority | Story MBS-144, before launch |
| 16 | **Closed 2026-11-13.** Aniki does not want to start Android work on Windows; implementation starts with the MacBook | — | — |
| 17 | The eight offices whose contact details are still to find (Competitor Research §H: DPC, Croix-Rouge Littoral committee, fire corps in Douala, Littoral health delegation, Douala city council, IFRC Yaoundé cluster, a medical faculty reviewer, the data protection authority). **Deferred by Aniki, 2026-11-13**; covered by stories MBS-122, MBS-138 and MBS-139 and listed in the home note's tasks | Aniki | Those stories |
| 18 | **OCR-enabled features: which ones, v2?** Aniki is thinking about features that read text from a photo. **Approach decided by Aniki on 2026-11-13:** on-device text recognition (Google ML Kit on Android, Apple Vision on iOS) behind one shared interface, no VPS, photos never leave the phone ([[MBS-ADR-010 - On-device text recognition for OCR features\|MBS-ADR-010]]). **Still open: which features, and when; v2 candidate, not in version 1 scope.** Claude's analysis of 2026-11-13, not facts: *candidate features:* scan a chemical or pesticide product label to open the matching poisoning first-aid entry (a poisoning entry does not exist in version 1); scan a medicine box to show its leaflet warnings; capture a licence plate after a road accident to pre-fill a message to an emergency contact; capture a printed notice and read it aloud. *What each feature will bring:* a camera permission and new privacy lines; on Android, a Google Play services dependency or a larger APK; a spike on recognition quality first (ADR-010, Confirmation). No stories until Aniki picks the features | Aniki | Version 2 planning |

## Change log
| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-13 | First draft |
| 0.2 | 2026-11-13 | Planning session: goal, scope, FR-002 to FR-010, NFR-002 to NFR-008, constraints, success criteria, design brief (§6), content plan (§7), decisions taken for Aniki (D1 to D8), open questions updated |
| 0.3 | 2026-11-13 | After Aniki's decisions (Kotlin Multiplatform with Compose, Google Play first, Firebase). **NFR-002 rewritten**: it used to say the app collects nothing and makes no network request; it now limits what Firebase may send and requires consent. Added FR-011 (consent), FR-012 (remote withdrawal), NFR-009 (never waits on the network); NFR-008 extended. Decision list redone as D1 to D11 with who decided what. Design brief: consent switch on the first-launch screen and in Settings. Content plan: process (§7.4) and sourcing strategy (§7.5). Open questions 6 and 8 closed, 12 to 16 added. Then Aniki's second answers the same day: JSON without YAML or conversion (D11), opt-in confirmed (D9), free and Cameroon only at first confirmed (D2, D6b), Remote Config withdraw-only decided on his delegation (D10), no start on Windows (D12); open questions 13 and 16 closed, 5 and 12 narrowed |
| 0.4 | 2026-11-13 | Aniki's answers to the open questions: D1, D4, D5, D8, D9b confirmed; ADR-004, 005, 008 accepted; D14 (flags fetched for everyone) added; reviewer, office contacts and policy hosting deferred to the task list; open question 18 (OCR features, v2) added |
| 0.5 | 2026-11-13 | OCR approach decided: on-device (D15, MBS-ADR-010); open question 18 narrowed to the feature list and timing |
