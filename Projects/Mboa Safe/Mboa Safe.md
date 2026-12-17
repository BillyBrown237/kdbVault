---
type: project
status: planning
project_key: MBS
adr_prefix: MBS-ADR
tier: S
language: en
standard_version: 1.0
personal_data: true
public_service: false
uptime_promise: false
public_api: false
owner: Aniki
created: 2026-11-13
updated: 2026-11-13
tags: [project, mboa-safe]
---
# Mboa Safe

An offline emergency guide app for people in Cameroon, on Android and iOS, modeled on Boreas (the Polish app built on Poland's official safety guide).

**Tier:** S · **Key:** MBS · **Language:** en · Documented per the [[Project Documentation Standard]].

## Document index
| Area | Document | Status |
| --- | --- | --- |
| Strategy | [[Mboa Safe - Competitor Research\|Competitor Research]] (apps, sources, websites, offices, Firebase facts) | Draft · v0.3 |
| Product | [[Mboa Safe - Brief\|Brief]] (requirements, design brief, content plan and sourcing strategy) | Draft · v0.5 |
| Product | [[Mboa Safe - Glossary\|Glossary]] | Draft · v0.4 |
| Security | [[Mboa Safe - Data Protection Impact Assessment\|Data Protection Impact Assessment]] | Draft · v0.2, legal check pending |
| Decisions | [[Mboa Safe - Decision Log\|Decision Log]] | 10 ADRs, all accepted |
| Decisions | [[MBS-ADR-001 - Kotlin Multiplatform with Compose Multiplatform as the tech stack\|MBS-ADR-001]] Kotlin Multiplatform with Compose Multiplatform as the tech stack | Accepted |
| Decisions | [[MBS-ADR-002 - One shared UI for both platforms\|MBS-ADR-002]] One shared UI for both platforms | Accepted |
| Decisions | [[MBS-ADR-003 - Guide content authored and bundled as JSON\|MBS-ADR-003]] Guide content authored and bundled as JSON | Accepted |
| Decisions | [[MBS-ADR-004 - French and English, one file per guide entry\|MBS-ADR-004]] French and English, one file per guide entry | Accepted |
| Decisions | [[MBS-ADR-005 - A content module and a UI module with feature packages\|MBS-ADR-005]] A content module and a UI module with feature packages | Accepted |
| Decisions | [[MBS-ADR-006 - Both stores, Google Play first, Cameroon first\|MBS-ADR-006]] Both stores, Google Play first, Cameroon first | Accepted |
| Decisions | [[MBS-ADR-007 - Firebase for analytics and crash reporting\|MBS-ADR-007]] Firebase for analytics and crash reporting | Accepted |
| Decisions | [[MBS-ADR-008 - Firebase behind our own interface, official SDKs per platform\|MBS-ADR-008]] Firebase behind our own interface, official SDKs per platform | Accepted |
| Decisions | [[MBS-ADR-009 - Remote Config to withdraw content, no other Firebase service\|MBS-ADR-009]] Remote Config to withdraw content, no other Firebase service | Accepted |
| Decisions | [[MBS-ADR-010 - On-device text recognition for OCR features\|MBS-ADR-010]] On-device text recognition for OCR features | Accepted |
| Delivery | [[Mboa Safe - Planning Prompt\|Planning Prompt]] | Draft · run on 2026-11-13 |
| Delivery | [[Mboa Safe - Backlog\|Backlog]] | 9 epics, 45 stories (MBS-101 to MBS-145), 147 points |
| Delivery | [[MBS-E01]] Project foundation on Android | Backlog · 4 stories |
| Delivery | [[MBS-E02]] Content pipeline | Backlog · 3 stories |
| Delivery | [[MBS-E03]] Guide experience | Backlog · 5 stories |
| Delivery | [[MBS-E04]] Languages and accessibility | Backlog · 4 stories |
| Delivery | [[MBS-E05]] Trust and privacy | Backlog · 4 stories |
| Delivery | [[MBS-E06]] Version 1 content | Backlog · 10 stories |
| Delivery | [[MBS-E07]] iOS | Backlog · 5 stories |
| Delivery | [[MBS-E08]] Store launch | Backlog · 5 stories |
| Delivery | [[MBS-E09]] Firebase and privacy | Backlog · 5 stories |
| Launch | [[Mboa Safe - Production Readiness Review\|Production Readiness Review]] | Draft · v0.4 |

## Tasks
- [x] Write the Brief from what is known; put unknowns in Open questions
- [x] Run the [[Mboa Safe - Planning Prompt|Planning Prompt]] in a new Claude session (everything except code)
- [x] Record the first decisions as ADRs
- [x] Create epics and stories for the first milestone
- [x] Decide the stack (Kotlin Multiplatform with Compose), the store order (Google Play first), free, Cameroon only at first, Firebase with opt-in, JSON content (all decided on 2026-11-13)
- [x] Run the validator: `python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "Mboa Safe"`
- [x] Confirm the remaining decisions (D1, D4, D5, D8, D9b, D14) and accept ADR-004, 005 and 008 (done 2026-11-13: all 9 ADRs accepted)
- [ ] Deferred on 2026-11-13, to do:
    - [ ] Find the content reviewer (first-aid trainer, doctor or firefighter): ask in [[MBS-122]], [[MBS-138]], [[MBS-139]]; needed before [[MBS-127]]
    - [ ] Find the contact details of the eight offices marked "to find" in [[Mboa Safe - Competitor Research#H. Offices and organisations to approach|Competitor Research §H]] (DPC, Croix-Rouge Littoral, fire corps Douala, Littoral health delegation, Douala city council, IFRC Yaoundé, a medical faculty, the data protection authority); logged through the same three stories
    - [ ] Choose where the privacy policy page is hosted ([[MBS-134]], [[Mboa Safe - Production Readiness Review|Production Readiness Review]] §4)
    - [ ] Decide OCR features (v2): the approach is on-device recognition (MBS-ADR-010, decided); which features and when: [[Mboa Safe - Brief#Open questions|Brief]] open question 18; not in version 1
- [ ] Answer the open questions in the [[Mboa Safe - Brief#Open questions|Brief]], the [[Mboa Safe - Competitor Research#Open questions|Competitor Research]] and the [[Mboa Safe - Data Protection Impact Assessment#Open questions|DPIA]]
- [ ] Search Google Play and the App Store from my phone for similar local apps, and install the IFRC First Aid app to see what it offers in Cameroon
- [ ] No-code work that can start now, on Windows:
    - [ ] [[MBS-122]] write to the DPC and the Croix-Rouge camerounaise, and find a reviewer
    - [ ] [[MBS-138]] ask the fire corps in Douala; [[MBS-139]] ask the public health offices
    - [ ] [[MBS-121]] confirm the emergency numbers
    - [ ] [[MBS-137]] read the references and fill the source register
    - [ ] [[MBS-144]] privacy law check
    - [ ] Pay the Google Play registration fee (US$25) on the existing account and list at least 12 friends as testers, with the Google account each will use ([[MBS-132]])
- [ ] Start implementing when the MacBook arrives (checklist below). Decided on 2026-11-13: no Android work on Windows before that, although the stack would allow it

## Day one with the MacBook
Implementation starts here, by Aniki's decision. The stack is Kotlin Multiplatform with Compose Multiplatform (MBS-ADR-001). Install the current stable version of each tool and write the versions in the README; none is fixed here. Tool requirements below come from the JetBrains quickstart (read 2026-11-13, [[Mboa Safe - Competitor Research#I. Firebase and Kotlin Multiplatform facts|Competitor Research §I]]).

**Accounts to create or check**
- [ ] A Git hosting account and a private repository for the app (first time code exists)
- [ ] Google Play developer account: fee paid and identity and device verified, if not already done ([[MBS-132]])
- [ ] A Google account for the Firebase console; the Firebase project itself is created in story [[MBS-140]], on the no-cost Spark plan, with no billing account
- [ ] Apple Account with two-factor authentication. Do **not** pay the Apple Developer Program yet ($99 per year): that is story [[MBS-131]], when an iOS build is ready
- [ ] Confirm that both stores accept a developer in Cameroon and my payment card (Competitor Research, open question 5)

**Tools to install**
- [ ] Xcode from the Mac App Store; open it once so it finishes its setup, and add an iOS simulator
- [ ] Android Studio or IntelliJ IDEA (JetBrains Toolbox is the suggested installer) with the Kotlin Multiplatform plugin
- [ ] The Android SDK and one emulator; my Android phone in developer mode
- [ ] A JDK as required by the project template, and Git
- [ ] Nothing for Firebase yet: its SDKs come with stories MBS-140 and MBS-145

**First three stories, in order**
- [ ] [[MBS-101]] Project builds and runs on Android
- [ ] [[MBS-102]] Module structure, explicit API mode, static analysis and CI (MBS-ADR-005 accepted)
- [ ] [[MBS-103]] App shell and navigation

Then [[MBS-128]] (Mac setup and first iOS build) can run at any time after MBS-101, since the Mac is there; doing it early shows iOS problems early. The rest of the iOS group ([[MBS-E07]]) follows the Android screens.
