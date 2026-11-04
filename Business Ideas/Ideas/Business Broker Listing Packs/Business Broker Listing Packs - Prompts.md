---
type: resource
idea: "[[Business Broker Listing Packs]]"
source: "[[Local Business Repo Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, business-broker-listing-packs]
---
# Business Broker Listing Packs - Prompts

Copy-paste kit for [[Business Broker Listing Packs]], verbatim from [[Local Business Repo Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Local Business Repo Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Clone Anthropic's open-source financial services repo from https://github.com/anthropics/financial-services and install its finance agents and skills into Claude Code on this machine. Tell me which skills are relevant to preparing a business-for-sale listing.

Then build me a listing pack workflow for business brokers:

1. Input: the broker's intake notes and financials for one business in {INPUT_FOLDER} (P&L, balance sheet, add-backs, owner notes).
2. Draft the marketing package: business overview, products and customers, operations, financial summary with adjusted earnings, growth opportunities, and reason for sale.
3. Draft a one-page blind teaser that never reveals the business name, exact location, or anything else that would identify it.
4. Build a target buyer list: 20 likely strategic and financial buyer types, with one sentence on why each is a fit.
5. Flag every number you couldn't verify from the source documents instead of guessing.
6. Save all three as editable documents in a folder named "{LISTING_CODE_NAME}".

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: search Google Maps for "business broker" and "M&A advisor" in {STATE_OR_REGION}.
People: use a people search to find each firm's brokers and M&A advisors.
For each person return: first name, last name, title, firm, website, the URL of one live listing or teaser on their website, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Broker Leads". Skip anyone without a verified email.
```

## Cold email

```
Subject: rewrote your {LISTING_NAME} teaser

Hi {FIRST_NAME},

I took your live teaser for {LISTING_NAME} and rewrote it. It's attached. No cost, and use it if it's better.

I build full listing packs for brokers: the marketing package, the blind teaser, and a target buyer list. You review and make small edits instead of writing from scratch, and your listings go to market in days instead of weeks.

It's $1,000 per listing. Want me to do the next one you sign?

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
