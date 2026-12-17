---
type: business-idea
idea: AI App Security Audits
summary: "Find the exposed API key or open database in your app before a hacker or a customer does."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer
category: Security
tool: Cloudflare Security Audit Skill
repo: https://github.com/cloudflare/security-audit-skill
license: "MIT"
src_setup_usd: 1500
src_monthly_usd: 300
src_price: "$1,500 setup + $300/mo"
delivery_cost: "$20–$60 of Claude usage per audit"
source: "[[Free Repo Offer Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, ai-app-security-audits, security]
---
# AI App Security Audits

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Find the exposed API key or open database in your app before a hacker or a customer does.

> [!warning] 3 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Free Repo Offer Playbook]] · prompts in [[AI App Security Audits - Prompts]] · my tests in [[AI App Security Audits - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | A plain-English report of every confirmed security hole in an AI-built app, with the exact fix for each, plus a re-audit of every release on retainer. |
| Who buys (source's target) | Non-technical founders with paying users who built on Lovable, Bolt, Replit or Cursor; apps launched in the last 12 months, 1–10 staff. Contact: founder, CEO, CTO. |
| Source's price (USD, YouTuber pitch) | $1,500 setup + $300/mo |
| Source's target math (not a result) | 4 audits = $6,000/mo, plus 5 retainers = $1,500/mo |
| Delivery cost (source) | $20–$60 of Claude usage per audit |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | The free “7 holes in AI-built apps” checklist (in the Prompts note). |
| Repo | https://github.com/cloudflare/security-audit-skill |
| License | MIT |

## How it works

Cloudflare's skill turns Claude Code into a security auditor that runs a structured six-phase audit (recon through reporting) with independently verified findings. You run it on the client's codebase, inside the scope they put in writing, and turn the findings into a report a non-developer can act on. Dev shops can resell the audit.

## Why it could work

Apps built fast with AI tools tend to ship with the same handful of holes, and every new release can open a new one, which is the retainer.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~47.5k stars, license MIT. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ **Written permission before touching any client app.** No permission, no test (source hard rule).
- [ ] ⚠️ Stay strictly inside the written scope; report only verified findings and mark the rest “needs review”.
- [ ] ⚠️ An audit never proves an app is secure. Decide what the contract says about liability before the first paid audit.

## Getting started (from the source)

- [ ] Install the skill in Claude Code and audit an app you built yourself first (see [[AI App Security Audits - Prompts]])
- [ ] Get written permission from the founder before you point it at any client app
- [ ] Pull 100 founders who launched in the last 12 months using the treg prompt
- [ ] Send each one the 7-holes checklist below as your opener
- [ ] Then follow [[Free Repo Offer Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[AI App Security Audits - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | What contract / disclaimer limits my liability if a hole is missed? | |
| Q2 | Price in XAF/EUR for local or francophone founders? | |
| Q3 | Partner with dev shops: who? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-14: this audit is now step 2 and 3 of the combined offer in [[AI-Built Site Fixes]] (added by Claude); this note stays as the source and prompt kit
- 2026-11-04: added from [[Free Repo Offer Playbook]]
