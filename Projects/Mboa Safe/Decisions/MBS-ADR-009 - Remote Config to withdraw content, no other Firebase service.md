---
type: adr
project: "[[Mboa Safe]]"
adr: "009"
status: accepted
date: 2026-11-13
deciders: [Aniki]
tags: [mboa-safe, adr]
---
# ADR-009 · Remote Config to withdraw content, no other Firebase service

**Status:** accepted · **Date:** 2026-11-13 · **Deciders:** Aniki · [[Mboa Safe - Decision Log|Decision log]]

## Context and problem
Aniki asked for Firebase for analytics and crash reporting "and any more firebase service that will help us". Which other Firebase services earn a place in an offline guide with no account and no backend? Every added service adds SDK weight, network traffic, data sent to Google and lines in the privacy declarations. One constraint is not negotiable: every guide screen works fully offline with Firebase unreachable, and the app never waits on the network (NFR-001, NFR-009).

Costs are from the Firebase pricing page, data from the Firebase privacy page and the Play data disclosure page, all read on 2026-11-13 ([[Mboa Safe - Competitor Research#I. Firebase and Kotlin Multiplatform facts|Competitor Research §I]]).

| Service | What it would give this app | Cost on the no-cost Spark plan | Privacy impact | Verdict |
| --- | --- | --- | --- | --- |
| Remote Config | A way to withdraw a guide entry or an emergency number that proves wrong (hide it or mark it "under review"), and to show a notice that a content update is available, without waiting for a store release | No cost; fetch requests capped at 100,000 per day per project | Firebase installation ID; the SDK also sends country, language, time zone, platform and OS version, app identifiers | **Yes, limited to withdrawal and a notice** |
| Cloud Messaging | Push alerts (for example a flood warning) | No cost | Firebase installation ID; a notification permission prompt | **No for version 1.** Alerts are out of scope: there is no authoritative alert feed to relay, and a wrong alert is worse than none. Revisit only with an official partner |
| App Distribution | Sending early builds to friends before the Play closed test | No cost | Testers' names, email addresses and device identifiers | **Not adopted.** Google Play's own test tracks are needed anyway for the 12-tester rule, and TestFlight on iOS. Use only if a build must reach testers before the Play account is ready |
| Performance Monitoring | App start time and screen rendering figures from real devices | No cost | Firebase installation IDs and IP addresses | **No.** The app makes no network calls of its own to measure; start time is measured in story MBS-116; adds IP address collection for little gain |
| Cloud Firestore | Content updates delivered from a database | No-cost quota: 1 GiB stored, 50,000 document reads per day, 20,000 writes per day | Installation data plus a new network path | **No.** It would deliver guidance that skipped the reviewed release path, add a large SDK, and cap daily reads; contradicts MBS-ADR-003 |
| Cloud Storage | Content or image files delivered remotely | Not available on the Spark plan (requires the paid Blaze plan) | — | **No.** Same reasons as Firestore, plus a billing account |
| App Check | Protects backend resources from abuse | No cost, with quotas | Attestation data | **No.** There is no backend to protect |
| In-App Messaging | Banners and pop-ups driven from the console | No cost | Installation ID, usage of messages | **No.** Contradicts the "no pop-up, no surprise" rule of the design brief; the content-update notice is covered by a Remote Config flag |
| A/B Testing | Experiments on wording or layout | No cost (part of Remote Config) | Analytics data | **No.** Not for safety guidance in version 1 |

## Decision drivers
- Offline first: nothing may block or change the guide when the network is absent (NFR-001, NFR-009)
- A wrong emergency number or a dangerous step must be stoppable faster than a store release allows
- Remote changes bypass store review and our own release checklist: a console mistake reaches every phone
- Each service adds data sent to Google and declaration work (NFR-002)
- One developer: every service is something to configure, monitor and keep updated

## Considered options
| Option | Pros | Cons |
| --- | --- | --- |
| Remote Config for withdrawal flags and an update notice only; no other additional service | A fast "stop" button for wrong content; the worst a console mistake can do is hide correct content, never show wrong content; small SDK; no new kind of data beyond the installation ID and basic device settings | A hidden entry leaves a gap until the next release; flags reach a phone only when it is online, and apply from the next launch |
| Remote Config that can also replace emergency numbers and guidance text | Corrections reach users in hours | An unreviewed path for safety content; a typo in the console becomes a wrong number on every phone; values are readable by anyone inspecting the app, and must be validated in the app |
| No additional Firebase service | Simplest; least data | A wrong number stays visible until users install an update |
| Adopt everything that is free (Messaging, Performance, In-App Messaging, App Distribution) | Maximum tooling | Scope creep; more data and prompts; contradicts the design brief and the out-of-scope list |

## Decision
We choose **Remote Config for withdrawal flags and an update notice only; no other additional service**.

**Decided by Claude on Aniki's delegation, 2026-11-13.** Asked whether Remote Config should only withdraw content or also replace numbers, Aniki answered: "i don't know, make your decision." The decision is withdraw-only, because a flag that can only hide content can never put wrong content on a phone, while a remote value that replaces a number is an unreviewed path for the most dangerous kind of mistake. Aniki can reverse it with a new ADR.

Rules:
- Default values are compiled into the app and mean "everything shown"
- Flags are fetched in the background, cached, and applied at the next launch; the app never waits for a fetch
- A withdrawn entry or number is replaced by a short "under review, call the emergency services" notice, never silently removed
- Replacement text and numbers ship only in an app release ([[MBS-ADR-003 - Guide content authored and bundled as JSON|MBS-ADR-003]])
- No other Firebase service from the table above is added without a new ADR

**Still open, a proposal to confirm:** whether the flags are also fetched for users who declined analytics and crash reporting. A safety switch that only works for consenting users is weaker, while fetching for everyone sends an installation ID to Google without that consent. Proposal: fetch for everyone and say so plainly in the privacy policy, subject to the legal check of story [[MBS-144]] (Brief open question 14).

## Consequences
- Good: A wrong number can be taken off screens within a day for phones that come online
- Good: No remote path for new, unreviewed guidance
- Good: Only one additional service to declare
- Bad: Withdrawal leaves a gap until the corrected release
- Bad: One more console where a mistake matters; changes there follow a two-step check (story [[MBS-143]])
- Bad: Phones that stay offline never receive a flag; the content date on the About screen remains the only signal there

## Confirmation

**Confirmation of 2026-11-13 (status unchanged, decision unchanged):** the open point left in the decision is settled by Aniki: the withdrawal flags are fetched for every user, including those who declined analytics and crash reporting. It is stated in the privacy policy and remains subject to the legal check of story [[MBS-144]] (Brief D14).

Story [[MBS-143]] proves: with the network off and no cache the full guide shows; with a flag set, the entry shows the "under review" notice from the next launch; the app start time is the same with Firebase blocked. Review after the first real use of a flag.

## Links
- [[MBS-ADR-003 - Guide content authored and bundled as JSON|MBS-ADR-003]] · [[MBS-ADR-007 - Firebase for analytics and crash reporting|MBS-ADR-007]]
- [[Mboa Safe - Competitor Research#I. Firebase and Kotlin Multiplatform facts|Competitor Research §I]]
