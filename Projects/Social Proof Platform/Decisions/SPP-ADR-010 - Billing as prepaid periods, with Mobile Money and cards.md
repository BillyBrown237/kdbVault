---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-010"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-010: Billing as prepaid periods, with Mobile Money and cards

**Status:** Accepted 2026-12-29 · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
M2 only, recorded now because it shapes the plan model. Mobile Money payments are confirmed by the customer on their phone each time.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. Prepaid months or years for Mobile Money, automatic renewal for cards | Honest about how Mobile Money works; covers both markets | Two renewal paths and reminder messages |
| B. Cards only | Simplest | Excludes the target customer |
| C. Mobile Money only | Local focus | Blocks customers elsewhere |

## Decision
**A.** Model a plan as 'paid until' a date, whatever the payment method. Trial Notch Pay and CinetPay in their test environments before choosing.

## Consequences
- Both are described as covering MTN and Orange in Cameroon at roughly 2.5 to 3.5% per transaction. That comes from a single third-party comparison and must be confirmed with each provider
- No automatic Mobile Money renewal was found on the Notch Pay page we read; ask them

## Sources
Read 2026-12-29.
- [Notch Pay Mobile Money](https://developer.notchpay.co/accept-payments/mobile-money)
- [Provider comparison](https://kolonell.com/en/blog/choosing-online-payment-gateway-central-africa-business-london-2026)
