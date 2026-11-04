---
type: prd
project: "[[Anti-Theft App]]"
status: draft
version: 0.5
created: 2026-10-29
tags: [anti-theft, prd]
---
# Anti-Theft App - PRD

**Product:** Anti-Theft App (working name) · **Platform:** Android (Kotlin) · **Backend:** .NET · **Web:** Next.js · **Owner:** Aniki · **Version:** 0.5 draft · **Target launch:** April 2027 (P1a)

Related: [[Anti-Theft App]] · [[Anti-Theft App - Backlog]] · [[Anti-Theft App - Research]]

---

## 1. Summary

An Android app that silently photographs anyone who fails to unlock your phone, records where and when it happened, and gets that evidence off the phone before a thief can switch it off or wipe it. The first release does exactly that, reliably, on the low- and mid-range phones common in Cameroon. Later releases add recovery tools (remote alarm, lock, locate), protection for Mobile Money apps, and family and business plans.

## 2. Problem

- **Theft is common and fast.** A phone snatched in a market or taxi is usually switched off or reset within minutes. Built-in tools (Google Find My Device, Theft Detection Lock) help with locating and locking, but they don't tell you *who* took it.
- **Snooping is a daily worry.** People want to know if a partner, colleague or relative tried to get into their phone while they were away.
- **Mobile Money raises the stakes.** An unlocked phone gives access to MoMo / Orange Money balances, so a stolen or borrowed phone is a financial risk, not just a lost device.
- **Existing intruder-photo apps are unreliable on popular local brands.** Aggressive battery managers on Tecno, Infinix, Itel and Xiaomi phones kill background services, so captures silently fail.

## 3. Goals and non-goals

### Goals (P1a launch)

1. Capture a clear photo of the person on every failed unlock above a user-set threshold.
2. Get photo + location + time off the device and into the owner's hands within a minute when there is network, and as soon as network returns when there isn't.
3. Work reliably on the top local Android brands, including after a reboot.
4. Be fully usable in French and English.
5. Pass Google Play review on the first or second submission.

### Non-goals (P1a)

- No iOS protection (iOS does not allow it; an iOS viewer app comes later: [[AT-X4|X4]]).
- No remote commands, web dashboard or tracking trail (P2).
- No face recognition, app lock or Mobile Money protection (P2/P3).
- No stealth or hidden-icon mode in the Play Store build.
- No paid tier at launch; everything in P1a is free.

## 4. Users

| Persona | Situation | What they need from P1a |
| --- | --- | --- |
| **The cautious owner** | Mid-range Android, lives and commutes in Douala/Yaoundé, fears snatch theft | Evidence (face, place, time) for police or for recognising the thief |
| **The suspicious partner / colleague case** | Leaves the phone on a desk or at home | To know if someone tried their PIN, with a photo |
| **The Mobile Money user** | Keeps savings and payments on MoMo / Orange Money | Early warning that someone tried to get in (full MoMo protection arrives in [[AT-L3\|L3]]) |
| **The less technical relative** | Has an Itel or Tecno, little storage, patchy data | A setup that just works, in French, without draining battery or data |

Primary market: Cameroon, then Central and West Africa (French- and English-speaking). Device floor: Android 8.1+ (API 27, [[AT-ADR-012 - Minimum Android 8.1|ADR-012]]), 2 GB RAM (to validate in the prototype).

## 5. Success metrics

Proposed targets, to confirm against beta data before launch.

| Metric | Proposed target | How measured |
| --- | --- | --- |
| Capture success rate | ≥ 95% of failed-unlock events produce a usable photo on the test-device matrix | Self-test ([[AT-T5\|T5]]) + beta telemetry |
| Time to owner (online) | ≤ 60 s from capture to email | Upload and email timestamps |
| Evidence delivered after reconnection | 100% of queued events uploaded within 5 min of network returning | Queue telemetry ([[AT-A2\|A2]]) |
| Survives reboot | 100% of devices re-armed after restart | Health check ([[AT-T4\|T4]]) |
| Crash-free users | ≥ 99.5% | Crashlytics ([[AT-T15\|T15]]) |
| Setup completion | ≥ 70% of installs finish onboarding with all checks green | Funnel analytics |
| Battery impact | Not listed among top battery users in normal use | Manual checks on test devices |
| Play rating | ≥ 4.3 after 3 months | Play Console |

## 6. Scope: P1a launch requirements

Each requirement links to its feature note. "Must" = launch blocker.

### 6.1 Detection — [[AT-D1|D1]] Failed PIN/pattern/password (Must)

