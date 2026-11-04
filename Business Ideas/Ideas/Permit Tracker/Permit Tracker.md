---
type: business-idea
idea: Permit Tracker
summary: "Jobs start sooner, because inspections get booked the day a permit clears."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer + usage
category: Operations automation
tool: browser-use
repo: https://github.com/browser-use/browser-use
license: "MIT"
src_setup_usd: 1500
src_monthly_usd: 250
src_price: "$1,500 setup + $250/mo"
delivery_cost: "About $30/mo for AI and a small server, billable to the client"
source: "[[Local Business Repo Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, permit-tracker, operations-automation]
---
# Permit Tracker

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Jobs start sooner, because inspections get booked the day a permit clears.

> [!warning] 4 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Local Business Repo Playbook]] · prompts in [[Permit Tracker - Prompts]] · my tests in [[Permit Tracker - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | A bot that checks every permit portal daily, updates one spreadsheet, and texts the project manager the moment anything changes. |
| Who buys (source's target) | Home builders, remodelers, pool and solar installers with 20+ active permits (signal: hiring a permit coordinator/technician/runner). Contact: owner or operations manager. |
| Source's price (USD, YouTuber pitch) | $1,500 setup + $250/mo |
| Source's target math (not a result) | 8 clients = $2,000/mo + $12,000 setup |
| Delivery cost (source) | About $30/mo for AI and a small server, billable to the client |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | “How many hours a week does your team spend refreshing permit portals?” |
| Repo | https://github.com/browser-use/browser-use |
| License | MIT |

## How it works

browser-use is an open-source AI browser agent that logs into websites with no API and clicks through them like a person. Each morning it reads the permit list from a sheet, checks each portal, updates statuses and texts the PM on any change, or flags a portal that's down instead of guessing. It only reads; it never submits or pays.

## Why it could work

City portals have no API, and builders pay someone to refresh them by hand every day. Starting a job a day or two earlier is worth thousands to these buyers.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~120.0k stars, license MIT. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ Needs an AI model API key (OpenAI, Anthropic, etc.); each run costs model usage. The optional Browser Use Cloud bills separately (README).
- [ ] ⚠️ Portal logins, CAPTCHAs and terms of use: confirm the client is allowed to automate access. Logins live in `.env` and never appear in logs (source prompt).
- [ ] ⚠️ Read-only: never submit, edit or pay for anything on a portal (source prompt).
- [ ] ⚠️ Online permit portals are a US-style market; this offer probably doesn't exist as-is in Cameroon.

## Getting started (from the source)

- [ ] Have Claude Code build a browser-use bot that checks one public permit portal (see [[Permit Tracker - Prompts]])
- [ ] Add 3 more city or county portals and confirm statuses pull correctly from each
- [ ] Pull 100 builders, remodelers, and pool or solar installers hiring permit coordinators
- [ ] Open every email by asking how many hours a week they spend checking portals
- [ ] Then follow [[Local Business Repo Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Permit Tracker - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Local variant: tracking another site people refresh by hand every day (public tender notices, customs or administrative status pages)? | |
| Q2 | Selling to US builders from Cameroon: realistic? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Local Business Repo Playbook]]
