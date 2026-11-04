---
type: resource
idea: "[[Buying Intent Alerts]]"
source: "[[Free Repo Offer Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, buying-intent-alerts]
---
# Buying Intent Alerts - Prompts

Copy-paste kit for [[Buying Intent Alerts]], verbatim from [[Free Repo Offer Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Free Repo Offer Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Install the open-source Agent Reach project from https://github.com/Panniantong/Agent-Reach on a small cloud server. The README is in Chinese, so translate the setup steps for me first and tell me what each one does.

Then build a daily buying intent alert for a client called {CLIENT_NAME}, who sells {WHAT_THEY_SELL} to {WHO_THEY_SELL_TO}:

1. Every morning at 7am, search Reddit, X, YouTube, LinkedIn, and job posts for posts from the last 24 hours where someone is asking for, comparing, or complaining about {PRODUCT_CATEGORY}. Use these phrases as a starting point: {SEARCH_PHRASES}.
2. Rank the results by how clearly the person wants to buy something like this right now. Keep the top 5.
3. For each one, draft a short, helpful reply in the client's voice using {VOICE_NOTES}. No hard pitch. Never post anything yourself.
4. Separately, list any complaints about these competitors: {COMPETITORS}.
5. Send the client one email or Slack message with the 5 posts (link, quote, why it made the list, drafted reply) and the competitor complaints.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: find SaaS companies with 5 to 50 staff. Add a second tab for marketing agencies and niche ecommerce brands of the same size.
People: find the person whose title contains founder, head of growth, or marketing.
For each person return: first name, last name, title, company, website, a one-line description of what they sell, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Buying Intent Leads". Skip anyone without a verified email. Do not send any emails.
```

## Cold email

```
Subject: 5 people asked for {PRODUCT_CATEGORY} this week

Hi {FIRST_NAME},

In the last 7 days, these 5 people asked in public for something like {COMPANY_NAME}:

1. {THREAD_1_LINK} - "{THREAD_1_QUOTE}"
2. {THREAD_2_LINK} - "{THREAD_2_QUOTE}"
3. {THREAD_3_LINK} - "{THREAD_3_QUOTE}"
4. {THREAD_4_LINK} - "{THREAD_4_QUOTE}"
5. {THREAD_5_LINK} - "{THREAD_5_QUOTE}"

I can send you a list like this every morning with a reply already drafted in your voice for each one, plus whatever people are complaining about with your competitors.

Want tomorrow's list?

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