- Detects every failed PIN, pattern or password entry on the lock screen.
- User sets the threshold: capture after 1, 2, 3, 4 or 5 consecutive failures (default 2).
- A successful unlock resets the counter.
- After the first capture, further failures trigger a new capture at most once every 30 s; each event records the running failure count.
- No event is ever lost: if photos or location fail, the event is saved with the reason (camera unavailable, capture blocked, no location, low storage).
- Works with the screen locked and the app closed or swiped away.
- Requires Device Admin activation with only the "watch login attempts" policy for this feature.

**Acceptance:** with threshold 2, entering two wrong PINs on a locked phone produces exactly one event; a correct PIN after one failure produces none.

### 6.2 Capture — [[AT-E1|E1]] Silent front-camera photo (Must)

- Attempts 3 front-camera photos about 0.5 s apart, without shutter sound, flash, preview or visible notification change ([[AT-ADR-014 - Two to three photos per event|ADR-014]]; a light version of [[AT-E4|E4]]).
- Works over the lock screen without the user unlocking: a transparent capture screen opens over the lock screen, allowed by the "display over other apps" permission; a full-screen notification is the fallback ([[AT-ADR-013 - Capture launch path|ADR-013]]).
- Photo saved at a size that keeps a face recognisable (target ≤ 300 KB, to tune).
- If the camera is busy or blocked, or the capture screen cannot open, the event is still logged with metadata and marked "no photo".

**Acceptance:** on every device in the test matrix, a failed-unlock event in normal indoor light produces up to 3 photos, at least one showing a recognisable face 40 cm from the screen.

### 6.3 Context — [[AT-E2|E2]] GPS + timestamp (Must)

- Each event records date/time with time zone and the best location available within 5 s while the capture screen is open (GPS, else network), falling back to the last known location, with its accuracy and age.
- If no location is available, the event is sent without it and says so.
- Location is read while the capture screen is visible, so P1a needs only the foreground location permission (no background location).

### 6.4 Delivery — [[AT-A1|A1]] Upload, [[AT-A2|A2]] Offline queue, [[AT-A3|A3]] Email alert (Must)

- Events upload immediately to the owner's private cloud storage.
- Without network, events queue on the device (encrypted) and retry with back-off; nothing is lost if the phone reboots.
- The owner receives an email per event: photo, time, map link, attempt count. Emails are sent server-side (not from the phone).
- Burst protection: several events within 2 minutes are grouped into one email.

**Acceptance:** with mobile data off, three events captured, then data on: all three arrive within 5 minutes, in order.

### 6.5 Languages — [[AT-A17|A17]] French and English (Must)

- All app text, permission explanations and alert emails in French and English; follows the phone's language, switchable in settings.

### 6.6 Staying alive — [[AT-T1|T1]], [[AT-T2|T2]], [[AT-T3|T3]], [[AT-T4|T4]], [[AT-T15|T15]] (Must)

- **Uninstall protection (T1):** deactivating Device Admin asks for the app PIN.
- **Auto-start (T2):** re-arms after reboot without the user opening the app.
- **Battery guide (T3):** brand-specific screens for Tecno, Infinix, Itel, Xiaomi and Samsung that take the user to the exact setting to allow background running.
- **Health check (T4):** one screen showing green/red for Device Admin, camera, location, display over other apps, notifications, battery exemption, auto-start, network and last successful upload. Red items link to the fix.
- **Crash monitoring (T15):** crash and non-fatal error reporting from day one.

### 6.7 Account — [[AT-A19|A19]] Account and sign-in (Must)

- Google sign-in; evidence is stored in a space only that account can read.
- After a reinstall or on a new phone, signing in with the same account restores the event history.
- Required before the first upload ([[AT-A1|A1]] depends on it).

### 6.8 On-device evidence — [[AT-E19|E19]] In-app intruder log (Must)

- List of events, newest first: thumbnail, date/time, attempt count, upload status (uploaded / queued / failed).
- Detail view: full photo, map, all metadata; owner can delete an event.
- Opening the log requires the app PIN. This is the only way to view events in the app until the web dashboard ([[AT-A9|A9]]) arrives in P2.

### 6.9 Setup — [[AT-T17|T17]] Onboarding and permissions flow (Must)

- Follows the flow in 7.1: language, sign-in, explanation, Device Admin, camera, location, brand-specific battery setup ([[AT-T3|T3]]), app PIN and threshold, self-test.
- Each permission screen explains in plain words why it is needed and what is recorded.
- The app shows "Armed" only when every health check ([[AT-T4|T4]]) is green. Tutorial videos ([[AT-M12|M12]]) add to this in P1b.

