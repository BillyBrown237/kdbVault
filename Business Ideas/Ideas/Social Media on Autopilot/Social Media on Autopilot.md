---
type: business-idea
idea: Social Media on Autopilot
summary: "An active, on-brand feed every week without the owner lifting a finger."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer
category: Content
tool: Postiz
repo: https://github.com/gitroomhq/postiz-app
license: "AGPL-3.0"
src_setup_usd: 250
src_monthly_usd: 500
src_price: "$250 setup + $500/mo"
delivery_cost: "About $10/mo for one server that hosts every client"
source: "[[Local Business Repo Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, social-media-on-autopilot, content]
---
# Social Media on Autopilot

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** An active, on-brand feed every week without the owner lifting a finger.

> [!warning] 4 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Local Business Repo Playbook]] · prompts in [[Social Media on Autopilot - Prompts]] · my tests in [[Social Media on Autopilot - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | 12–16 posts a month written in the client's voice, scheduled, plus a monthly report on what performed. |
| Who buys (source's target) | Med spas, gyms, realtors and restaurants rated 4.5★+ whose last Instagram post is 60+ days old. Contact: owner or marketing manager. |
| Source's price (USD, YouTuber pitch) | $250 setup + $500/mo |
| Source's target math (not a result) | 10 clients = $5,000/mo, about 30 hrs/mo |
| Delivery cost (source) | About $10/mo for one server that hosts every client |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | A screenshot of their dead feed plus 3 posts already drafted in their voice. |
| Repo | https://github.com/gitroomhq/postiz-app |
| License | AGPL-3.0 |

## How it works

Postiz is an open-source scheduler (like Buffer or Hootsuite) for Instagram, Facebook, LinkedIn, TikTok, X and more. One server hosts every client in a separate workspace. Each month: write a voice guide, draft the posts into a sheet for approval, schedule the approved ones, then report the top and bottom 3.

## Why it could work

Every owner knows they should post, and most haven't in months. The proof (their own dead feed) sells itself.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~40.1k stars, license AGPL-3.0. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ **Platform approvals.** Self-hosted Postiz needs your own developer app on each platform, and the README says Meta, YouTube and TikTok approvals can take weeks. Postiz Cloud includes pre-approved apps, so compare its price with self-hosting.
- [ ] ⚠️ Analytics for the monthly report need your own app credentials with analytics permissions (README).
- [ ] ⚠️ Nothing goes live until the client approves it (source rule 7).
- [ ] ⚠️ AGPL-3.0: share any changes if you modify it and offer it over a network.

## Getting started (from the source)

- [ ] Have Claude Code deploy Postiz and connect a test Instagram account (see [[Social Media on Autopilot - Prompts]])
- [ ] Generate one month of posts for a real local business to test the workflow
- [ ] Pull 100 leads whose last Instagram post is 60+ days old
- [ ] Screenshot each dead feed and draft 3 sample posts before you send a single email
- [ ] Then follow [[Local Business Repo Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Social Media on Autopilot - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Strong local fit? Douala businesses live on Facebook, Instagram and TikTok. | |
| Q2 | Postiz Cloud price vs self-hosting + app approvals? | |
| Q3 | WhatsApp Status/Channels aren't supported: is that a gap for local clients? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Local Business Repo Playbook]]
