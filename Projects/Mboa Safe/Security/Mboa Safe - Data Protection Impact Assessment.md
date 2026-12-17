---
type: dpia
project: "[[Mboa Safe]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-13
updated: 2026-11-13
tags: [mboa-safe, dpia]
---
# Mboa Safe - Data Protection Impact Assessment

| | |
| --- | --- |
| **Status** | Draft; legal review needed before launch |
| **Owner** | Aniki (controller) |
| **Frameworks** | Cameroon: law n° 2024/017 of 23 December 2024 on the protection of personal data (text not read yet; story [[MBS-144]]). GDPR as design baseline |
| **Upstream** | [[Mboa Safe - Brief\|Brief]] (NFR-002, FR-011) · [[MBS-ADR-007 - Firebase for analytics and crash reporting\|MBS-ADR-007]] · [[MBS-ADR-009 - Remote Config to withdraw content, no other Firebase service\|MBS-ADR-009]] |
| **Downstream** | [[Mboa Safe - Production Readiness Review\|Production Readiness Review]] |

> Engineering assessment, not legal advice.

## 1. Processing overview
Mboa Safe is an offline emergency guide with no account. It asks the user for nothing about themselves. Since Aniki's decision of 2026-11-13 it includes three Firebase services, which send technical data from the phone to Google:

- **Firebase Analytics** and **Firebase Crashlytics**: only after the user turned on the switch on the first-launch screen (opt-in, decided by Aniki), and until they turn it off in Settings
- **Firebase Remote Config**: fetches the withdrawal flags for every user, including those who declined analytics and crash reporting (decided by Aniki on 2026-11-13, Brief D14), subject to the legal check of story MBS-144

