---
type: business-idea
idea: Sales Department in Claude
summary: "Reps prepped for a call in 2 minutes instead of 20, and follow-ups out the same day."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer
category: Sales enablement
tool: Anthropic Knowledge Work Plugins
repo: https://github.com/anthropics/knowledge-work-plugins
license: "Apache-2.0"
src_setup_usd: 2500
src_monthly_usd: 500
src_price: "$2,500 setup + $500/mo"
delivery_cost: "$0 (client pays for their Claude seats)"
source: "[[Free Repo Offer Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, sales-department-in-claude, sales-enablement]
---
# Sales Department in Claude

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Reps prepped for a call in 2 minutes instead of 20, and follow-ups out the same day.

> [!warning] 2 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Free Repo Offer Playbook]] · prompts in [[Sales Department in Claude - Prompts]] · my tests in [[Sales Department in Claude - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | Anthropic's sales plugin customized and wired into the client's CRM and playbook: call prep briefs, follow-up drafts and a Monday pipeline review. Each extra department is another setup fee. |
| Who buys (source's target) | B2B sales teams with 3–15 reps on HubSpot or Close; companies with 20–200 staff hiring SDRs/AEs (SaaS, MSPs, logistics, staffing). Contact: VP/Head of Sales, RevOps. |
| Source's price (USD, YouTuber pitch) | $2,500 setup + $500/mo |
| Source's target math (not a result) | 4 clients = $2,000/mo + $10,000 setup |
| Delivery cost (source) | $0 (client pays for their Claude seats) |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | A sample call brief written about the lead's own company. |
| Repo | https://github.com/anthropics/knowledge-work-plugins |
| License | Apache-2.0 |

## How it works

The repo holds 11 plugins (sales, support, legal, finance, marketing, data…) built for Claude Cowork and Claude Code, described as “generic starting points” to customize. You load the client's playbook, connect their CRM and set up call prep, follow-up drafts (never sent automatically) and a Monday pipeline summary.

## Why it could work

Delivery cost is zero, and every other department (marketing, finance, support) is another setup fee.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~33.6k stars, license Apache-2.0. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ The client needs Claude Team or Enterprise seats (source).
- [ ] ⚠️ Install via `claude plugin marketplace add anthropics/knowledge-work-plugins` then `claude plugin install sales@knowledge-work-plugins` (from the README).

## Getting started (from the source)

- [ ] Install the sales plugin in your own Claude and customize it for a sample company (see [[Sales Department in Claude - Prompts]])
- [ ] Pull 100 HubSpot or Close companies hiring SDRs or AEs using the treg prompt
- [ ] Write a sample call brief about each top-10 lead's own company
- [ ] Send the brief as your opener
- [ ] Then follow [[Free Repo Offer Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Sales Department in Claude - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Which other plugin (support, finance) would be the second department to sell? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Free Repo Offer Playbook]]
