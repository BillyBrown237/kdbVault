---
type: security
project: "[[Anti-Theft App]]"
status: draft
created: 2026-10-29
tags: [anti-theft, security]
---
# Anti-Theft App - Security and Threat Model

What attackers can try and how the app responds. Related: [[Anti-Theft App - Technical Design]] · [[Anti-Theft App - Research]].

## Assets

- Intruder photos and locations (sensitive personal data)
- The owner's account and API tokens
- The protection itself staying active on the phone

## Threats to the protection (thief or snooper)

| Threat | Mitigation | Feature |
| --- | --- | --- |
| Deactivates Device Admin or uninstalls the app | App PIN required to deactivate | [[AT-T1\|T1]] |
| Restarts the phone | Re-arms on boot | [[AT-T2\|T2]] |
| Battery manager kills the service | Brand-specific setup, health check, watchdog | [[AT-T3\|T3]], [[AT-T4\|T4]], [[AT-T6\|T6]] |
| Turns on airplane mode or turns off data | Events queued encrypted and sent when network returns | [[AT-A2\|A2]], [[AT-D11\|D11]], [[AT-D12\|D12]] |
| Powers the phone off | Capture before shutdown (P2) | [[AT-D6\|D6]] |
| Factory resets the phone | Evidence already uploaded; guide owner to Google FRP | [[AT-A1\|A1]], [[AT-T14\|T14]] |
| Removes the SIM | SIM change alert (P1b) | [[AT-D5\|D5]] |
| Revokes "display over other apps" in system settings | Health check turns red; fallback capture path | [[AT-T4\|T4]] |
| Opens app settings to disarm | App PIN on settings and arm/disarm | [[AT-T7\|T7]], [[AT-T18\|T18]] |

## Threats to the data

| Threat | Mitigation |
| --- | --- |
| Someone reads evidence on the phone | Encrypted at rest; intruder log behind the app PIN ([[AT-E14\|E14]], [[AT-E19\|E19]]) |
| Fake clients call the API | App Check token required on every request |
| Stolen API token | Short-lived JWT; HTTPS only |
| Photo URLs shared or guessed | Private storage; short-lived signed URLs only |
| Server breach | <!-- To define: encryption at rest, backups, access control --> |

## Misuse of the app (stalkerware risk)

- Always-visible icon and notification in the Play build ([[AT-ADR-007 - No stealth features in the Play Store build|ADR-007]]).
- Terms forbid installing on another person's phone.

## Open items

<!-- To define -->
