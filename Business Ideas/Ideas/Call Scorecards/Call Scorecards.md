---
type: business-idea
idea: Call Scorecards
summary: "Know which calls should have booked, which upsells were missed, and what each rep needs to fix."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer
category: Sales coaching
tool: WhisperX
repo: https://github.com/m-bain/whisperX
license: "BSD-2-Clause"
src_setup_usd: 500
src_monthly_usd: 500
src_price: "$500 setup + $500/mo"
delivery_cost: "About $20/mo in GPU time"
source: "[[Local Business Repo Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, call-scorecards, sales-coaching]
---
# Call Scorecards

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Know which calls should have booked, which upsells were missed, and what each rep needs to fix.

> [!warning] 4 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Local Business Repo Playbook]] · prompts in [[Call Scorecards - Prompts]] · my tests in [[Call Scorecards - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | A weekly call scorecard: booking rate, missed upsells and one coaching note per rep, from every recorded call. |
| Who buys (source's target) | Home service and auto repair shops with 10–50 staff, 2–5 people on the phones and call recording on (signal: hiring CSRs or dispatchers). Contact: owner or general manager. |
| Source's price (USD, YouTuber pitch) | $500 setup + $500/mo |
| Source's target math (not a result) | 8 clients = $4,000/mo, about 16 hrs/mo |
| Delivery cost (source) | About $20/mo in GPU time |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | Mystery-shop their line, then send the scorecard for that exact call. |
| Repo | https://github.com/m-bain/whisperX |
| License | BSD-2-Clause |

## How it works

WhisperX transcribes calls and labels who said what (diarization). Each week, recordings are transcribed, every call is scored (booked? upsell offered?) with a coaching note, and a one-page PDF scorecard goes to the owner.

## Why it could work

It ties straight to revenue, so clients who see it working don't cancel.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~24.8k stars, license BSD-2-Clause. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ **Recording consent.** Some places require everyone on a call to consent. Check the law where you are and where the business is before you record a mystery-shop call (source rule 6). Check Cameroon's rules too.
- [ ] ⚠️ Speaker labels need a Hugging Face token, and you must accept the pyannote model's user agreement (README).
- [ ] ⚠️ Needs a GPU (under 8 GB for the large-v2 model, per README) or a rented one.
- [ ] ⚠️ Call recordings are customers' personal data: store them securely and delete on schedule.

## Getting started (from the source)

- [ ] Have Claude Code set up WhisperX and score one sample call recording (see [[Call Scorecards - Prompts]])
- [ ] Turn the output into a one-page weekly scorecard template
- [ ] Check the call recording consent rules for your state and the business's state before you record a mystery-shop call
- [ ] Pull 100 home service leads hiring CSRs or dispatchers
- [ ] Mystery shop your top 10 leads and send each one the scorecard for their call
- [ ] Then follow [[Local Business Repo Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Call Scorecards - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | How accurate is it on Cameroonian French/English accents, Pidgin or Camfranglais? (French alignment is supported by default.) | |
| Q2 | Do local businesses record calls at all? Which ones (clinics, banks, transport agencies)? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Local Business Repo Playbook]]
