---
type: resource
idea: "[[Spanish Dubbing Service]]"
source: "[[Free Repo Offer Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, spanish-dubbing-service]
---
# Spanish Dubbing Service - Prompts

Copy-paste kit for [[Spanish Dubbing Service]], verbatim from [[Free Repo Offer Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Free Repo Offer Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Install the open-source Voice Studio project from https://github.com/debpalash/VoiceStudio on this machine so it runs locally. Read the README first and tell me in plain English what it supports (voice cloning, text to speech, languages) and what else I need for the steps below.

Then build me a Spanish dubbing workflow for a client called {CLIENT_NAME}:

1. Pick up each new video file dropped into {VIDEO_FOLDER}.
2. Transcribe the English audio and translate it into natural, conversational Spanish. Keep names, brand terms, and numbers exactly as spoken.
3. Generate the Spanish voiceover. Only use the client's cloned voice if {CONSENT_ON_FILE} is "yes". Otherwise use a stock Spanish voice and label the file "SAMPLE".
4. Line the Spanish audio up with the original video and add Spanish captions.
5. Export the finished video plus a Spanish title and description to {OUTPUT_FOLDER}, named "{CLIENT_NAME} - ES - {ORIGINAL_TITLE}".
6. Keep a running count of videos delivered this month so I know when the client hits {MONTHLY_VIDEO_LIMIT}.

Explain each step in plain English before you run it. I'm not a developer. Ask me before anything that costs money.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: find YouTube creators, coaches, and course creators in business, finance, or fitness with 10,000 to 250,000 subscribers.
Filter: keep only creators who don't already have a Spanish-language channel.
People: find the person whose title contains founder, creator, or host.
For each person return: first name, last name, title, channel name, channel URL, subscriber count, their most-viewed video from the last 12 months, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Voice Studio Leads". Skip anyone without a verified email. Do not send any emails.
```

## Cold email

```
Subject: {VIDEO_TITLE} in Spanish

Hi {FIRST_NAME},

I took {VIDEO_TITLE} and made a 60-second version in Spanish, with captions. Link here: {SAMPLE_LINK}

It's a sample voice for now. With your written OK, every video would sound like you, in Spanish.

Here's the offer: every video you've already made, dubbed into Spanish in your own voice, captioned, and posted to a Spanish channel. Up to 8 videos a month. You get a second audience from work you've already done.

Want me to do your next three so you can see how they perform?

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
