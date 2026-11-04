---
type: resource
source: "[[Local Business Repo Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, lead-generation, outreach, local-business]
---
# Local Business Repo Playbook - Shared Toolkit

Steps and prompts shared by every idea from [[Local Business Repo Playbook]]. Idea-specific prompts are in each idea's *Prompts* note. Back to [[Business Ideas]]

```mermaid
flowchart LR
  A[Before you build] --> B[Pick one repo] --> C[treg in 10 minutes] --> D[Set up the repo<br/>idea's Prompts note] --> E[The 30-minute send]
```

## Before you build

- [ ] Install Claude Code and confirm it runs from your terminal
- [ ] Create a free account at treg.to and add the treg MCP to Claude (Settings, Connectors, add custom connector, paste https://treg.to/mcp)
- [ ] Create a GitHub account so you can star and clone the repo you pick
- [ ] Rent the smallest cloud server you can find for the repos that need one (most offers here run on $10 to $30 a month)
- [ ] Open a Google Sheet to hold your lead list

## Pick one repo

Don't build all eight. Pick one or two and go deep. If nothing jumps out, the source suggests [[Customer Win-Back Emails]]: you win back customers the business already has.

- [ ] Pick one repo and write the outcome you're selling in one sentence, with no mention of AI or GitHub
- [ ] Star the repo on GitHub so you can find it again
- [ ] Learn treg, then follow the idea's Prompts note, then *Send your first 10*

## treg in 10 minutes

Pay per lookup instead of a $100/month Apollo seat. treg covers Google Maps searches (with ratings and review counts), Indeed and LinkedIn job posts, recent Instagram posts, website tech stacks (to spot Shopify stores), Amazon product pages and verified work emails. Most lookups cost from a fraction of a cent to a few cents (source).

Every pull: find companies that show the problem → the right person → a verified email.

> [!note] Selling locally? treg's Google Maps and job-board searches can target Douala or Yaoundé too, but check how many local businesses have verified emails; WhatsApp or walking in may work better. Record what works in each idea's Test Log.

- [ ] Connect treg to Claude and ask "what can you look up with treg?" to confirm it's working
- [ ] Run your repo's lead prompt for 10 test records before you pull 100
- [ ] Spot-check 3 rows against the company website before you trust the list

### treg lead pull template

```
Using treg, build me a lead list.

Step 1 - Find companies: search {WHERE_TO_SEARCH} (Google Maps, job postings, Instagram, or a tech stack lookup) for {BUSINESS_TYPE} in {LOCATION}.
Step 2 - Filter: keep only companies where {PROBLEM_SIGNAL}.
Step 3 - Find people: at each company, find the person whose title contains {TITLES}.
Step 4 - Enrich: for each person, return first name, last name, title, company, website, city, and a verified work email. Add a column for {PROOF_FIELD} so I can personalize the email.

Before you run anything, show me which treg tools you'll use and the estimated cost per record. Pull {NUMBER} records into a Google Sheet called "{SHEET_NAME}". Skip anyone without a verified email. Do not send any emails.
```

## Send your first 10

Tonight pull 100 leads; tomorrow send 10 cold emails, each with proof attached (a review count, a dead-feed screenshot, a scorecard, a voicemail, a demo video, a redone image or a rewritten teaser). Ten emails with proof beat a thousand without it.

- [ ] Run your repo's treg prompt tonight and confirm 100 rows landed in your sheet
- [ ] Build the proof asset for your first 10 leads
- [ ] Send 10 personalized emails tomorrow using your repo's template
- [ ] Send the follow-up below to anyone who hasn't replied in 3 days
- [ ] Log every reply and book a call with anyone who says yes

### Claude Code daily lead pull

```
Every weekday at 8am, using treg, pull 25 new leads that match this profile and add them to the Google Sheet "{SHEET_NAME}":

{PASTE_YOUR_TREG_LEAD_PROMPT_HERE}

Skip anyone already in the sheet. When you're done, give me a short summary: how many new leads, what the run cost, and the 3 leads that look most likely to buy based on company size, role, and the problem signal. Do not send any emails. I send them myself.
```
### Follow-up email

```
Subject: re: {ORIGINAL_SUBJECT}

Hi {FIRST_NAME},

Bumping this in case it got buried. The {PROOF_ASSET} I sent is yours to keep either way.

If {OUTCOME_IN_ONE_LINE} is worth 15 minutes, reply "yes" and I'll send over a couple of times.

{MY_NAME}
```

## My variants

%% Your adapted prompts and messages. %%
