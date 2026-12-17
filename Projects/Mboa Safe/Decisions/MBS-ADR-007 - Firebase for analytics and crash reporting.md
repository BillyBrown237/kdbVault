---
type: adr
project: "[[Mboa Safe]]"
adr: "007"
status: accepted
date: 2026-11-13
deciders: [Aniki]
tags: [mboa-safe, adr]
---
# ADR-007 · Firebase for analytics and crash reporting

**Status:** accepted · **Date:** 2026-11-13 · **Deciders:** Aniki · [[Mboa Safe - Decision Log|Decision log]]

## Context and problem
Does the app include analytics and crash reporting, and with what? A developer who cannot see crashes cannot fix them, and one who cannot see usage does not know which guide entries matter. Against that: people open this app in distress, and the app otherwise needs no network at all.

**Revision 2026-11-13:** the first version of this ADR proposed no analytics and no crash-reporting SDK. **That proposal was replaced by Aniki's decision on 2026-11-13:** "firebase for analytics, crash and any more firebase service that will help us". The ADR was still `proposed`, so it was rewritten in place and its file renamed. Which further Firebase services earn their place is MBS-ADR-009; how Firebase is called from Kotlin Multiplatform is MBS-ADR-008.

## Decision drivers
- Aniki's decision: Firebase for analytics and crash reporting
- A crash on a guide screen is serious and must be discoverable quickly, with a readable stack trace
- Knowing which guide entries are opened, and in which language, guides the content work
- Cost: none on Firebase's no-cost Spark plan for Analytics and for Crashlytics on mobile apps (Firebase pricing page, read 2026-11-13)
- Privacy and law: these SDKs send identifiers and device data to Google; Cameroon's law n° 2024/017 on personal data applies (see the DPIA)
- The guide must work with Firebase unreachable and must never wait for it (NFR-001, NFR-009)

## Considered options
| Option | Pros | Cons |
| --- | --- | --- |
| Firebase Analytics and Firebase Crashlytics, off until the user agrees, with a switch in Settings | Aniki's choice; no cost on the Spark plan; detailed crash reports; usage by entry and language; one vendor for both | The app now makes network requests and sends identifiers and device data to Google; privacy policy, store declarations and a DPIA become substantial; no official Kotlin Multiplatform SDK; opt-in means data from only part of the users |
| Same, but on by default with an opt-out | More data | Collects before the user has chosen; reliable summaries of the 2024 law say consent must come before collection (DPIA §1); harder to defend for an app opened in distress |
| No analytics and no crash SDK; store dashboards only (the earlier proposal) | Nothing leaves the phone; simplest declarations | Rejected by Aniki; partial and delayed crash data; no usage insight |
| Another vendor (for example Sentry for crashes, a self-hosted analytics) | Could reduce the data sent to Google | More vendors or a server to run; not what Aniki asked for |

## Decision
We choose **Firebase Analytics and Firebase Crashlytics, off until the user agrees, with a switch in Settings**.

Who decided what, all on 2026-11-13:

| Part of the decision | Status |
| --- | --- |
| Firebase Analytics and Firebase Crashlytics are used | **Decided by Aniki** (his words: "firebase for analytics, crash") |
| Both are off until the user agrees (opt-in), through one clearly worded switch on the first-launch screen, off by default, and can be turned off again in Settings | **Decided by Aniki** in his second answer (his words: "i opt in for analytics and crash reporting") |
| No advertising identifier is collected and ad personalisation signals are off | Proposal by Claude, **to confirm** |
| Search terms and any free text are never logged; tapping a dial button is not logged, so that Google never receives "this device called for help"; events are limited to the short list of story [[MBS-142]] | Proposal by Claude, **to confirm** (Brief D9b) |

## Consequences
- Good: Crashes are visible within hours, with device model and OS version
- Good: Content decisions can rest on which entries are actually read
- Good: No cost at this scale
- Bad: NFR-002 changes from "nothing leaves the phone" to "only declared, consented, non-identifying technical data leaves the phone"; the project's `personal_data` flag is now true and a DPIA exists
- Bad: Google Play's Data safety form and Apple's privacy details must declare the collection; the privacy policy has real content
- Bad: Data is processed on Google's infrastructure outside Cameroon; the 2024 law is reported to regulate transfers abroad, which needs a legal check before launch (story [[MBS-144]])
- Bad: With opt-in, figures cover only consenting users and must be read as a sample

## Confirmation
Story [[MBS-140]] proves a test crash and a test event arrive from Android only after consent; story [[MBS-145]] does the same on iOS with a readable Kotlin stack trace; story [[MBS-119]] checks with a network monitor that nothing is sent before consent or after opting out, and that only Google's Firebase endpoints are contacted. Review after three months on Google Play: is the data used for decisions? If not, reduce it.

## Links
- [[Mboa Safe - Data Protection Impact Assessment]]
- [[MBS-ADR-008 - Firebase behind our own interface, official SDKs per platform|MBS-ADR-008]] · [[MBS-ADR-009 - Remote Config to withdraw content, no other Firebase service|MBS-ADR-009]]
- [[Mboa Safe - Competitor Research#I. Firebase and Kotlin Multiplatform facts|Competitor Research §I]]
