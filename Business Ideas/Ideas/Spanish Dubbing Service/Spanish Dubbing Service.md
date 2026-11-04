---
type: business-idea
idea: Spanish Dubbing Service
summary: "A second audience in Spanish from videos you've already made, in your own voice."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer
category: Content
tool: Voice Studio
repo: https://github.com/debpalash/VoiceStudio
license: "AGPL-3.0"
src_setup_usd: 1000
src_monthly_usd: 750
src_price: "$1,000 setup + $750/mo"
delivery_cost: "$0 (runs locally)"
source: "[[Free Repo Offer Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, spanish-dubbing-service, content]
---
# Spanish Dubbing Service

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** A second audience in Spanish from videos you've already made, in your own voice.

> [!warning] 3 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Free Repo Offer Playbook]] · prompts in [[Spanish Dubbing Service - Prompts]] · my tests in [[Spanish Dubbing Service - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | Every existing video dubbed into Spanish in the creator's own voice, captioned and posted to a Spanish channel. Up to 8 videos a month. |
| Who buys (source's target) | Coaches, course creators and YouTubers with 10K–250K subscribers in business, finance or fitness, with no Spanish channel. Contact: founder, creator, host. |
| Source's price (USD, YouTuber pitch) | $1,000 setup + $750/mo |
| Source's target math (not a result) | 6 clients = $4,500/mo + $6,000 setup |
| Delivery cost (source) | $0 (runs locally) |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | A 60-second Spanish version of their most-viewed recent video, using a stock voice and labeled SAMPLE. |
| Repo | https://github.com/debpalash/VoiceStudio |
| License | AGPL-3.0 |

## How it works

Voice Studio is a local, open-source alternative to ElevenLabs (voice cloning, dubbing, transcription, 646 languages per its README). A workflow picks up each new video, transcribes and translates it, generates the voiceover, syncs it, adds captions and exports the video with a Spanish title and description.

## Why it could work

The creator gets a new audience from work already done, and your delivery cost is close to zero.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~92.2k stars, license AGPL-3.0. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ **Written consent before cloning anyone's voice.** Samples use a stock voice until then (source hard rule).
- [ ] ⚠️ AGPL-3.0: if you modify Voice Studio and let others use it over a network, you must share your changes. Running it for yourself to deliver videos is fine.
- [ ] ⚠️ “$0 cost” assumes a machine strong enough to run it locally. Check the hardware it needs.

## Getting started (from the source)

- [ ] Have Claude Code install Voice Studio and dub one of your own videos to test the workflow (see [[Spanish Dubbing Service - Prompts]])
- [ ] Pull 100 creators with no Spanish channel using the treg prompt
- [ ] Make a 60-second Spanish sample of each top-10 lead's best video, without cloning their voice
- [ ] Get written consent before you clone any client's real voice
- [ ] Then follow [[Free Repo Offer Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Spanish Dubbing Service - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | What hardware does Voice Studio need to dub quickly? | |
| Q2 | Variant: dub into **French** for English creators targeting francophone Africa/France, or English → French for local creators? | |
| Q3 | Who posts to the Spanish channel: me or the client? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Free Repo Offer Playbook]]
