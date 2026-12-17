---
type: glossary
project: "[[Mboa Safe]]"
status: draft
version: 0.4
owner: Aniki
created: 2026-11-13
updated: 2026-11-13
tags: [mboa-safe, glossary]
---
# Mboa Safe - Glossary

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Rule** | One meaning per term, used identically in documents, code and UI |

| Term | Meaning |
| --- | --- |
| About screen | The screen that shows the disclaimer, sources and credits, content version, content licence and contact address |
| AIMF | Association Internationale des Maires Francophones; publisher, with the Communauté Urbaine de Yaoundé, of the planning guide for communes read during research |
| Analytics event | One of the named usage events of story MBS-142 sent to Firebase Analytics when the user agreed; never a search term or a dial tap |
| Category | One of the three groups of guide entries: First aid, Disasters and accidents, Health |
| CCOUSP | Centre de Coordination des Opérations d'Urgences de Santé Publique, the Ministry of Public Health's emergency operations centre; its portal shows the toll-free number 1510 |
| Closed test | Google Play's test track limited to invited testers; required for some personal accounts before production |
| CNSP | Corps National des Sapeurs-Pompiers, Cameroon's national fire and rescue corps |
| Compose Multiplatform | JetBrains' UI framework that lets one Kotlin UI run on Android and iOS; used for every screen |
| Consent | The user's choice, made with the switch on the first-launch screen and changeable in Settings, to let the app send analytics events and crash reports |
| Content version | The identifier and date of the set of guide entries and emergency numbers inside a build, shown on the About screen |
| `content` module | The pure-Kotlin shared module holding the content model, loading, validation and search; no UI and no Firebase |
| Crashlytics | Firebase's crash-reporting service |
| CRC | Croix-Rouge camerounaise, the Cameroon Red Cross |
| Decision taken for Aniki, to confirm | A choice made during the planning session of 2026-11-13 without Aniki, recorded as D1 to D8 in the Brief or in a proposed ADR, and open until he confirms it |
| Dialer | The phone's own calling app; Mboa Safe hands it a number and never places a call itself |
| Disclaimer | The statement that the app does not replace the emergency services and is not medical advice; shown on the first-launch screen, on the About screen and in the store listings |
| Do not | The part of a guide entry that lists dangerous mistakes to avoid |
| DPC | Direction de la Protection Civile, the civil protection directorate of MINAT |
| DPIA | Data Protection Impact Assessment: the project's privacy analysis, required since the `personal_data` flag is true |
| Emergency number | A phone number of a public emergency service, kept in the emergency numbers list with its source and verification date |
| Emergency numbers list | The single data file of emergency numbers, shown on the emergency numbers screen and referenced by every guide entry |
| Emergency situation | A kind of emergency a user may face (for example a flood or a burn); each has one guide entry |
| Favourite | A guide entry the user has marked so that it appears first on Home; stored on the device only |
| Firebase | Google's app platform; Mboa Safe uses its Analytics, Crashlytics and (if ADR-009 is accepted) Remote Config services on the no-cost Spark plan |
| Firebase installation ID | An identifier Firebase creates for one installation of the app; personal data in the legal sense |
| Guide entry | The unit of content: one emergency situation with its title, when it applies, steps, do not, who to call, keywords, sources and last reviewed date |
| Home | The first screen after the disclaimer: emergency numbers button, search, favourites and the categories with their guide entries |
| IFRC | International Federation of Red Cross and Red Crescent Societies |
| Interface strings | The app's own labels and messages, as opposed to guide content; kept as string resources of the shared UI module, one set per language |
| Kotlin Multiplatform (KMP) | Kotlin technology for sharing code between Android and iOS; the project's stack |
| Last reviewed date | The date a guide entry or an emergency number was last checked against its sources or by the reviewer |
| M1 | The first milestone: version 1 published on both stores |
| MINAT | Ministère de l'Administration Territoriale |
| MINSANTE | Ministère de la Santé Publique |
| OCR, on-device text recognition | Reading text from a photo on the phone itself, with Google ML Kit Text Recognition on Android and Apple Vision on iOS; no image leaves the device. The approach decided for the version 2 OCR features (MBS-ADR-010) |
| Offline | With no network connection of any kind; tested with the device in airplane mode |
| Outreach log | The table in the Competitor Research where each contact with an office is recorded |
| Placeholder | Sample data used during development (a sample guide entry, an unconfirmed number row) that a release build must refuse |
| Reference low-end phone | The inexpensive Android phone chosen to measure start time and size (Brief open question 11) |
| Remote Config | The Firebase service used only to deliver withdrawal flags and an update notice |
| Reviewer | The qualified person (first-aid trainer or health professional) who checks the content before release |
| Shell | The thin platform-specific part of the app: one Activity on Android, the entry point and root view controller on iOS |
| Sign-off record | The dated record, kept in the repository, of who reviewed which version of a guide entry |
| Source | A named, linked reference with the date it was read, backing a fact, a guide entry or an emergency number |
| Source register | The websites table of the Competitor Research (section G), with what was read, when, and under which reuse terms |
| Step | One numbered action in a guide entry, written as one short sentence starting with a verb |
| `telemetry` module | The shared module that defines our own interface to analytics, crash reporting and remote flags; the only place that knows Firebase |
| TestFlight | Apple's service for distributing test builds of iOS apps |
| When it applies | The part of a guide entry that says how to recognise the situation |
| WHO | World Health Organization |
| Who to call | The part of a guide entry that names the service to call, by reference to the emergency numbers list |
| Withdrawal flag | A Remote Config value that hides a guide entry or an emergency number behind an "under review" notice; it never carries replacement content |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-13 | Scaffolded |
| 0.2 | 2026-11-13 | Planning session: all terms used by the documents |
| 0.3 | 2026-11-13 | After Aniki's decisions: Kotlin Multiplatform, Firebase, consent, content sourcing terms |
| 0.4 | 2026-11-13 | OCR / on-device text recognition |
