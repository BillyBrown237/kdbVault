---
type: adr
project: "[[FarmPulse]]"
adr: "025"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-025 · Message channels chosen by configuration

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

FarmPulse writes to people: sign-in codes, invitations, alerts, summaries, receipts. The first design used the app and SMS only. SMS is expensive in Cameroon: 0.317 USD each at Twilio's list price ([Twilio](https://www.twilio.com/en-us/sms/pricing/cm), read 2027-01-01).

On 2027-01-01 Aniki asked for WhatsApp as another option, and email for other things, with everything configurable: some messages by SMS, some by WhatsApp, some by email. How do we decide which way each message travels?

## Decision drivers

- Changing the channel of a message must not need a new version of the app or the server
- Each country and each person is different: no WhatsApp, no email address, no internet
- A message must arrive, without being paid for three times
- Messages abroad carry personal data, and the law asks for an authorisation ([[FarmPulse - Data Protection Impact Assessment|DPIA]])

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **A table of channels for each kind of message** | Everything Aniki asked for. One supplier or one price can change in a minute. A channel that fails can be closed | A table to test and to protect. Each channel has its own rules |
| Channel written in the code for each message | Simple | A new release each time |
| One channel for the whole platform | Simplest | SMS for everything is too expensive, WhatsApp for everything excludes people |
| A company that chooses the channel for us | Less code | One more company reads every message, and one more price |

## Decision

We choose **A table of channels for each kind of message**. Decided by Aniki on 2027-01-01.

- For each kind of message, the table gives the channels **in order**: app, SMS, WhatsApp, email. If the first one fails, the next one is tried. One message never leaves by two channels at once.
- The table is part of the country pack, with the same versions, checks and history as the other settings ([[FP-ADR-005 - Country packs and layered settings|ADR-005]]). It is changed in the web console ([[FP-259]]).
- A person chooses among the open channels for their own alerts and summaries.
- The table exists from M0, with SMS as the only open channel for codes. WhatsApp and email open in M3 ([[FP-260]]).
- This builds on [[FP-ADR-017 - Sign in with a phone number and an SMS code|ADR-017]], which already expected WhatsApp as a second way to send the code.

**Two limits that are not settings:**

1. A farmer's sign-in code travels only by SMS or WhatsApp. It proves that the person holds the phone number. An email cannot prove that.
2. A person gets WhatsApp messages or emails only after agreeing to that channel.

## Consequences

- Good: WhatsApp is far cheaper. Resellers give about 0.004 to 0.005 USD for a service message or a code in the group "Rest of Africa", where Meta places Cameroon ([SleekFlow, July 2026](https://sleekflow.io/blog/whatsapp-business-price), [October 2026](https://help.sleekflow.io/en_US/pricing), [Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing), read 2027-01-01). **To check on Meta's own price list**, which could not be read.
- Good: if an SMS supplier stops, codes can leave by WhatsApp a few minutes later.
- Bad: Meta and an email supplier become two more companies that receive personal data, abroad.
- Bad: WhatsApp does not let us write freely. A first message needs a template, and the text of a code is fixed by Meta ([Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/authentication-templates/authentication-templates), read 2027-01-01).
- Bad: a phone number can change owner, and a WhatsApp account can be open on a shared phone. Messages carry no amounts unless the person asked for them.
- Bad: each message must be written and tested for each channel, in two languages.

## Confirmation

- [[FP-259]]: change a channel in the console, and the next message uses it without a release.
- The cost and the share of messages delivered are measured for each channel.
- Before WhatsApp opens: a lawyer answers question 19 of the [[FarmPulse - Data Protection Impact Assessment|DPIA]], and Meta's price list is read.

## Links

- [[FarmPulse - DD-009 Plans, Cooperatives and Channels#4.14 Which channel carries a message|DD-009 §4.14]] · [[FP-116]] · [[FP-211]] · [[FP-259]] · [[FP-260]] · [[FarmPulse - Capacity Plan]]
