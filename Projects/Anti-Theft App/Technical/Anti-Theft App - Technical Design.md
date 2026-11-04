---
type: design
project: "[[Anti-Theft App]]"
status: draft
created: 2026-10-29
tags: [anti-theft, technical]
---
# Anti-Theft App - Technical Design

How P1a is built. Product requirements are in [[Anti-Theft App - PRD]]; decisions in [[Anti-Theft App - Decision Log]]; endpoints in [[Anti-Theft App - API Specification]].

## 1. Overview

- Android app: Kotlin + Jetpack Compose ([[AT-ADR-001 - Native Android app in Kotlin + Compose|ADR-001]])
- Backend: ASP.NET Core Web API, EF Core, PostgreSQL ([[AT-ADR-002 - .NET backend|ADR-002]])
- Minimum Android 8.1 (API 27) ([[AT-ADR-012 - Minimum Android 8.1|ADR-012]])
- Firebase for app tooling only ([[AT-ADR-004 - Firebase for app tooling only|ADR-004]])

## 2. Android app

### 2.1 Architecture

Single activity, MVVM, Hilt for dependency injection, Kotlin coroutines + Flow.

### 2.2 Module structure

<!-- To define: e.g. app, core, capture, data, upload, onboarding, settings -->

### 2.3 Capture pipeline

Full design: [[Anti-Theft App - Capture Core Spec]].

1. `DeviceAdminReceiver.onPasswordFailed` increments the failure counter; `onPasswordSucceeded` resets it ([[AT-D1|D1]]).
2. When the counter reaches the threshold (default 2), open a transparent, non-touchable activity over the lock screen (`setShowWhenLocked`, `setTurnScreenOn`). The "display over other apps" permission allows this launch from the background. Fallback: a full-screen intent notification that opens the same activity ([[AT-ADR-013 - Capture launch path|ADR-013]]).
3. CameraX attempts 3 silent front photos about 0.5 s apart ([[AT-E1|E1]], [[AT-ADR-014 - Two to three photos per event|ADR-014]]); if the camera is unavailable or the activity cannot open, continue without photos.
4. Fused Location Provider: one request, up to 5 s, falling back to the last known location, while the capture activity is visible, so only the foreground location permission is needed ([[AT-E2|E2]]).
5. Save the event (phone-generated UUID, [[AT-ADR-006 - Phone-generated event IDs|ADR-006]]) to Room and the photo as an encrypted file.
6. Enqueue a WorkManager upload job with exponential back-off ([[AT-A1|A1]], [[AT-A2|A2]]).

### 2.4 Local storage

- Room: event index (id, timestamp, time zone, failure count, trigger, photo path, location, battery, upload status).
- Photos: encrypted files until uploaded; after upload only an encrypted thumbnail stays ([[AT-ADR-015 - Thumbnail only after upload|ADR-015]]).

### 2.5 Encryption

<!-- To define: Android Keystore key, cipher, key rotation -->

### 2.6 Re-arming and reliability

- Boot receiver re-arms after restart ([[AT-T2|T2]]).
- Health check reads every permission and service state ([[AT-T4|T4]]).

### 2.7 Remote Config keys

<!-- To define: kill switches per feature, per-brand capture delay and resolution, minimum supported version -->

## 3. Backend

### 3.1 Project structure

<!-- To define -->

### 3.2 Data model (EF Core)

| Entity | Fields known so far |
| --- | --- |
| User | id, Google subject id, email, language, alert email, created |
| Device | id, user id, model, Android version, app version, registered |
| Event | id (from phone), device id, timestamp, time zone, failure count, trigger type, photo keys (2–3), latitude, longitude, accuracy, battery level, uploaded at |
| Settings | user id, capture threshold, alert email, language |

### 3.3 Authentication

```mermaid
sequenceDiagram
  participant App as Android app
  participant G as Google sign-in
  participant API as .NET API
  App->>G: Sign in
  G-->>App: Google ID token
  App->>API: POST /auth/google (ID token + App Check token)
  API->>API: Validate Google ID token and App Check token
  API-->>App: API JWT
  App->>API: Later calls with JWT + App Check token
```

### 3.4 Photo storage and access

Photos are private and served only through short-lived signed URLs. Storage service: see [[AT-ADR-010 - Photo storage|ADR-010]] (open).

### 3.5 Email alerts

Sent by the API through a transactional email provider; events within 2 minutes are grouped into one email ([[AT-A3|A3]]). Provider: to choose.

### 3.6 App Check verification

Every app request carries `X-Firebase-AppCheck`. The API verifies it against `https://firebaseappcheck.googleapis.com/v1/jwks`: RS256 signature, issuer and audience match the Firebase project, not expired.

## 4. Error handling and logging

<!-- To define -->

## 5. Open technical questions

- [ ] Photo storage ([[AT-ADR-010 - Photo storage|ADR-010]])
- [ ] Hosting ([[AT-ADR-011 - Hosting|ADR-011]])
- [ ] Email provider
- [x] Minimum Android version: 8.1 (API 27); RAM floor to validate in the prototype
