---
type: business-idea
idea: Buying Intent Alerts
summary: "Every morning, 5 people who are publicly asking for what you sell, with a reply already drafted."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer
category: Lead generation
tool: Agent Reach
repo: https://github.com/Panniantong/Agent-Reach
license: "MIT"
src_setup_usd: 500
src_monthly_usd: 400
src_price: "$500 setup + $400/mo"
delivery_cost: "About $10/mo hosting"
source: "[[Free Repo Offer Playbook]]"
source_pick: true
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, buying-intent-alerts, lead-generation]
---
# Buying Intent Alerts

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Every morning, 5 people who are publicly asking for what you sell, with a reply already drafted.

> [!tip] The source's recommended first offer (“start here”).

> [!warning] 4 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Free Repo Offer Playbook]] · prompts in [[Buying Intent Alerts - Prompts]] · my tests in [[Buying Intent Alerts - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | A daily list of the 5 posts where someone asks for what the client sells, each with a reply drafted in the client's voice, plus complaints about competitors. |
| Who buys (source's target) | SaaS companies with 5–50 staff, marketing agencies, niche ecommerce brands. Contact: founder, head of growth, marketing. |
| Source's price (USD, YouTuber pitch) | $500 setup + $400/mo |
| Source's target math (not a result) | 10 clients = $4,000/mo + $5,000 setup |
| Delivery cost (source) | About $10/mo hosting |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | 5 real threads from the last 7 days asking for the lead's kind of product. |
| Repo | https://github.com/Panniantong/Agent-Reach |
| License | MIT |

## How it works

Agent Reach gives Claude Code (or Codex) one command-line tool to read sites agents normally can't reach. A daily job searches for posts asking for, comparing or complaining about the client's product category, ranks them by buying intent, drafts a helpful (non-pushy) reply for each, and sends the client one email or Slack message. You never post on the client's behalf.

## Why it could work

The source's top pick: it can get the client a customer tomorrow, because the leads have already raised their hand in public.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~107.4k stars, license MIT. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ **Platform coverage is narrower than the source says.** The README lists YouTube, GitHub and web pages as default; Reddit and LinkedIn as *optional*; Twitter/X as *experimental*. The only job board listed is BOSS Zhipin (Chinese). Check that the sites your clients' buyers use actually work before you sell.
- [ ] ⚠️ Reading logged-in platforms (LinkedIn, Reddit, X) through automation may break their terms of service, and accounts can get banned. Use accounts you can afford to lose.
- [ ] ⚠️ The README warns that a PyPI package called `agent-reach` is *not* this project. Install from the GitHub address only.
- [ ] ⚠️ Source rule: never post anything yourself. The client approves and posts every reply.

## Getting started (from the source)

- [ ] Have Claude Code install Agent Reach and run one daily search for a test product (see [[Buying Intent Alerts - Prompts]])
- [ ] Pull 100 SaaS leads using the treg prompt
- [ ] Find 5 real threads from the last 7 days asking for each top-10 lead's product
- [ ] Send those threads as your opener
- [ ] Then follow [[Free Repo Offer Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Buying Intent Alerts - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Which platforms reliably work today (Reddit, LinkedIn, X)? | |
| Q2 | How much maintenance when a platform changes? | |
| Q3 | Could this work for Cameroonian / African businesses (Facebook groups, WhatsApp communities aren't covered)? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Free Repo Offer Playbook]]
