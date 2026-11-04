---
type: business-idea
idea: Owner KPI Dashboard
summary: "Your 5–10 key numbers in one place, and in your inbox every Monday."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer
category: Analytics
tool: Metabase
repo: https://github.com/metabase/metabase
license: "AGPL-3.0 (open-source edition)"
src_setup_usd: 2500
src_monthly_usd: 400
src_price: "$2,500 setup + $400/mo"
delivery_cost: "About $20/mo for a server"
source: "[[Free Repo Offer Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, owner-kpi-dashboard, analytics]
---
# Owner KPI Dashboard

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Your 5–10 key numbers in one place, and in your inbox every Monday.

> [!warning] 2 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Free Repo Offer Playbook]] · prompts in [[Owner KPI Dashboard - Prompts]] · my tests in [[Owner KPI Dashboard - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | One dashboard with the owner's 5–10 key numbers from QuickBooks, the CRM and the ad accounts, plus a Monday email with the weekly overview. |
| Who buys (source's target) | $2M–$20M companies with 20–100 staff (contractors, multi-location clinics, distributors, manufacturers) hiring a reporting/business/data analyst. Contact: owner, CEO, COO, controller. |
| Source's price (USD, YouTuber pitch) | $2,500 setup + $400/mo |
| Source's target math (not a result) | 5 clients = $2,000/mo + $12,500 setup |
| Delivery cost (source) | About $20/mo for a server |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | Ask for the 5 numbers they check every Monday, then mock up the dashboard for free. |
| Repo | https://github.com/metabase/metabase |
| License | AGPL-3.0 (open-source edition) |

## How it works

Metabase is deployed with Docker on a small server and connected to the client's data (directly, or through a daily export to a sheet or database). One dashboard shows each number for this week, last week and a 12-week trend; a Monday email summarizes what changed and fails loudly instead of sending stale numbers.

## Why it could work

Most owners don't know their numbers. A company hiring a reporting analyst is the signal, because that's the role this replaces.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~50.1k stars, license AGPL-3.0 (open-source edition). Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ Connecting QuickBooks, CRMs and ad accounts is the real work; some will need an export pipeline.
- [ ] ⚠️ You hold sensitive financial data: credentials in `.env`, access locked down.

## Getting started (from the source)

- [ ] Have Claude Code deploy Metabase and build a sample dashboard from test data (see [[Owner KPI Dashboard - Prompts]])
- [ ] Pull 100 companies hiring a reporting analyst using the treg prompt
- [ ] Ask each lead for the 5 numbers they check every Monday
- [ ] Mock up their dashboard for free when they reply
- [ ] Then follow [[Free Repo Offer Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Owner KPI Dashboard - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Which data connectors work natively vs need exports? | |
| Q2 | Local buyers: which Cameroonian companies use accounting software that exports cleanly? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Free Repo Offer Playbook]]
