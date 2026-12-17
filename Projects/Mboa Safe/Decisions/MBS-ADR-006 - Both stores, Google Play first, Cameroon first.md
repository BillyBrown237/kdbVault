---
type: adr
project: "[[Mboa Safe]]"
adr: "006"
status: accepted
date: 2026-11-13
deciders: [Aniki]
tags: [mboa-safe, adr]
---
# ADR-006 · Both stores, Google Play first, Cameroon first

**Status:** accepted · **Date:** 2026-11-13 · **Deciders:** Aniki · [[Mboa Safe - Decision Log|Decision log]]

## Context and problem
Where is the app published, in which countries, with which developer accounts, at what cost, and in which order? Facts read on 2026-11-13 (sources in [[Mboa Safe - Competitor Research#F. Store accounts and tooling facts|Competitor Research §F]]): a Google Play developer account costs US$25 once; a personal account created after 2023-11-13 must run a closed test with at least 12 testers for 14 consecutive days before production; the Apple Developer Program costs $99 per year and individuals get no fee waiver.

**Aniki's situation, stated on 2026-11-13:** he has started a Google Play Console account but has not paid the registration fee yet. It is therefore treated as a new personal account, and the closed-test rule applies. He says the 12 testers are not a problem: friends will do it.

**Revision 2026-11-13:** Aniki confirmed "Google Play first". The ADR was accepted on that basis. In a second answer the same day he also confirmed that the app is free and published in Cameroon only at first; the table in the Decision section says who decided each part.

## Decision drivers
- Reach: most of the intended users are on Android; iOS is in scope
- Cost for a personal project with no income
- Trust: an emergency guide should come from the official stores, not from a file passed around
- The Mac and the Apple account arrive later than the Android work
- The content is specific to Cameroon; shown elsewhere, its numbers and advice could mislead
- Whether both stores accept a developer registered in Cameroon and his card is not confirmed (Competitor Research, open question 5)

## Considered options
| Option | Pros | Cons |
| --- | --- | --- |
| Google Play and App Store, free, Cameroon only at first, Google Play released first; personal accounts; the Apple fee is paid only when the iOS build is ready for TestFlight | Both platforms through trusted channels; costs start low (US$25) and the yearly Apple fee starts as late as possible; early feedback from the mandatory Android closed test | The 12-tester, 14-day rule delays the first Android release; $99 every year for as long as the iOS app stays published; diaspora and travellers cannot install it at first |
| Google Play only; iOS postponed indefinitely | Cheapest (US$25 once); least work | Drops a platform that is in scope |
| Both stores, all countries from the start | Diaspora and travellers can install before arriving | Cameroon-specific numbers and advice shown to users elsewhere; more listing work for no core benefit |
| Direct APK download from a website, no store | No fees, no review delay | Users must allow unknown sources; no automatic updates for corrections; low trust; no iOS |

## Decision
We choose **Google Play and App Store, free, Cameroon only at first, Google Play released first; personal accounts; the Apple fee is paid only when the iOS build is ready for TestFlight**.

Who decided what, all on 2026-11-13:

| Part of the decision | Status |
| --- | --- |
| Google Play is released first, the App Store follows | **Decided by Aniki** (his words: "google play first") |
| He pays the Google Play fee on his existing, unpaid account and recruits friends for the 12-tester closed test | **Stated by Aniki** |
| The app is free: no price, no ads, no in-app purchase | **Decided by Aniki** in his second answer (his words: "i want it free") |
| Cameroon is the only country at first; other countries are opened later | **Decided by Aniki** in his second answer (his words: "cameroon only at first") |
| The Apple fee is paid only when the iOS build is ready | Proposal by Claude, to confirm; a matter of timing, not of design |

## Consequences
- Good: Known, small costs: US$25 once, then $99 a year from the iOS launch
- Good: Corrections reach users through store updates
- Good: The closed test doubles as the first real-user feedback round; testers are available (Aniki's friends)
- Bad: The 14 consecutive days cannot be shortened; recruit the testers and pay the fee early (story [[MBS-132]])
- Bad: The iOS app costs money every year with no income
- Bad: Store review can question health-related apps and data collection; the disclaimer, sources and privacy declarations must be solid

## Confirmation
Stories [[MBS-132]], [[MBS-135]] and [[MBS-136]] deliver the accounts and releases. Before paying, Aniki confirms that each store accepts a developer in Cameroon and his payment card. Review the country list three months after the Android release.

## Links
- [[Mboa Safe - Competitor Research#F. Store accounts and tooling facts|Competitor Research §F]]
- [[Mboa Safe - Production Readiness Review]]
