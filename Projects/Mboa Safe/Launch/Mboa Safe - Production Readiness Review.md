---
type: checklist
project: "[[Mboa Safe]]"
status: draft
version: 0.4
owner: Aniki
created: 2026-11-13
updated: 2026-11-13
tags: [mboa-safe, checklist]
---
# Mboa Safe - Production Readiness Review

| | |
| --- | --- |
| **Purpose** | Confirm a release is safe to open: operable, observable, recoverable, defended |
| **How** | Copy per launch, check items with evidence; unmet items need an accepted-risk line |
| **Upstream** | [[Mboa Safe - Brief\|Brief]] · [[Mboa Safe - Decision Log\|Decision Log]] |
| **Scope** | One pass for Google Play (story [[MBS-135]]) and one for the App Store (story [[MBS-136]]). Console field names and required sizes change: read them in each console on the day; none is fixed here |

## 1. Design and decisions
- [ ] The Brief is approved and every decision in its §1 table is decided or confirmed by Aniki
- [ ] No ADR the release depends on is still proposed (MBS-ADR-001 to MBS-ADR-009)
- [ ] The released screens match the design brief ([[Mboa Safe - Brief#6. Design brief|Brief §6]])

## 2. Reliability and operations
- [ ] The airplane-mode test script passed on a real device for this platform ([[MBS-120]] Android, [[MBS-130]] iOS)
- [ ] The same script passed with Google's Firebase endpoints blocked: nothing waits, nothing fails (NFR-009)
- [ ] A forced test crash from this release build reached Crashlytics with a readable stack trace ([[MBS-140]] Android, [[MBS-145]] iOS)
- [ ] The remote withdrawal flag was tested on this build, and the console change procedure is written ([[MBS-143]])
- [ ] The accessibility pass is done for this platform ([[MBS-115]] Android, [[MBS-130]] iOS)
- [ ] Cold start and download size were measured on the reference low-end phone ([[MBS-116]])
- [ ] Rollback is understood: a bad release is fixed by a new release; the previous build is kept so it can be resubmitted
- [ ] Not applicable at tier S with no server of our own: alerts, runbooks, SLOs

## 3. Data
- [ ] Content validation passes; no sample entry and no placeholder number is in the release build
- [ ] Every emergency number is confirmed from an official Cameroonian source and tested from a phone ([[MBS-121]])
- [ ] Every guide entry has named sources, a last reviewed date and the reviewer's approval ([[MBS-127]])
- [ ] The content version and date shown on the About screen match this release
- [ ] Not applicable: backups, retention and deletion (on the device the app stores only the language choice, the disclaimer acknowledgement, the consent choice and favourites; what Firebase holds and for how long is in the DPIA)

## 4. Security and privacy
- [ ] The [[Mboa Safe - Data Protection Impact Assessment|DPIA]] is reviewed and the legal check of [[MBS-144]] is done; its open questions are closed or accepted as risks below
- [ ] With consent off, a release build sends no analytics event and no crash report; with consent on, only the declared events; never a search term, a dial tap or an advertising identifier ([[MBS-119]])
- [ ] The consent switch is off by default on a fresh install and works from Settings ([[MBS-141]])
- [ ] The dependency list contains no advertising SDK and no analytics or crash library other than the agreed Firebase ones
- [ ] **Privacy policy** in French and English, published at a stable address and linked in both consoles and on the About screen ([[MBS-134]]). It must contain: who is responsible and how to contact them; the three Firebase services and what each receives; why; that analytics and crash data are sent only after agreement and how to withdraw it; that the withdrawal flags are fetched for every user, with an installation identifier and basic device settings, even without that agreement (Brief D14); how long Google keeps the data; that the data is processed by Google outside Cameroon; the user's rights and how to exercise them; that there is no advertising and no account
- [ ] **Google Play, Data safety form**: declares the data types collected through Firebase (app activity or interactions, crash logs and diagnostics, device or other identifiers; the exact categories are chosen in the console from Firebase's disclosure page), purposes "analytics" and "app functionality", collection optional where the opt-in applies, data encrypted in transit, no data sold, no advertising. Answers match the DPIA inventory
- [ ] **App Store, App Privacy details**: declares the same collection (usage data, diagnostics, identifiers) as not linked to the user's identity where that is accurate, and not used for tracking
- [ ] **App Tracking Transparency position:** the app does not use the advertising identifier and does not combine its data with other companies' data for advertising, so no tracking prompt is planned. Re-read Apple's current rules at submission and record the date here
- [ ] No secrets in the repository; signing keys and store credentials are stored outside it and backed up. Firebase configuration files are treated as the platform documentation says at that time
- [ ] The Firebase project is on the Spark plan with no billing account, and only Aniki has access to its console
- [ ] Not required at tier S with these flags: threat model

## 5. Product and support
- [ ] Milestone M1 exit criteria met: the success criteria of [[Mboa Safe - Brief#5. Success criteria|Brief §5]]
- [ ] Contact address published in the app (About) and in both listings, in French and English

### 5.1 Listing texts (both stores, French and English)

- [ ] App name; the name was searched in both stores and against trade marks (Brief open question 7)
- [ ] Short description and full description, saying plainly: offline emergency guide for Cameroon; what it covers; that it is free, has no ads, and sends usage and crash data only if the user agrees
- [ ] **Disclaimer in the description:** the app does not replace the emergency services and is not medical advice; in an emergency, call first when you can
- [ ] No claim of endorsement by any authority, the Red Cross or the WHO unless one was given in writing; sources are credited as sources
- [ ] Category chosen in each console (candidates: Medical, or Health and Fitness; decide when filling the form)
- [ ] Support contact and privacy policy link filled in

### 5.2 Graphics

- [ ] App icon that imitates no state emblem, Red Cross or Red Crescent sign, or emergency-service logo
- [ ] Phone screenshots in French and in English of Home, a guide entry and the emergency numbers screen, in the sizes each console asks for
- [ ] Google Play feature graphic
- [ ] Screenshots show real, reviewed content and confirmed numbers only

### 5.3 Declarations and questionnaires

- [ ] Content rating questionnaire answered in each console (it contains first-aid and injury descriptions; no violence for entertainment, no user-generated content); rating recorded
- [ ] Target audience and age declarations: adults and the general public; not directed at children
- [ ] Any health or medical-app declaration the console asks for is answered truthfully: information and guidance only, no diagnosis, no connection to a medical device
- [ ] Advertising: declared as none; the app contains no advertising identifier
- [ ] Countries: Cameroon only (MBS-ADR-006); price: free
- [ ] App Store: export compliance question answered; review notes explain the sources of the content, the reviewer, and the disclaimer
- [ ] Google Play: registration fee paid, identity and device verified, closed test with at least 12 testers for 14 consecutive days completed, production access granted ([[MBS-132]])

## Sign-off
| Release | Date | Accepted risks | Decision |
| --- | --- | --- | --- |
| 1.0 Google Play | | | Go / No-go |
| 1.0 App Store | | | Go / No-go |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-13 | Scaffolded |
| 0.2 | 2026-11-13 | Planning session: checklist adapted to an offline app on two stores |
| 0.3 | 2026-11-13 | After Aniki's decisions: Firebase checks, privacy policy contents, Data safety form, App Privacy details, tracking position, Google Play account steps |
| 0.4 | 2026-11-13 | Privacy policy must state that withdrawal flags are fetched for every user (D14) |
