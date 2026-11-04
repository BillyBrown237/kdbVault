---
type: business-idea
idea: After-Hours AI Receptionist
summary: "No more lost jobs at 9 PM: every after-hours call is answered, booked or escalated."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer + usage
category: Voice AI
tool: Pipecat
repo: https://github.com/pipecat-ai/pipecat
license: "BSD-2-Clause"
src_setup_usd: 1500
src_monthly_usd: 400
src_price: "$1,500 setup + $400/mo + minutes at cost"
delivery_cost: "Call minutes, roughly 10–15 cents each, billed back"
source: "[[Local Business Repo Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, after-hours-ai-receptionist, voice-ai]
---
# After-Hours AI Receptionist

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** No more lost jobs at 9 PM: every after-hours call is answered, booked or escalated.

> [!warning] 5 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Local Business Repo Playbook]] · prompts in [[After-Hours AI Receptionist - Prompts]] · my tests in [[After-Hours AI Receptionist - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | An after-hours receptionist that answers, qualifies, books or escalates emergencies, then texts the owner and the caller a summary. Call minutes billed at cost. |
| Who buys (source's target) | Plumbing, HVAC, garage door, locksmith and towing companies that aren't open 24/7. Contact: owner or operations manager. |
| Source's price (USD, YouTuber pitch) | $1,500 setup + $400/mo + minutes at cost |
| Source's target math (not a result) | 6 clients = $2,400/mo + $9,000 setup |
| Delivery cost (source) | Call minutes, roughly 10–15 cents each, billed back |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | Call them at 9 PM; whatever happens (usually voicemail) is your cold email. |
| Repo | https://github.com/pipecat-ai/pipecat |
| License | BSD-2-Clause |

## How it works

Pipecat is an open-source framework for real-time voice agents (a free alternative to Vapi or Bland). You host it on a server, connect a phone number, and it greets, qualifies (name, number, address, problem, emergency?), escalates emergencies, books the next slot, texts summaries and logs every call with its length for billing.

## Why it could work

When local service businesses close, emergency jobs go to whoever picks up first.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~17.0k stars, license BSD-2-Clause. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ **Pipecat is only the framework.** You choose and pay for speech-to-text, the AI model, text-to-speech and a phone provider separately (README lists Deepgram, ElevenLabs, Twilio, Telnyx and others). The per-minute cost is the sum of all of them.
- [ ] ⚠️ Phone numbers: check which providers sell numbers that work for your clients' country.
- [ ] ⚠️ Never quote a price or promise an arrival time it can't confirm (source prompt). Real emergencies always go to a human.
- [ ] ⚠️ Recording/consent laws apply to calls (source rule 6).
- [ ] ⚠️ Test 10+ calls as different customers before any client goes live (source).

## Getting started (from the source)

- [ ] Have Claude Code build a Pipecat receptionist on a test phone number (see [[After-Hours AI Receptionist - Prompts]])
- [ ] Call it 10 times as different customers (emergency, quote request, angry caller, wrong number) and fix anything it fumbles
- [ ] Pull 100 emergency-service leads that aren't open 24/7
- [ ] Call your top 10 at 9 PM, note exactly what happened, then send the email
- [ ] Then follow [[Local Business Repo Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[After-Hours AI Receptionist - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Local variant: a WhatsApp voice/text assistant? (Pipecat lists WhatsApp as a transport.) | |
| Q2 | Real cost per minute with French voices? | |
| Q3 | Which local businesses lose calls after hours (clinics, pharmacies, garages)? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Local Business Repo Playbook]]