### 6.10 Control — [[AT-T18|T18]] Arm / disarm and settings (Must)

- Master switch to arm or disarm protection (PIN-protected).
- Settings: capture threshold ([[AT-D1|D1]]), alert email address ([[AT-A3|A3]]), language ([[AT-A17|A17]]).
- Every change to these settings requires the app PIN.

Full design of the capture core: [[Anti-Theft App - Capture Core Spec]].

## 7. Key user flows

### 7.1 First-time setup

```mermaid
flowchart TD
  A[Install from Play Store] --> B[Choose language]
  B --> C[Sign in with Google]
  C --> D[Explain what the app does and what it records]
  D --> E[Activate Device Admin]
  E --> F[Allow camera, location and display over other apps]
  F --> G[Brand-specific battery setup]
  G --> H[Set app PIN and capture threshold]
  H --> I[Run self-test]
  I --> J{All checks green?}
  J -- yes --> K[Armed]
  J -- no --> L[Health check: fix red items] --> I
```

### 7.2 Intruder event

```mermaid
flowchart TD
  A[Wrong PIN on lock screen] --> B{Failures >= threshold?}
  B -- no --> A
  B -- yes --> C[Capture screen over lock screen: 2-3 silent photos]
  C --> D[Read location + time]
  D --> E[Save encrypted event on device]
  E --> F{Network?}
  F -- yes --> G[Upload to owner's cloud space]
  F -- no --> H[Queue and retry] --> F
  G --> I[Server sends email to owner]
  G --> J[Event marked uploaded in intruder log]
```

## 8. Non-functional requirements

- **Reliability:** reliability work outranks new features in every release (see shipping rules in [[Anti-Theft App]]).
- **Performance:** runs on 2 GB RAM devices; the idle service uses no camera or location; the app installs under 20 MB (target).
- **Battery and data:** no polling; location only on events; photos compressed for 2G/3G.
- **Security:** evidence encrypted at rest on the device; transport over TLS; cloud storage readable only by the owner's account; app PIN required for settings and uninstall.
- **Privacy:** only data needed for an event is collected; no contacts, messages or browsing data; default retention 90 days, owner can delete any event; Play Data safety form matches exactly what is collected.
- **On-device evidence:** after upload, full photos are deleted; only an encrypted thumbnail stays for the intruder log ([[AT-ADR-015 - Thumbnail only after upload|ADR-015]]).
- **Accessibility:** readable at large system font sizes; all controls labelled for TalkBack.
- **Localisation:** French and English at launch; strings externalised for later languages ([[AT-M13|M13]]).

## 9. Technical approach

**Decided (2026-10-29):** native Android app in Kotlin + Jetpack Compose · backend in .NET (ASP.NET Core Web API) · web dashboard in Next.js from P2 ([[AT-A9|A9]]) · Firebase for app tooling (Crashlytics, App Check, Remote Config, Analytics, Performance).

**Why native for the app:** every launch-critical piece (lock-screen failure detection, silent capture over the lock screen, boot re-arming, background upload) is Android platform code. A cross-platform UI layer would add a bridge in front of the riskiest parts and save little, since P1a has about six screens.

### Architecture

```mermaid
flowchart LR
  subgraph Phone["Android app (Kotlin + Compose)"]
    DA[DeviceAdminReceiver] --> CAP[Capture activity over lock screen + CameraX]
    CAP --> LOC[Fused location]
    LOC --> DB[(Room + encrypted files)]
    DB --> WM[WorkManager upload queue]
  end
  WM -- HTTPS + JWT + App Check token --> API
  Phone -.-> FB["Firebase: Crashlytics, Analytics, Performance, Remote Config"]
  subgraph Server[".NET backend"]
    API[ASP.NET Core Web API] --> PG[(PostgreSQL via EF Core)]
    API --> BLOB[(Object storage: photos)]
    API --> MAIL[Email provider]
  end
  WEB["Next.js dashboard (P2)"] -- HTTPS + JWT --> API
  API -. P2: remote commands .-> FCM[Firebase Cloud Messaging] -.-> Phone
```

### Stack

