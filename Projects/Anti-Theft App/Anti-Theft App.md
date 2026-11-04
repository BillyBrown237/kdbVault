---
type: project
status: planning
created: 2026-10-29
tags: [project, android, anti-theft, kotlin, dotnet, nextjs, firebase]
source: https://claude.ai/artifact/MqAMQXBgUD73KLrhTafSCE
---
# Anti-Theft App

Android app that photographs whoever fails to unlock your phone, and helps you recover it if it is stolen. 151 features, shipped one at a time from a Play Store launch in April 2027.

- Features, by phase and with status: [[Anti-Theft App - Backlog]] (live tables over one note per feature in `Features/`, e.g. [[AT-D1|D1]])
- Play policies and competitors: [[Anti-Theft App - Research]]
- Product requirements: [[Anti-Theft App - PRD]]

**Stack:** Android app in Kotlin + Jetpack Compose · backend in .NET (ASP.NET Core) · web dashboard in Next.js (from P2) · Firebase for app tooling (Crashlytics, App Check, Remote Config, Analytics). Details in [[Anti-Theft App - PRD#9. Technical approach]].

## Documents

| Area | Documents |
| --- | --- |
| Product | [[Anti-Theft App - PRD\|PRD]] · [[Anti-Theft App - Backlog\|Backlog]] · [[Anti-Theft App - Research\|Research]] |
| Decisions | [[Anti-Theft App - Decision Log\|Decision log]] (ADRs in `Decisions/`) |
| Technical | [[Anti-Theft App - Technical Design\|Technical design]] · [[Anti-Theft App - Capture Core Spec\|Capture core spec]] · [[Anti-Theft App - API Specification\|API specification]] · [[Anti-Theft App - Security and Threat Model\|Security and threat model]] · [[Anti-Theft App - Analytics Event Plan\|Analytics event plan]] · [[Anti-Theft App - Infrastructure and Operations\|Infrastructure and operations]] |
| Planning | [[Anti-Theft App - Capture Prototype Plan\|Capture prototype plan]] · [[Anti-Theft App - Capture Core Implementation Plan\|Capture core implementation plan]] · [[Anti-Theft App - Sprint Plan Jan-Apr 2027\|Sprint plan Jan–Apr 2027]] · [[Anti-Theft App - Release Checklist\|Release checklist]] |
| Design | [[Anti-Theft App - Screens and Copy Deck\|Screens and copy deck]] · [[Anti-Theft App - Web Dashboard Design\|Web dashboard design (P2)]] |
| QA | [[Anti-Theft App - QA Test Plan\|QA test plan]] |
| Launch | [[Anti-Theft App - Privacy Policy\|Privacy policy]] · [[Anti-Theft App - Terms of Service\|Terms of service]] · [[Anti-Theft App - Play Store Listing\|Play Store listing]] · [[Anti-Theft App - Help and FAQ\|Help and FAQ]] |
| Business | [[Anti-Theft App - Pricing and Business Model\|Pricing and business model]] |

## Release roadmap

```mermaid
flowchart LR
  P1a["P1a Launch<br/>Jan–Apr 2027"] -->|Live on Play| P1b["P1b Polish<br/>May–Jun 2027"]
  P1b -->|Stable on OEMs| P2["P2 Retention<br/>Jul–Dec 2027"]
  P2 -->|Pro covers costs| P3["P3 Stand out<br/>2028"]
  P3 -->|Business demand| P4["P4 Ecosystem<br/>2029–2030"]
  P4 -->|Core is mature| P5["P5 Moonshots<br/>2030+"]
```

Arrow labels are gates: the next phase starts only once that condition is met, not on a fixed date.

## Phase tags

| Tag | Meaning | Window | Features |
| --- | --- | --- | --- |
| P1a | Launch: the smallest version worth installing | Jan to Apr 2027 | 16 |
| P1b | Polish: first updates after launch | May to Jun 2027 | 7 |
| P2 | Retention: reasons to keep it and recommend it | Jul to Dec 2027 | 49 |
| P3 | Stand out: what competitors don't do well | 2028 | 41 |
| P4 | Ecosystem: family, business, other devices | 2029 to 2030 | 26 |
| P5 | Moonshots: research-heavy or policy-sensitive | 2030+ | 12 |

## Flags

- **Pro**: candidate for the paid tier.
- **Policy**: touches a sensitive Play Store policy (Device Admin, Accessibility, background location, stealth). Ship carefully, possibly in a separate build; each policy and its mitigation is in [[Anti-Theft App - Research]].
- **Local**: strong angle for Cameroon and Central/West Africa.

## Backlog columns

- **Effort**: S (days), M (1 to 2 weeks), L (a month or more, or new tech to learn).
- **Impact**: H, M, L on why someone installs or keeps the app.
- **Depends on**: features that must ship first (links); each feature note also lists what it unlocks. Never schedule a feature before its dependencies.
- **Status**: Planned, In progress, Shipped, Dropped. Set it in the backlog table or the feature note; add a `version` property when a feature ships, and the feature notes become your changelog.

## Shipping rules of thumb

1. Every release ships one headline feature plus small fixes, so each update has a story for the store listing.
2. Reliability features (survive battery killers, offline queue) always outrank new features.
3. Anything flagged Policy goes through a Play Console policy review before it reaches all users.
4. Re-rank the backlog every quarter using user reviews and crash data.

## Before January: prep work

November and December can remove most launch risk without a dev machine; none of these need code on the work PC.

- [ ] Install and use the top 5 competitors for two weeks (Lockwatch, Third Eye, Hammer Security, Prey, CrookCatcher); note every complaint in their Play reviews
- [ ] Pick a name, check Play Store and domain availability, reserve social handles
- [ ] Create the Google Play developer account (one-time fee) and verify identity early, since verification can take weeks
- [ ] Read Play policies: Device Admin, Accessibility API, background location, camera foreground service, stalkerware
- [ ] Learn Kotlin basics on the Kotlin Playground in a browser (or on your phone)
- [ ] Read Android docs: DeviceAdminReceiver, CameraX, foreground service types, WorkManager
- [x] Decide the stack: native Kotlin + Jetpack Compose
- [x] Decide the backend: .NET (ASP.NET Core)
- [ ] Choose photo storage (Azure Blob or S3-compatible) and hosting (managed or VPS)
- [ ] Sketch MVP screens on paper or in Figma: onboarding, permissions, health check, intruder log, settings
- [ ] Write the privacy policy and terms (anti-stalkerware clause, data retention, consent)
- [ ] List test phones: at least one Tecno or Infinix, one Samsung, one Android 14+
- [ ] Turn P1a rows of the backlog into a January–April sprint plan
