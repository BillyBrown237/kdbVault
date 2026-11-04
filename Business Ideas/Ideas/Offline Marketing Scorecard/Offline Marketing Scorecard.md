---
type: business-idea
idea: Offline Marketing Scorecard
summary: "Know which mailer, yard sign or truck wrap made the phone ring, then cut what doesn't work and double what does."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer
category: Marketing attribution
tool: Dub
repo: https://github.com/dubinc/dub.link
license: "AGPLv3 core; commercial license for /ee"
src_setup_usd: 500
src_monthly_usd: 250
src_price: "$500 setup + $250/mo"
delivery_cost: "Dub's cloud plan (the one offer with a real tool cost)"
source: "[[Free Repo Offer Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, offline-marketing-scorecard, marketing-attribution]
---
# Offline Marketing Scorecard

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Know which mailer, yard sign or truck wrap made the phone ring, then cut what doesn't work and double what does.

> [!warning] 2 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Free Repo Offer Playbook]] · prompts in [[Offline Marketing Scorecard - Prompts]] · my tests in [[Offline Marketing Scorecard - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | A unique QR code or short link on every mailer, yard sign and truck wrap, plus a monthly report on which channel works. |
| Who buys (source's target) | Home service companies (HVAC, roofing, plumbing) with 10–50 staff spending $3K+/mo on offline marketing, and real estate teams. Contact: owner, marketing manager. |
| Source's price (USD, YouTuber pitch) | $500 setup + $250/mo |
| Source's target math (not a result) | 10 clients = $2,500/mo + $5,000 setup |
| Delivery cost (source) | Dub's cloud plan (the one offer with a real tool cost) |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | “Which of your last 3 mailers made money?” |
| Repo | https://github.com/dubinc/dub.link |
| License | AGPLv3 core; commercial license for /ee |

## How it works

One tracked short link and QR code per offline channel, named `{CLIENT}-{CHANNEL}-{MONTH}`, exported print-ready. On the 1st of each month, pull clicks and conversions per link and compare with spend to say which channels to cut or double. Print shops can white-label and resell it.

## Why it could work

Offline marketing may grow as AI spam floods online channels, and most owners can't attribute it.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~24.9k stars, license AGPLv3 core; commercial license for /ee. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ Dub's cloud plan price isn't in the source; check it before pricing.
- [ ] ⚠️ Related to my own [[QR Platform]] project: this offer could run on my platform instead of Dub.

## Getting started (from the source)

- [ ] Set up a Dub account and have Claude Code build the link and QR naming system (see [[Offline Marketing Scorecard - Prompts]])
- [ ] Pull 100 home service companies using the treg prompt
- [ ] Ask each owner which of their last 3 mailers made money
- [ ] Pitch two print shops on reselling the scorecard
- [ ] Then follow [[Free Repo Offer Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Offline Marketing Scorecard - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Run this on [[QR Platform]] once it exists? | |
| Q2 | Local version: print shops and real estate agencies in Douala? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Free Repo Offer Playbook]]
