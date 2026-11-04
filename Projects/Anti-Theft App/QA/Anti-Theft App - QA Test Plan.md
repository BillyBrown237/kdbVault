---
type: qa
project: "[[Anti-Theft App]]"
status: draft
created: 2026-10-29
tags: [anti-theft, qa]
---
# Anti-Theft App - QA Test Plan

Test cases from the PRD acceptance criteria, run on every phone in the device matrix ([[Anti-Theft App - Capture Prototype Plan]]) before each release.

## P1a test cases

| ID | Feature | Steps | Expected result |
| --- | --- | --- | --- |
| TC-01 | [[AT-D1\|D1]] | Threshold 2; lock phone; enter two wrong PINs | Exactly one event |
| TC-02 | [[AT-D1\|D1]] | Threshold 2; one wrong PIN, then correct PIN | No event |
| TC-03 | [[AT-E1\|E1]] | Trigger an event in normal indoor light, face 40 cm from screen | Up to 3 photos; face recognisable in at least one; no sound, flash or preview |
| TC-04 | [[AT-E1\|E1]] | Trigger an event with the camera blocked or busy | Event logged with metadata, marked "no photo" |
| TC-05 | [[AT-E2\|E2]] | Trigger an event with location off | Event sent without location, marked as such |
| TC-06 | [[AT-A2\|A2]] | Data off; trigger three events; data on | All three arrive within 5 minutes, in order |
| TC-07 | [[AT-A3\|A3]] | Trigger an event while online | Email within 60 s with photo, time, map link, attempt count |
| TC-08 | [[AT-A3\|A3]] | Trigger three events within 2 minutes | One grouped email |
| TC-09 | [[AT-T2\|T2]] | Reboot; trigger an event without opening the app | Event captured |
| TC-10 | [[AT-T1\|T1]] | Try to deactivate Device Admin | App PIN required |
| TC-11 | [[AT-A19\|A19]] | Reinstall; sign in with the same account | Event history restored |
| TC-12 | [[AT-T17\|T17]] | Skip a permission during onboarding | Not shown as "Armed"; health check shows the red item |
| TC-13 | [[AT-T4\|T4]] | Revoke "display over other apps" in system settings, then trigger an event | Health check shows the red item; fallback path used or event marked "no photo" |
| TC-15 | [[AT-D1\|D1]] | Enter 15 wrong PINs within 1 minute | A few events (at most one per 30 s), failure count rising in each |
| TC-14 | [[AT-E19\|E19]] | Upload an event, then check the app's storage | Full photos deleted; encrypted thumbnail in the log; full photos load from the server |

## Device results

| Test run | Device | Build | Passed | Failed | Notes |
| --- | --- | --- | --- | --- | --- |
| | | | | | |
