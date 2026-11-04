---
type: business-idea
idea: Business Broker Listing Packs
summary: "Listings go to market in days instead of weeks; the broker reviews instead of writing from scratch."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Per project
category: Finance / M&A
tool: Anthropic Financial Services
repo: https://github.com/anthropics/financial-services
license: "Apache-2.0"
src_setup_usd: 
src_monthly_usd: 
src_price: "$1,000 per pack"
delivery_cost: "Your Claude subscription"
source: "[[Local Business Repo Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, business-broker-listing-packs, finance-m-a]
---
# Business Broker Listing Packs

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Listings go to market in days instead of weeks; the broker reviews instead of writing from scratch.

> [!warning] 4 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Local Business Repo Playbook]] · prompts in [[Business Broker Listing Packs - Prompts]] · my tests in [[Business Broker Listing Packs - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | A listing pack per business for sale: marketing package, one-page blind teaser and a target buyer list. |
| Who buys (source's target) | Business brokers and small M&A advisors listing 5+ businesses a year. Contact: the brokers/advisors themselves. |
| Source's price (USD, YouTuber pitch) | $1,000 per pack |
| Source's target math (not a result) | 3 packs = $3,000/mo |
| Delivery cost (source) | Your Claude subscription |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | Rewrite one of their live teasers for free. |
| Repo | https://github.com/anthropics/financial-services |
| License | Apache-2.0 |

## How it works

Anthropic's financial-services repo provides finance agents and skills for Claude (its investment-banking plugin covers CIMs, teasers and buyer lists). From the broker's intake notes and financials, it drafts the marketing package, a teaser that never identifies the business, and 20 likely buyer types, flagging every number it couldn't verify.

## Why it could work

The **only offer in either playbook with a real sale**: the author says he sold one for $3,000. But he built it with a custom GPT, not this repo, so it proves buyers pay, not that this stack works.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~40.8k stars, license Apache-2.0. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ The repo's disclaimer: outputs are drafts for review by a qualified professional; nothing is investment, legal, tax or accounting advice.
- [ ] ⚠️ Some of the repo's data connectors (FactSet, PitchBook, S&P…) need paid subscriptions; check which skills work without them.
- [ ] ⚠️ Confidentiality: the blind teaser must never reveal the name, exact location or anything identifying (source prompt). Sign an NDA with the broker.
- [ ] ⚠️ Flag every number you can't verify from the source documents instead of guessing (source prompt).

## Getting started (from the source)

- [ ] Install the repo's finance skills in Claude Code and generate one listing pack from a sample business (see [[Business Broker Listing Packs - Prompts]])
- [ ] Pull 100 business brokers and M&A advisors
- [ ] Rewrite one live teaser for each of your top 10 leads and send it free
- [ ] Put the full pack at $1,000 on a one-page order form
- [ ] Then follow [[Local Business Repo Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Business Broker Listing Packs - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Are there business brokers / M&A advisors in Cameroon or francophone Africa? Or sell to US/EU brokers remotely? | |
| Q2 | Adjacent local version: investor teasers or business plans for SMEs seeking funding? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Local Business Repo Playbook]]
