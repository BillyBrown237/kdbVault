---
type: resource
idea: "[[Call Scorecards]]"
source: "[[Local Business Repo Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, call-scorecards]
---
# Call Scorecards - Prompts

Copy-paste kit for [[Call Scorecards]], verbatim from [[Local Business Repo Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Local Business Repo Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Install the open-source WhisperX speech-to-text tool from https://github.com/m-bain/whisperX. Use a rented cloud GPU if this machine doesn't have one, and pick the cheapest option. If speaker labeling (diarization) needs a Hugging Face token, walk me through getting one and store it in a .env file.

Then build a weekly call scorecard for a client called {CLIENT_NAME}:

1. Pick up every call recording dropped into {RECORDINGS_FOLDER} this week.
2. Transcribe each call with speaker labels so I can tell the rep from the caller.
3. For each call, score: did it book (yes or no), was there an upsell opportunity from {UPSELL_LIST}, was it offered, and one specific coaching note for the rep.
4. Roll it up into a one-page weekly scorecard: total calls, booking rate, missed upsells, and a short section per rep with their booking rate and top coaching note.
5. Save it as a PDF named "{CLIENT_NAME} - Call Scorecard - {WEEK}" and email it to {CLIENT_EMAIL}.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: search job postings on Indeed and LinkedIn for "customer service representative", "CSR", or "dispatcher" at home services companies (HVAC, plumbing, electrical, roofing) and auto repair shops with 10 to 50 employees.
People: at each company, find the owner or general manager.
For each person return: first name, last name, title, company, website, main phone number, the job title they're hiring for, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "WhisperX Leads". Skip anyone without a verified email.
```

## Cold email

```
Subject: I called {BUSINESS_NAME} yesterday

Hi {FIRST_NAME},

I called your main line yesterday at {TIME} as a mystery shopper and scored the call. Scorecard attached.

Short version: your team was friendly, but {WHAT_WAS_MISSED}. That's a call that should have booked.

I send owners a scorecard like this every week for every recorded call: booking rate, missed upsells, and one coaching note per rep. Your team gets better every week, and you finally know which calls are costing you money.

Want me to run it on last week's recordings so you can see the full picture?

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
