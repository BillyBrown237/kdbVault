---
type: adr
project: "[[Mboa Safe]]"
adr: "010"
status: accepted
date: 2026-11-13
deciders: [Aniki]
tags: [mboa-safe, adr]
---
# ADR-010 · On-device text recognition for OCR features

**Status:** accepted · **Date:** 2026-11-13 · **Deciders:** Aniki · [[Mboa Safe - Decision Log|Decision log]]

## Context and problem
Aniki is thinking about features that read text from a photo (OCR): for example scanning a product label to open the matching poisoning entry, or a medicine box to show its warnings. His first idea was to host an OCR model on his own VPS. The Brief's open question 18 lists the candidate features and the tensions with the current plan; the features themselves and their timing are not decided and are not in version 1. This ADR fixes only the *approach*, because it decides whether the app gets a backend and whether photos leave the phone, which is hard to undo later.

Facts read on 2026-11-13:
- **Google ML Kit Text Recognition v2 (Android):** recognises Latin, Chinese, Devanagari, Japanese and Korean scripts; the Android page offers a *bundled* library (the model "statically linked to your app at build time", "about 4 MB size increase per script per architecture") and an *unbundled* library whose model is "dynamically downloaded via Google Play Services" ("about 260 KB size increase per script architecture"); the Android page states API level 23 or above in its prerequisites. The page itself does not use the words "on-device" or "offline"; the ML Kit terms say that for on-device processing ML Kit "does not send that data and the resultant outputs to Google servers", but that its APIs send performance and usage metrics to Google and may contact Google for bug fixes and model updates, and that the developer must inform users of this where the law requires. Which Latin-script languages are covered was not read (the supported-languages page was not opened); French and English use the Latin script. Sources: [ML Kit text recognition v2, Android](https://developers.google.com/ml-kit/vision/text-recognition/v2/android), [overview](https://developers.google.com/ml-kit/vision/text-recognition/v2), [ML Kit terms](https://developers.google.com/ml-kit/terms)
- **Apple Vision (iOS):** "all of Vision's processing happens on the user's device"; it handles "both real-time and offline use cases"; two paths, fast and accurate; the supported languages depend on the path and the API revision and are listed by a method of the request; results are biased towards English unless languages are set, and language correction with custom words (for example medical terms) is available except for Chinese. Source: [Apple: Recognizing text in images](https://developer.apple.com/documentation/vision/recognizing-text-in-images.md). The minimum iOS version was not read on that page

## Decision drivers
- Aniki's decision of 2026-11-13: "let's go with the on device options"
- NFR-009: nothing in the app waits on the network; no backend of our own (basis of MBS-ADR-009)
- Privacy: a photo of a medicine box, a prescription or a vehicle is personal and possibly health data under law n° 2024/017; the DPIA stays simple only if photos never leave the phone
- Cost and operations for one developer: a VPS with a model to run, secure and pay for, against platform APIs at no cost
- Low-end Android phones: APK size and the presence of Google Play services
- Separation of concerns: the recognition engine sits behind one shared interface, like Firebase (MBS-ADR-005, MBS-ADR-008)

## Considered options
| Option | Pros | Cons |
| --- | --- | --- |
| On-device text recognition: Google ML Kit Text Recognition v2 on Android, Apple Vision on iOS, behind one shared interface with platform implementations | Photos never leave the phone; works offline and keeps NFR-009; no server to run or pay for; the platforms' own, maintained models; French and English are Latin script | Two platform implementations; on Android a Google Play services dependency (unbundled) or about 4 MB more per architecture (bundled); ML Kit sends usage metrics to Google; recognition quality on damaged or hand-written labels unknown until tried |
| OCR model hosted on Aniki's VPS (his first idea) | Full control of the model; one implementation for both platforms | A backend and a network dependency, contradicting NFR-009 and the "no backend" basis of MBS-ADR-009; photos of personal or health content sent to a server abroad or at home, with the DPIA, security and legal work that follows; a server to run, secure and pay for; useless without network, which is exactly when the app matters |
| Third-party cloud OCR API | No model to run | Same network and privacy problems, plus a vendor, a bill and terms to review |
| No OCR features | Simplest; nothing changes | Gives up features Aniki wants to explore |

## Decision
We choose **On-device text recognition: Google ML Kit Text Recognition v2 on Android, Apple Vision on iOS, behind one shared interface with platform implementations**. No VPS and no cloud OCR. Photos are processed in memory on the phone and are neither stored by the app nor sent anywhere.

**Decided by Aniki on 2026-11-13** (his words: "okay let's go with the on device options"), after Claude's analysis in the Brief's open question 18 proposed on-device recognition as the alternative to evaluate first. **Scope:** this ADR decides the approach only. Which OCR features are built, and when (version 2 is the candidate), remain open; no story exists yet. Bundled or unbundled ML Kit model is decided when the first OCR story is written, from the measurements of story MBS-116.

## Consequences
- Good: No backend, no server cost; NFR-009 and the "no backend" basis of MBS-ADR-009 hold
- Good: The privacy story stays small: images never leave the device
- Good: Vision supports custom words for language correction, useful for medicine and chemical names (not for Chinese, irrelevant here)
- Bad: A camera permission becomes necessary when the first OCR feature ships, with a new line in the privacy policy, in Google Play's Data safety form and in Apple's privacy details: images are processed on the device, not stored, not sent
- Bad: ML Kit sends usage metrics to Google even for on-device APIs, and may download model updates; this goes into the privacy policy and the DPIA when the feature is built
- Bad: On Android, either a dependency on Google Play services for the model download (first use needs the download, so "works from first launch" is not automatic: the app must handle the model being absent) or about 4 MB more per architecture with the bundled library (figure from the ML Kit page; the total APK impact is an estimate until measured)
- Bad: Phones without Google Play services cannot use the unbundled model: how many such phones are in use in Cameroon is unknown (open question)
- Bad: Two platform implementations and two sets of quirks to test; the shared interface must hide them

## Confirmation
When the first OCR feature is planned (version 2): a spike measures recognition quality on real labels and boxes bought locally, in both languages, on the reference low-end phone and on an iPhone, and measures the APK size of bundled against unbundled; the DPIA and the privacy policy are updated before the feature ships. Review this ADR if the spike shows on-device recognition cannot read the targeted labels.

## Links
- [[Mboa Safe - Brief#Open questions|Brief, open question 18]] (candidate features and tensions)
- [[MBS-ADR-005 - A content module and a UI module with feature packages|MBS-ADR-005]] · [[MBS-ADR-008 - Firebase behind our own interface, official SDKs per platform|MBS-ADR-008]] · [[MBS-ADR-009 - Remote Config to withdraw content, no other Firebase service|MBS-ADR-009]]
- [[Mboa Safe - Data Protection Impact Assessment]]
