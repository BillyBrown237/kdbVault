---
type: adr
project: "[[URL Shortener]]"
adr: "016"
status: accepted
date: 2026-12-29
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-016 · Alert Aniki about abuse reports with ntfy

**Status:** accepted · **Date:** 2026-12-29 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

> Aniki decided the points under *Decided* on 2026-12-29, and accepted those under *Proposed* the same day, with the plan of [[URL-E05]].

## Context and problem

Since [[URL-115]] anyone can report an abusive link, but nothing tells Aniki that a report arrived. A phishing link stays up until someone looks at the list. A new vendor needs an ADR ([[Engineering Standards]] §1).

## Decision drivers

- Aniki knows within a minute, away from the computer
- The message gives nothing away to the service that carries it
- Few accounts, passwords and services to look after
- It costs nothing (NFR-006)

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| ntfy, on its public service `ntfy.sh` | Open source (Apache-2.0). No account. One HTTP call, no package. Apps for Android and iPhone. The same program can run on the VPS later | The name of the channel is the only protection. The service sees each message and keeps it for a while |
| ntfy on the VPS | Nobody else sees the messages | One more service open to the internet. If the server is in trouble, so are the alerts |
| Gotify, on the VPS | Open source, small | The project offers an Android app and no iPhone one. One more service to run |
| Email | Arrives where Aniki already reads | A sending service with an account, a password on the server and records in the domain's DNS |
| Telegram | [[QR Platform]] plans alerts by email and Telegram, so one place for both | A Telegram account and a bot, whose token is one more secret |
| No alert | Nothing to build | A harmful link stays up until someone looks |

## Decision

We choose **ntfy, on its public service `ntfy.sh`**.

**Decided by Aniki on 2026-12-29:** ntfy sends a push to the phone. The message says that a report arrived and why, never where the link leads.

**Proposed by Claude, accepted by Aniki on 2026-12-29:**
- **The API sends it,** right after it stores a report. The dashboard is not involved, so the alert works before the dashboard exists.
- **The message holds** the reason and, once there is one, the dashboard's address. No short code, no destination, nothing about the visitor.
- **One message in 10 minutes at most.** The next one says how many reports came meanwhile. A flood of reports must not become a flood of alerts.
- **The channel's name is a secret,** long and random, in the API's settings. Without it no alert is sent, and the API says so in its log when it starts.
- **An alert that fails is only logged.** The report is stored first, and the visitor never waits for ntfy.

## Consequences

- Good: a harmful link can be blocked minutes after it is reported, instead of at the next look at the list.
- Good: moving to our own ntfy server later changes one setting.
- Bad: whoever learns the channel's name can read the alerts and send false ones. An alert is only a hint: the list of reports is the truth.
- Bad: an alert can be lost. The dashboard always shows the open reports.
- Bad: ntfy's operator can see that this server receives reports, when, and for which reason.

Facts read on 2026-12-29:

| Topic | What the official page says |
| --- | --- |
| Protection | "Because there is no sign-up, the topic is essentially a password". A name has up to 64 letters, digits, `_` or `-` ([publishing](https://docs.ntfy.sh/publish/)) |
| Limits on `ntfy.sh` | 250 messages a day ([limitations](https://docs.ntfy.sh/publish/#limitations)) |
| What it keeps | Messages for 12 hours by default, and up to 14 days in its database backups. IP addresses in its logs. The iPhone app receives through Google's Firebase and Apple ([privacy](https://docs.ntfy.sh/privacy/)) |
| Gotify | Offers a server, an Android client and a command line ([gotify.net](https://gotify.net/)) |

## Confirmation

- A test reads the message that is sent: it holds no short code, no destination and nothing about the visitor ([[URL-131]]).
- With ntfy unreachable, a report is still stored and the visitor still gets the confirmation ([[URL-131]]).
- The [[URL Shortener - Data Protection Impact Assessment|DPIA]] names ntfy before the first alert is sent from the server.

## Links

- [[URL-115]] · [[URL-131]] · [[URL Shortener - Threat Model|Threat model]] (T1, T27) · [[URL Shortener - Brief]] (FR-017)
