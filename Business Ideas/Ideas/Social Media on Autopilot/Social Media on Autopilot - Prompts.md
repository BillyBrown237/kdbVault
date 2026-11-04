---
type: resource
idea: "[[Social Media on Autopilot]]"
source: "[[Local Business Repo Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, social-media-on-autopilot]
---
# Social Media on Autopilot - Prompts

Copy-paste kit for [[Social Media on Autopilot]], verbatim from [[Local Business Repo Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Local Business Repo Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Deploy the open-source Postiz social media scheduler from https://github.com/gitroomhq/postiz-app for me using Docker on one small cloud server. I'll host every client on this same instance, so set it up with a separate workspace per client. Credentials go in a .env file, never in code.

Then build a monthly content workflow for a client called {CLIENT_NAME}:

1. Read everything I give you about the business: {WEBSITE_URL}, {GOOGLE_REVIEWS_OR_NOTES}, and their last 10 posts if they have any.
2. Write a one-page voice guide: how they talk, what they sell, who they serve, and words to avoid.
3. Draft {POST_COUNT} posts for next month (between 12 and 16), mixing customer stories from their reviews, behind-the-scenes, offers, and quick tips. Each post gets a caption, an image idea, and the platforms it goes to.
4. Put every post in a Google Sheet for client approval with columns: date, platform, caption, image idea, status.
5. Once I mark posts approved, schedule them in Postiz.
6. At the end of the month, pull performance for every post and write a one-page report: top 3 posts, bottom 3, and what to do more of next month.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: search Google Maps for med spas, gyms, real estate agents, and restaurants in {CITY} rated 4.5 stars or higher.
Filter: find each business's Instagram account and pull its recent posts. Keep only businesses whose most recent post is 60 or more days old.
People: at each business, find the owner or marketing manager.
For each person return: first name, last name, title, business name, Instagram handle, date of last post, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Postiz Leads". Skip anyone without a verified email.
```

## Cold email

```
Subject: your Instagram since {LAST_POST_MONTH}

Hi {FIRST_NAME},

Screenshot attached. {BUSINESS_NAME}'s last Instagram post was {DAYS_SINCE_POST} days ago, and your reviews say customers love you. That's a gap.

I wrote three posts for you in your voice. They're below. Use them if you like them.

{SAMPLE_POST_1}

{SAMPLE_POST_2}

{SAMPLE_POST_3}

If you want 12 to 16 of these every month, scheduled for you, plus a short report on what's working, I can have it running this week. Worth a quick chat?

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
