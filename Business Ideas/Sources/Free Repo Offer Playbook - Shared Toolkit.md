---
type: resource
source: "[[Free Repo Offer Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, lead-generation, outreach]
---
# Free Repo Offer Playbook - Shared Toolkit

Steps and prompts shared by every idea from [[Free Repo Offer Playbook]]: setup, the treg lead engine and outreach. Idea-specific prompts are in each idea's *Prompts* note. Back to [[Business Ideas]]

```mermaid
flowchart LR
  A[Before you build] --> B[Pick one offer] --> C[treg lead engine] --> D[Set up the repo<br/>idea's Prompts note] --> E[Send your first 10]
```

## Before you build

- [ ] Install Claude Code and confirm it runs from your terminal
- [ ] Create an account at treg.to and connect it to Claude so it can run lead lookups for you (pay per use, no monthly seat; I'm not affiliated with them)
- [ ] Create a free GitHub account so you can star and clone the repo you pick
- [ ] Open a Google Sheet to hold your lead list
- [ ] Have a small cloud server ready for the offers that need hosting ($10 to $20 a month covers every one of them)

## Pick one offer

- [ ] Pick one idea and write the outcome you're selling in one sentence, with no mention of AI or GitHub
- [ ] Star the repo on GitHub so you can find it again
- [ ] Set up the treg lead engine, then follow the idea's Prompts note, then *Send your first 10*

## treg lead engine

treg works like “OpenRouter for agent tools”: instead of a monthly Apollo/Hunter seat, Claude makes pay-per-lookup calls for verified contact data. Setup per treg.to: tell your agent `set up treg - https://treg.to/llms.txt`. Every pull follows the same pattern: companies that show the problem → the right person → a verified email.

> [!note] Selling locally? treg's Google Maps and job-board searches can target Douala or Yaoundé too, but check how many local businesses have verified emails; WhatsApp or walking in may work better. Record what works in each idea's Test Log.

- [ ] Connect treg to Claude and ask "what can you look up with treg?" to confirm it works
- [ ] Run your repo's lead prompt on 10 records before you pull 100
- [ ] Spot-check 3 rows against the company website before you trust the list

### treg lead pull template

```
Using treg, build me a lead list.

Step 1 - Find companies: search {WHERE_TO_SEARCH} (Google Maps, job postings, tech stack lookup, or launch date) for {BUSINESS_TYPE} in {LOCATION}.
Step 2 - Filter: keep only companies with {COMPANY_SIZE} staff where {PROBLEM_SIGNAL}.
Step 3 - Find people: at each company, find the person whose title contains {TITLES}.
Step 4 - Enrich: for each person, return first name, last name, title, company, website, and a verified work email. Add a column for {PERSONALIZATION_FIELD} so I can personalize the first email.

Before you run anything, show me which treg tools you'll use and the estimated cost per record. Pull {NUMBER} records into a Google Sheet called "{SHEET_NAME}". Skip anyone without a verified email. Do not send any emails.
```

## Send your first 10

The repo is the easy part; finding clients is the hard part. Tonight pull 100 leads for the one offer you picked; tomorrow send 10 emails, each carrying something made for that lead or one question they can't answer.

- [ ] Run your repo's treg prompt tonight and confirm 100 rows landed in your sheet
- [ ] Build the sample or hook for your top 10 leads
- [ ] Send 10 personalized emails tomorrow using your repo's template
- [ ] Send the follow-up below to anyone who hasn't replied in 3 days
- [ ] Book a call with every yes and log every reply in the sheet

### Claude Code daily lead pull

```
Every weekday at 8am, using treg, pull 25 new leads that match this profile and add them to the Google Sheet "{SHEET_NAME}":

{PASTE_YOUR_TREG_LEAD_PROMPT_HERE}

Skip anyone already in the sheet. When you're done, give me a short summary: how many new leads, what the run cost, and the 3 leads most likely to buy based on company size, role, and the problem signal. Do not send any emails. I send them myself.
```
### Follow-up email

```
Subject: re: {ORIGINAL_SUBJECT}

Hi {FIRST_NAME},

Bumping this in case it got buried. The {SAMPLE_OR_QUESTION} I sent is yours to keep either way.

If {OUTCOME_IN_ONE_LINE} is worth 15 minutes, reply "yes" and I'll send over a couple of times.

{MY_NAME}
```

## My variants

%% Your adapted prompts and messages. %%
