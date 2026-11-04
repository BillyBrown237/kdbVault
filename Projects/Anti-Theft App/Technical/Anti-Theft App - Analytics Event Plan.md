---
type: analytics
project: "[[Anti-Theft App]]"
status: draft
created: 2026-10-29
tags: [anti-theft, analytics]
---
# Anti-Theft App - Analytics Event Plan

Firebase Analytics events, named once and used consistently. Metrics they feed are in [[Anti-Theft App - PRD]] section 5.

## Onboarding funnel (feeds "setup completion")

Steps from the PRD setup flow ([[AT-T17|T17]]):

| Step | Event name | Parameters |
| --- | --- | --- |
| Language chosen | | |
| Signed in | | |
| Explanation viewed | | |
| Device Admin activated | | |
| Camera and location allowed | | |
| Display over other apps allowed | | |
| Battery setup done | | |
| App PIN and threshold set | | |
| Self-test passed | | |
| Armed | | |

## Product events

| Event | Event name | Parameters |
| --- | --- | --- |
| Intruder event captured | | |
| Event uploaded | | |
| Health check turned red | | |

## Privacy rules

- No photos, locations or personal data in analytics events.
- Ad personalisation off.
