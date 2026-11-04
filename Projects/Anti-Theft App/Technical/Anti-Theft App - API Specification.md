---
type: spec
project: "[[Anti-Theft App]]"
status: draft
created: 2026-10-29
tags: [anti-theft, api]
---
# Anti-Theft App - API Specification

Contract between the Android app, the .NET API and (from P2) the Next.js dashboard. Every app request carries a JWT (`Authorization: Bearer`) and an App Check token (`X-Firebase-AppCheck`). See [[Anti-Theft App - Technical Design]].

## P1a endpoints

| Method | Path | Purpose | Feature |
| --- | --- | --- | --- |
| POST | `/auth/google` | Exchange a Google ID token for the API JWT | [[AT-A19\|A19]] |
| POST | `/devices` | Register the phone to the account | [[AT-A19\|A19]] |
| POST | `/events` | Create an event (idempotent on the phone-generated id); returns the photo upload target | [[AT-A1\|A1]] |
| PUT | `/events/{id}/photo` | Upload the photo (or direct upload via signed URL) | [[AT-A1\|A1]] |
| GET | `/events` | List events (restore after reinstall, in-app log) | [[AT-E19\|E19]] |
| GET | `/events/{id}` | Event detail with a signed photo URL | [[AT-E19\|E19]] |
| DELETE | `/events/{id}` | Owner deletes an event | [[AT-E19\|E19]] |
| PUT | `/settings` | Alert email, threshold, language | [[AT-T18\|T18]] |

## OpenAPI (draft)

```yaml
openapi: 3.1.0
info:
  title: Anti-Theft App API
  version: 0.1.0
security:
  - bearerAuth: []
    appCheck: []
paths:
  /auth/google:
    post:
      summary: Exchange a Google ID token for an API JWT
      security:
        - appCheck: []
  /devices:
    post:
      summary: Register a device
  /events:
    get:
      summary: List events
    post:
      summary: Create an event (idempotent on id)
  /events/{id}:
    get:
      summary: Event detail
    delete:
      summary: Delete an event
  /events/{id}/photo:
    put:
      summary: Upload the event photo
  /settings:
    put:
      summary: Update settings
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
    appCheck:
      type: apiKey
      in: header
      name: X-Firebase-AppCheck
  schemas:
    Event:
      type: object
      required: [id, deviceId, timestamp, timeZone, failureCount, triggerType]
      properties:
        id: { type: string, format: uuid }
        deviceId: { type: string, format: uuid }
        timestamp: { type: string, format: date-time }
        timeZone: { type: string }
        failureCount: { type: integer }
        triggerType: { type: string }
        latitude: { type: number }
        longitude: { type: number }
        accuracyMeters: { type: number }
        batteryLevel: { type: integer }
        hasPhoto: { type: boolean }
```

## Error format

<!-- To define -->

## Versioning

<!-- To define -->

## P2 endpoints

<!-- Remote commands (R1, R2, R3, R4), dashboard (A9), Pro subscription (M2) -->
