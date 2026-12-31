---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-005"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-005: WhatsApp by share link first, API later

**Status:** Accepted 2026-12-29 · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
WhatsApp-first collection is a leading selling point, but the WhatsApp Business Platform needs business verification, approved templates and paid messages.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. Share link from the owner's own WhatsApp in M1, API in M3 | Works on day one; free; the message comes from someone the author knows | No automatic sending, reminders or inbound voice notes |
| B. WhatsApp API in M1 | The full experience | Delays the first version for something no user has confirmed |
| C. Email only | Simplest to automate | Misses how the target customer talks to people |

## Decision
**A.** Start Meta Business verification during M1 so it does not hold up M3.

## Consequences
- The first version cannot know whether a shared message was sent, only whether its link was opened
- Budget for M3: since 1 October 2026 replies inside the 24-hour window are charged after 1,000 free ones per phone number per month, and utility messages in that window are charged too

## Sources
Read 2026-12-29.
- [WhatsApp pricing](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
