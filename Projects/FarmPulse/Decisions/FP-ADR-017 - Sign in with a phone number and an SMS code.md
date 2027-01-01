---
type: adr
project: "[[FarmPulse]]"
adr: "017"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-017 · Sign in with a phone number and an SMS code

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

Farmers must be able to open an account and get their farm back on a new phone. Many have no email address that they use, and a password is soon forgotten. They all have a phone number. How does someone prove who they are?

## Decision drivers

- A farmer who reads little must manage alone (FR-001)
- A phone can stay offline for weeks: signing in must be rare
- An SMS costs money, and fraudsters can make a service send thousands of them
- Money and debts are behind this door

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Phone number and SMS code** | Nothing to remember. Works on any phone. The number is also how workers, agents and cooperatives find each other | Needs the network once. Each code costs money. Whoever takes over the number takes over the account |
| Phone number and password | No SMS after sign-up | Forgotten passwords, and the SMS comes back to reset them. Weak passwords |
| Sign-in service such as Firebase Authentication | Less code | One more company knows every farmer's number. Still sends SMS. February 2026 refused it to keep control of user data |
| Code by WhatsApp | May cost less | Needs WhatsApp and mobile data. Can be added later as a second way |
| Passkey in the phone | Strongest, no SMS | Hard to explain, lost with the phone. Possible later as an addition |

## Decision

We choose **phone number and SMS code**. It is in both the February and the July 2026 documents, and it is accepted.

| Value | Choice | Origin |
| --- | --- | --- |
| Code | 6 digits, valid 10 minutes, stored hashed with a secret key | February 2026; the secret key is a proposal |
| Access token | 24 hours | February 2026 |
| Refresh token | 30 days, used once, then replaced | February 2026 |
| Tries for one code | 5, then a new code is needed | Proposal |
| New codes for one number | One every 45 seconds, 5 a day | February 2026 for the 45 seconds; 5 a day is a proposal |

- **An expired session never blocks local work.** It only pauses sync (FR-003).
- A sign-in on a new phone is announced on the phones that are already signed in.
- Sensitive actions ask for a fresh code: export everything, delete the account, add an owner, change the phone number.
- People who use the web console with special rights need a second factor as well ([[FP-192]]).

## Consequences

- Good: one field and six digits. The same method for the farmer, the worker and the agent.
- Good: no password to store, steal or reset.
- Bad: SMS is not a strong proof. The American standard NIST SP 800-63B-4 classes codes sent over the phone network as *restricted*, and tells services to watch for signs such as a changed SIM card ([NIST](https://pages.nist.gov/800-63-4/sp800-63b.html), read 2027-01-01). For a farmer we accept this; for administrators we do not.
- Bad: no SMS, no sign-in. A second supplier and [[FarmPulse - RB-002 SMS Codes Not Delivered|RB-002]] reduce this.
- Bad: on MTN Cameroon, a message sent with an international number as sender fails; the sender must be a name, and Twilio advises registering it first ([Twilio](https://www.twilio.com/en-us/guidelines/cm/sms), read 2027-01-01). This takes time and must start early in M0.
- Bad: a farmer who changes number needs help to keep the account.

**Open:** are 30 days enough for farms that stay offline for weeks? After 30 days the farmer needs a code before the records leave the phone. Aniki decides in M0, before [[FP-117]]. A longer period helps the farmer, and also helps whoever steals the phone.

## Confirmation

- [[FP-116]] and [[FP-117]] pass on a real Android phone, on the three networks.
- The share of codes entered within 5 minutes stays above the target of the [[FarmPulse - SLOs and Error Budgets]].
- Review after the pilot: how often farmers had to sign in again, and why.

## Links

- [[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]] · [[FarmPulse - Threat Model]] (T1 to T3) · [[FP-ADR-018 - Roles per organization, with money hidden from workers|ADR-018]]