Aniki is the controller; Google is the processor (Firebase privacy page, read 2026-11-13). Sources for what the SDKs process: [[Mboa Safe - Competitor Research#I. Firebase and Kotlin Multiplatform facts|Competitor Research §I]].

**What the law is reported to require** (secondary sources read on 2026-11-13, not the law's text): it applies to data of people established, residing or in transit in Cameroon; the compliance deadline was 23 June 2026; consent must be explicit, free, informed, specific, revocable and obtained before collection; sending data abroad is regulated and is reported to need an equivalent level of protection and prior authorisation from the authority; the Autorité de Protection des Données à Caractère Personnel is to be organised by a separate text. Each of these points is to verify in story [[MBS-144]].

## 2. Data subjects
| Subject | Relationship |
| --- | --- |
| Users of the app | People in Cameroon who installed Mboa Safe; possibly in distress when they use it |
| Testers of the closed test | Aniki's friends; Google Play holds their Google account as testers. The app treats them like any user |
| Content reviewer and credited people | Named on the About screen only with their agreement |

## 3. Data inventory
| Data | Subject | Purpose | Lawful basis | Retention | Stored where | Access |
| --- | --- | --- | --- | --- | --- | --- |
| Crash reports: stack trace, app state, device model, OS version, Crashlytics installation UUID, Firebase installation ID | Users who agreed | Find and fix crashes | Consent (opt-in) | 90 days (Firebase privacy page) | Google (Crashlytics), outside Cameroon | Aniki, in the Firebase console |
| Analytics events of story MBS-142 (app opened, guide entry opened with its identifier, language, search used without its terms, favourite set), with an app-instance identifier and device and app information | Users who agreed | Know which entries and language are used, to steer content work | Consent (opt-in) | To set in the Analytics console at the shortest option offered; not confirmed from a page read | Google (Analytics), outside Cameroon | Aniki, in the Firebase console |
| Firebase installation ID; country, language, time zone, platform and OS version, app identifiers (sent when Remote Config fetches) | All users | Withdraw a wrong guide entry or number | Not consent: to determine in story MBS-144 (the app's safety purpose; the privacy policy informs the user) | Until the installation is deleted, then removed within 180 days (Firebase privacy page) | Google (Remote Config), outside Cameroon | Aniki, in the Firebase console |
| IP address of the phone, visible to Google's servers during any of these requests | Same users | Technical transport | Same as the request it belongs to | Not stated for these services on the pages read | Google | Not exposed to Aniki |
| Language choice, disclaimer acknowledgement, consent choice, favourites | All users | Make the app work | Not sent anywhere | Until the app is uninstalled | On the device only | The user |

**Never collected:** name, phone number, email, contacts, location, photos, advertising identifier, search terms, any text typed by the user, the fact that a dial button was tapped. The exclusion of search terms, dial taps and the advertising identifier is a proposal still to confirm by Aniki (Brief D9b).

## 4. Recipients and processors
| Party | Data | Purpose | Transfer notes |
| --- | --- | --- | --- |
| Google (Firebase Crashlytics, Remote Config) | Rows 1 and 3 of the inventory | Processor for crash reporting and remote flags | Global services: data may be processed in any Google facility. Governed by the Firebase Data Processing and Security Terms. Whether Cameroon's law requires an authorisation for this transfer is question 1 |
| Google (Google Analytics for Firebase) | Row 2 | Processor for usage measurement | Under Google Analytics' own terms; same transfer question |
| Google Play and Apple | Install and crash statistics they collect themselves from users who opted in at system level | Store operation | Outside this app's control; mentioned in the privacy policy |
| Nobody else | — | — | No advertising network, no data sale, no other third party |

## 5. Risks to individuals
| Risk | Likelihood | Severity | Mitigation | Residual |
| --- | --- | --- | --- | --- |
| Usage data reveals that a device's owner faced a specific emergency (for example opened "Not breathing") | Medium | Medium | Opt-in only; no dial taps; no search terms; identifiers are per installation, not a name or number; no advertising identifier | Low to medium: a guide-entry view is still sent for consenting users |
| Data is sent before the user has chosen | Low | Medium | Collection disabled by default in the build configuration; verified with a network monitor (story MBS-119) | Low |
| A person in distress agrees without reading | Medium | Low | The switch is off by default and the app works fully without it; plain wording; changeable in Settings | Low |
| Transfer of data to Google outside Cameroon without a required formality | Unknown | Medium (legal) | Story MBS-144 before launch; if a formality cannot be met, Analytics and Crashlytics are disabled for the release | To determine |
| A crash report contains personal content | Low | Low | The app holds no personal content and logs no free text | Low |
| Remote flags fetched for users who declined analytics (decided) | Certain | Low | An installation ID and basic device settings only; stated plainly in the privacy policy and on the first-launch screen; lawfulness checked in MBS-144 | Low, pending the legal check |
| A reviewer is named without agreement | Low | Low | Credits only with written agreement (story MBS-127) | Low |

## 6. Data subject rights

| Right | How |
| --- | --- |
| Access and portability | The privacy policy gives a contact address. Data is tied to an installation identifier, not to a name: the user sends that identifier from the app (a way to display it is to add if the legal check requires it) and Aniki looks it up in the Firebase console |
| Erasure | Turning the switch off stops collection at once. Uninstalling the app ends all sending. Deletion of data already at Google: by request to the contact address, carried out through the Firebase and Analytics consoles; crash data expires after 90 days |
| Withdrawal of consent | The switch in Settings, at any time, effective immediately |
| Information | The first-launch screen, the About screen and the privacy policy, in French and English |

## 7. Conclusion
The processing is small and of low risk by design: no account, no identity data, opt-in, a short event list. It is not yet cleared for launch, because the law's own text has not been read. **Launch conditions:** story [[MBS-144]] done; the privacy policy published; the store declarations matching this inventory; the network check of story MBS-119 passed.

### Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Does law n° 2024/017 require a declaration to, or an authorisation from, the data protection authority for this processing and for sending the data to Google abroad? Is the authority operating, and how is it contacted? | Aniki, with a lawyer or the authority | Story MBS-144, before launch |
| 2 | **Closed 2026-11-13.** Remote Config fetches the flags for every user (decided by Aniki). Remaining: the lawful basis for it, inside question 1 | — | — |
| 3 | **Closed 2026-11-13.** The exclusions (no search terms, no dial taps, no advertising identifier) are confirmed by Aniki | — | — |
| 4 | What exactly does Firebase Analytics collect by default on Android, and which retention setting is the shortest? The pages read did not state it | Aniki | Story MBS-140 |
| 5 | Is an opt-in switch on the first-launch screen "explicit" consent in the law's sense, or is a separate step needed? | Aniki, with a lawyer | Story MBS-141 |

## 8. Review log

| Date | Change |
| --- | --- |
| 2026-11-13 | First draft, written after Aniki's decision to use Firebase and his confirmation of opt-in; legal points from secondary sources only |
| 2026-11-13 | Aniki's decisions: flags fetched for every user (D14); exclusions confirmed (D9b) |