| Area | Choice | Status |
| --- | --- | --- |
| Android language / UI | Kotlin + Jetpack Compose, Material 3 | Decided |
| Minimum Android | 8.1 (API 27) | Decided |
| Android architecture | Single activity, MVVM, Hilt for DI, Kotlin coroutines + Flow | Proposed |
| Failed-unlock detection | `DeviceAdminReceiver.onPasswordFailed` / `onPasswordSucceeded` | Verify on target SDK |
| Capture | 3 CameraX shots in a transparent activity over the lock screen, launched via "display over other apps"; full-screen intent fallback ([[AT-ADR-013 - Capture launch path\|ADR-013]]) | Decided, prototype first |
| Local storage | Room for the event index; photos as encrypted files | Proposed |
| Background work | WorkManager (upload queue with back-off), boot receiver for re-arming | Proposed |
| Location | Fused Location Provider, one request per event | Proposed |
| Backend | .NET (ASP.NET Core Web API), EF Core | Decided |
| Database | PostgreSQL | Proposed |
| Photo storage | Object storage (Azure Blob or an S3-compatible service); photos served only through short-lived signed URLs | Open |
| Authentication | Google sign-in on the phone; the API validates the Google ID token and issues its own JWT | Proposed |
| Email | Transactional email provider called from the API, with per-event grouping | Provider open |
| Push (P2) | Firebase Cloud Messaging via the .NET Firebase Admin SDK, for remote commands | Later |
| App tooling | Firebase no-cost services (next table) | Decided |
| Web dashboard (P2) | Next.js (React) | Decided |
| Hosting | To choose: managed (Azure App Service) or a VPS with Docker | Open |

### Firebase services (no-cost tier)

The backend stays .NET; Firebase is used only for app-side tooling that is free at any scale, plus FCM later. One Firebase project, Spark (free) plan until P2.

| Service | What it does for us | Phase | Backlog |
| --- | --- | --- | --- |
| **Crashlytics** | Crash and non-fatal error reports, grouped by device model and Android version, so OEM-specific failures show up fast | P1a | [[AT-T15\|T15]] |
| **App Check** (Play Integrity) | The app attaches an App Check token to every call; the .NET API verifies it, so only the genuine app from the Play Store can upload or read events | P1a | [[AT-A1\|A1]], [[AT-A19\|A19]] |
| **Remote Config** | Change settings without a release: kill switch per feature, per-brand capture tuning (delay, resolution), minimum supported version, staged rollouts | P1a | [[AT-E1\|E1]], [[AT-T3\|T3]] |
| **Analytics** | Onboarding funnel (which setup step people drop at), event counts, retention; feeds the "setup completion" metric | P1a | [[AT-T17\|T17]], [[AT-M14\|M14]] |
| **Performance Monitoring** | Upload duration and app start time on real devices; feeds the "time to owner" metric | P1a | [[AT-A1\|A1]] |
| **App Distribution** | Send internal and beta builds to testers' phones before Play closed testing | Feb–Mar 2027 | — |
| **Test Lab** | Automated runs on real and virtual devices in Google's lab (free quota: about 5 physical and 10 virtual tests a day); good for install, onboarding and crash checks, not for lock-screen capture | P1a | [[AT-T4\|T4]] |
| **Cloud Messaging (FCM)** | Wake the phone for remote commands and push alerts to a second device | P2 | [[AT-R1\|R1]], [[AT-R2\|R2]], [[AT-A4\|A4]] |
| **A/B Testing** | Compare onboarding variants and Pro pricing/paywall versions (works with Remote Config) | P2 | [[AT-M2\|M2]] |
| **In-App Messaging** | Nudge users whose health check has gone red, announce new features | P2 (optional) | [[AT-T4\|T4]] |

**Not used:** Firebase Authentication, Firestore, Cloud Storage, Cloud Functions and Hosting, because the .NET API, PostgreSQL and object storage cover those roles.

### API surface for P1a

| Endpoint | Purpose |
| --- | --- |
| `POST /auth/google` | Exchange a Google ID token for the app's JWT ([[AT-A19\|A19]]) |
| `POST /devices` | Register the phone to the account |
| `POST /events` | Create an event with metadata; returns an upload target for the photo ([[AT-A1\|A1]]) |
| `PUT /events/{id}/photo` | Upload the photo (or direct upload to storage via a signed URL) |
| `GET /events` · `GET /events/{id}` | Restore history after reinstall; feeds the in-app log ([[AT-E19\|E19]]) |
| `DELETE /events/{id}` | Owner deletes an event |
| `PUT /settings` | Alert email, threshold, language ([[AT-T18\|T18]]) |

Uploads are idempotent: the phone generates each event id, so a retried upload never creates a duplicate.

Every request from the app carries an `X-Firebase-AppCheck` header. The .NET API verifies it against the App Check public keys (`https://firebaseappcheck.googleapis.com/v1/jwks`): RS256 signature, issuer and audience match the Firebase project, not expired. Requests without a valid token are rejected.

