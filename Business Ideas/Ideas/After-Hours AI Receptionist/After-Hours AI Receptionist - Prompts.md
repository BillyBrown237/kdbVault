---
type: resource
idea: "[[After-Hours AI Receptionist]]"
source: "[[Local Business Repo Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, after-hours-ai-receptionist]
---
# After-Hours AI Receptionist - Prompts

Copy-paste kit for [[After-Hours AI Receptionist]], verbatim from [[Local Business Repo Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Local Business Repo Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Build me an after-hours AI receptionist using the open-source Pipecat framework from https://github.com/pipecat-ai/pipecat, hosted on a small cloud server. Use a phone provider like Twilio for the number. I'll paste all API keys into a .env file. Never hardcode them.

The receptionist works for {CLIENT_NAME}, a {BUSINESS_TYPE} in {SERVICE_AREA}. It answers only between {CLOSE_TIME} and {OPEN_TIME} on weekdays and all day on weekends.

On every call it must:
1. Greet the caller as {CLIENT_NAME}'s after-hours line.
2. Qualify: name, callback number, address, what's wrong, and whether it's an emergency.
3. If it's an emergency matching {EMERGENCY_RULES}, transfer the call or text {ON_CALL_PHONE} immediately.
4. If it's not an emergency, book the first open slot from {BOOKING_SYSTEM_OR_CALENDAR}.
5. Never quote a price or promise an arrival time it can't confirm.
6. After the call, text the owner at {OWNER_PHONE} a 3-line summary, and text the caller a confirmation of what happens next.
7. Log every call to a Google Sheet with time, caller, issue, outcome, and call length in minutes so I can bill minutes at cost.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: search Google Maps for plumbers, HVAC companies, garage door repair, locksmiths, and towing companies in {METRO_AREA}.
Filter: keep only businesses whose listed hours are not 24/7.
People: at each business, find the owner or operations manager.
For each person return: first name, last name, title, business name, main phone number, listed hours, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Pipecat Leads". Skip anyone without a verified email.
```

## Cold email

```
Subject: I called you at 9 PM

Hi {FIRST_NAME},

I called {BUSINESS_NAME} last night at 9 PM, the way a customer with a {EMERGENCY_EXAMPLE} would. Here's what I got: {WHAT_HAPPENED}.

If that caller had a real emergency, they hung up and called the next {BUSINESS_TYPE} on Google. Every one of those is a job you never knew you lost.

I set up an after-hours receptionist that answers every call, books the job or escalates real emergencies to your on-call tech, and texts you a summary. You stop losing nights and weekends to whoever picks up first.

Want to hear it? I'll set up a demo number trained on your business so you can call it yourself.

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
