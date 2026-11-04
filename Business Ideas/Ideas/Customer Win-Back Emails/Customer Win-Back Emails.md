---
type: business-idea
idea: Customer Win-Back Emails
summary: "Old customers book again, from a list the business already paid to build."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer
category: Email marketing
tool: ListMonk
repo: https://github.com/knadh/listmonk
license: "AGPL-3.0"
src_setup_usd: 750
src_monthly_usd: 400
src_price: "$750 setup + $400/mo"
delivery_cost: "About $15/mo for a server and sending"
source: "[[Local Business Repo Playbook]]"
source_pick: true
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, customer-win-back-emails, email-marketing]
---
# Customer Win-Back Emails

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Old customers book again, from a list the business already paid to build.

> [!tip] The source's recommended first offer (“start here”).

> [!warning] 4 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Local Business Repo Playbook]] · prompts in [[Customer Win-Back Emails - Prompts]] · my tests in [[Customer Win-Back Emails - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | A 3-email comeback sequence to everyone who hasn't bought in a while, then 2 campaigns a month to the whole list. |
| Who buys (source's target) | Dentists, HVAC companies, med spas and gyms with 2,000+ past customers (signal: 300+ Google reviews). Contact: owner or office manager. |
| Source's price (USD, YouTuber pitch) | $750 setup + $400/mo |
| Source's target math (not a result) | 10 clients = $4,000/mo, about 15 hrs/mo |
| Delivery cost (source) | About $15/mo for a server and sending |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | Their real Google review count in the subject line, and an offer to write the first comeback email for free. |
| Repo | https://github.com/knadh/listmonk |
| License | AGPL-3.0 |

## How it works

ListMonk is an open-source, self-hosted alternative to Mailchimp. You deploy it with Docker, connect an email sending service, import the client's past customers, create a “Lapsed” segment, and run a 3-email sequence (we miss you → specific offer → last call with a booking link) plus a reusable campaign template.

## Why it could work

The source's top pick for this batch: these people already know and have paid the business, so they're the easiest bookings. A business with 300+ reviews has thousands of past customers it almost never emails.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~24.1k stars, license AGPL-3.0. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ ListMonk doesn't deliver email by itself: you need an outside sending service (SMTP), which has its own cost and reputation rules. It also needs PostgreSQL.
- [ ] ⚠️ Marketing email law: every email needs an unsubscribe link and the business's physical address (source prompt). The client must have the right to email that list.
- [ ] ⚠️ AGPL-3.0: if you modify ListMonk and offer it over a network, you must share your changes. Running it unmodified for clients is fine.
- [ ] ⚠️ Test every email by sending it to yourself first (source prompt).

## Getting started (from the source)

- [ ] Have Claude Code deploy ListMonk and connect an email sending service (see [[Customer Win-Back Emails - Prompts]])
- [ ] Import a sample customer list and send the comeback sequence to yourself to check every email
- [ ] Pull 100 leads with 300+ Google reviews using the treg prompt
- [ ] Send the cold email with each business's real review count in the subject line
- [ ] Then follow [[Local Business Repo Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Customer Win-Back Emails - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Do Cameroonian businesses keep customer emails, or mostly phone numbers? Would a WhatsApp/SMS version sell better locally? | |
| Q2 | Which sending service, at what cost per 10,000 emails? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Local Business Repo Playbook]]