**Event data (per capture):** event id (generated on the phone), device id, timestamp + time zone, failure count, trigger type, photo reference, latitude/longitude/accuracy (optional), battery level, upload status.

**Biggest technical risk:** capturing a photo from the lock screen with the app in the background on Android 14+ and on OEM-modified systems. Prototype this in the first two weeks of January before building anything else.

## 10. Policy, privacy and legal

- Every sensitive permission and its mitigation is tracked in [[Anti-Theft App - Research]] (Device Admin, camera foreground service, background location, stalkerware rules, Data safety).
- The app is for protecting **your own** phone. Terms forbid installing it on someone else's device; the app is always visible (icon and notification) in the Play build.
- A privacy policy and terms (FR/EN) are published before the first Play submission.
- Firebase Analytics, Crashlytics and Performance Monitoring collect device and usage data: list them in the privacy policy and the Play Data safety form, and turn off Analytics ad personalisation.
- Photographing people without consent is regulated differently by country; the onboarding states clearly that the app takes photos of whoever fails to unlock.

## 11. Release plan

| Phase | Window | Theme | Gate to next phase |
| --- | --- | --- | --- |
| P1a | Jan to Apr 2027 | Launch: capture and deliver evidence | Live on Play |
| P1b | May to Jun 2027 | Polish: SIM alert, self-test, vault, onboarding videos, feedback | Stable on top OEMs |
| P2 | Jul to Dec 2027 | Retention: dashboard, remote alarm/lock/locate, SMS, app lock, MoMo shield, Pro tier | Pro covers costs |
| P3 | 2028 | Stand out: owner face recognition, snatch detection, Mobile Money payments | Business demand |
| P4 | 2029 to 2030 | Ecosystem: family, fleet, IMEI registry, Wear OS | Core is mature |
| P5 | 2030+ | Moonshots | — |

**P1a milestones (proposed):** capture prototype by end of January · internal build on the test-device matrix by end of February · closed beta (20 to 50 users) in March via Firebase App Distribution, then Play closed testing · Play submission early April.

## 12. Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Lock-screen capture blocked on newer Android or some OEMs | Core feature fails | Prototype first; event still logged without photo; per-device compatibility list; per-brand tuning and kill switches via Remote Config |
| Play rejects Device Admin or permission use | Launch delayed | Read policies in November; minimal permissions; clear in-app disclosures |
| OEM battery managers kill the service | Silent failures, bad reviews | Brand guides ([[AT-T3\|T3]]), health check, watchdog ([[AT-T6\|T6]]) early in P2 |
| Users skip setup steps | App appears to work but doesn't | Onboarding blocks "Armed" until checks are green; self-test |
| Perceived as spyware | Store removal, trust loss | Always visible, owner-only use in terms, no stealth in Play build |
| Cloud and email costs grow before revenue | Unsustainable | Compression, retention limits, Pro tier in P2 |
| Solo developer bandwidth | Slips | One headline feature per release; quarterly re-ranking |

## 13. Open questions

- [ ] Product name
- [x] Native Kotlin vs. Capacitor UI + native plugin → native Kotlin + Compose
- [x] Firebase vs. own backend → .NET (ASP.NET Core)
- [ ] Photo storage: Azure Blob or S3-compatible
- [ ] Hosting: managed (Azure App Service) or VPS with Docker
- [x] Minimum Android version → 8.1 (API 27); RAM floor 2 GB to validate in the prototype
- [ ] Email provider and monthly sending limits
- [ ] Should the app PIN be separate from the phone PIN (proposed: yes)?
- [x] Default threshold → 2 failed attempts (adjustable 1–5)
- [x] Add the four missing P1a features to the backlog (A19, E19, T17, T18)

## 14. Changelog

- 0.5 (2026-10-29): capture-core decisions: Android 8.1+, 2–3 photos per event, threshold 2, lock-screen activity via "display over other apps" with full-screen notification fallback, thumbnail-only after upload (ADR-012 to ADR-015).
- 0.4 (2026-10-29): web dashboard moved to Next.js; Firebase no-cost services added (Crashlytics, App Check, Remote Config, Analytics, Performance, App Distribution, Test Lab; FCM, A/B Testing, In-App Messaging in P2).
- 0.3 (2026-10-29): stack decided (Kotlin + Compose app, .NET backend, Angular dashboard); architecture, stack table and P1a API surface in section 9.
- 0.2 (2026-10-29): added requirements 6.7 to 6.10 (account, intruder log, onboarding, settings) now in the backlog.
- 0.1 (2026-10-29): first draft.
