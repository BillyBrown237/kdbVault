---
type: business-idea
idea: Paperless Office
summary: "Find any file in 10 seconds, lose the filing cabinets, and keep your records if there's a fire or a flood."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer
category: Document management
tool: Paperless-ngx
repo: https://github.com/paperless-ngx/paperless-ngx
license: "GPL-3.0"
src_setup_usd: 2000
src_monthly_usd: 200
src_price: "$2,000 setup + $200/mo"
delivery_cost: "About $15/mo hosting; bulk scanning billed at cost"
source: "[[Free Repo Offer Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, paperless-office, document-management]
---
# Paperless Office

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Find any file in 10 seconds, lose the filing cabinets, and keep your records if there's a fire or a flood.

> [!warning] 3 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Free Repo Offer Playbook]] · prompts in [[Paperless Office - Prompts]] · my tests in [[Paperless Office - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | Old files digitized, new files auto-filed, and a Claude Q&A over the whole archive within 30 days. |
| Who buys (source's target) | CPA firms, law firms, property managers and title companies with 5–50 staff (signal: hiring a file/records clerk). Contact: managing partner, office manager. |
| Source's price (USD, YouTuber pitch) | $2,000 setup + $200/mo |
| Source's target math (not a result) | 6 clients = $1,200/mo + $12,000 setup |
| Delivery cost (source) | About $15/mo hosting; bulk scanning billed at cost |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | “How long does it take your team to find a file from 2021?” then a 2-minute Loom of a demo archive. |
| Repo | https://github.com/paperless-ngx/paperless-ngx |
| License | GPL-3.0 |

## How it works

Paperless-ngx scans, OCRs, auto-tags and full-text searches documents. You deploy it with nightly backups, mirror the client's current filing categories, set up a scan inbox, import the bulk scans and add a way to ask Claude questions across the archive with a link to the source document. You hire someone to do the physical scanning.

## Why it could work

Many professional offices still run on paper.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~44.9k stars, license GPL-3.0. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ Law and accounting files are confidential. Plan where data is stored, who can access it and how backups are protected.
- [ ] ⚠️ Bulk scanning is on-site work, so the first clients probably need to be local.
- [ ] ⚠️ Never delete an original file (source prompt rule).

## Getting started (from the source)

- [ ] Have Claude Code deploy Paperless-ngx and load a demo archive of sample documents (see [[Paperless Office - Prompts]])
- [ ] Record a Loom of you searching the demo archive and asking it questions
- [ ] Pull 100 leads from file clerk job posts and Google Maps using the treg prompt
- [ ] Open with the 2021 question and send the Loom to anyone who replies
- [ ] Then follow [[Free Repo Offer Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Paperless Office - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Is the Douala market (cabinets comptables, notaires, avocats) a fit? | |
| Q2 | Who could I hire for scanning, and at what rate? | |
| Q3 | Data-protection rules for client files in Cameroon? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Free Repo Offer Playbook]]
