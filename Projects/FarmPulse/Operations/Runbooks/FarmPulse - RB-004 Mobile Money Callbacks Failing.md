---
type: runbook
project: "[[FarmPulse]]"
id: RB-004
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, runbook]
---
# FarmPulse - RB-004 Mobile Money Callbacks Failing

| | |
| --- | --- |
| **Severity** | SEV-2 if no payment is confirmed; SEV-3 for a few |
| **Process** | [[FarmPulse - Incident Response]] |
| **Applies from** | M3, when subscriptions can be paid ([[FP-199]]) |
| **Design** | [[FarmPulse - DD-009 Plans, Cooperatives and Channels\|DD-009]] · [[FP-ADR-022 - Licensed partners for money moved on behalf of others\|ADR-022]] |
| **Last tested** | Not yet: nothing is built and no provider is chosen |

> This covers **subscriptions paid to FarmPulse**. Payments between a farmer and a buyer are only recorded by the farmer: no money passes through the platform, so there is no callback.
>
> Each line marked **To add** must be completed by [[FP-199]].

## When to use
- SLO-7 alert: payments stay pending for more than 30 minutes
- A farmer says "I paid, and my plan is not open"
- The provider reports a failure

**What to know first:** a callback is the message by which the provider says what happened to a payment. MTN states that it sends each callback only once, without a second try, and recommends asking for the status instead ([MTN MoMo documentation](https://momoapi.mtn.com/content/html_widgets/lflwl.html), read 2027-01-01). Missing callbacks are therefore normal. Orange's rules were not checked. The regular check of pending payments must find them. If it works, this runbook is rarely needed.

## Diagnose
1. One payment, one operator, or all? *To add: the list of pending payments*
2. Is the regular check of pending payments running? When did it last succeed? *To add*
3. Ask the provider for the status of one pending payment. *To add: the provider's status request and contact*
4. Do callbacks arrive but get refused? Look at the reason: signature, certificate, address, a change of domain
5. Did our address, our certificate or a key change recently? MTN needs an address on the registered domain, with HTTPS (same page)
6. Does the amount or the reference differ from what we asked for? Stop, and look at it by hand

## Mitigate
1. **Never ask the farmer to pay again** while a payment is pending. This is how people pay twice
2. Start the regular check by hand for the pending payments. *To add: how*
3. Keep the farmer's plan open during the wait. Nobody loses a feature because of our delay, and nobody ever loses data ([[FP-201]])
4. The provider says "paid": record it through the normal path, so that it counts once. Never mark a payment as paid on the word of a callback, a screenshot or an SMS alone
5. The provider says "failed": tell the farmer that no money was taken, as far as the provider knows, and offer to start again
6. The provider does not answer: stop new payments for that operator with a clear message, and keep the other operator and vouchers open ([[FP-200]])
7. Paid twice: write down both references, and give the refund through the provider's own tools. Aniki decides and does it in person

## Verify and close
- No payment has been pending for more than 30 minutes
- Payments recorded by us = payments listed by the provider, for the whole period, in number and amount
- Each affected farmer has been told, with the reference of the payment
- Plans kept open by hand are back to the normal rule

## After
Record the timeline in the incident note; postmortem if SEV-1/2; follow-ups become stories. If one operator fails often, this is a reason to review the choice of provider in [[FarmPulse - DD-009 Plans, Cooperatives and Channels|DD-009]].
