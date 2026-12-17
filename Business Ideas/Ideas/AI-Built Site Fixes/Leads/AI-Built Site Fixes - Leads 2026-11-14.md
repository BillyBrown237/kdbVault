---
type: resource
idea: "[[AI-Built Site Fixes]]"
date: 2026-11-14
created: 2026-11-14
tags: [business-idea, leads, ai-built-site-fixes]
---
# AI-Built Site Fixes - Leads 2026-11-14

Prospects found on Saturday 14 November 2026. Back to [[AI-Built Site Fixes - Leads|all leads]] · results in the [[AI-Built Site Fixes - Test Log]].

> [!info] How these were checked
> L1 and L2 were verified in Chrome (the HTML the server sends compared with the rendered page). The others were checked only with a text fetch that does not run JavaScript, so confirm them in a browser before messaging.

## Qualified

| # | Site | Owner | Built with | What the check found | Where the owner said it | Status |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | [disruptorconfessions.com](https://disruptorconfessions.com/) | John Ayers, host of the filmed podcast Disruptor Confessions | Replit, replacing WordPress | **Verified in Chrome 2026-11-14.** The HTML the server sends is 4 KB with 0 words of content, 0 links and no H1; the 513 words, 43 links and the H1 only appear after JavaScript runs. Fine already: title, description, social tags, one structured-data block, sitemap with 30 URLs, robots.txt. Contact: /contact page, LinkedIn company page, X @DisruptConfess | [Replit forum, 2025-08-23](https://replit.discourse.group/t/hey-replit-community-grateful-to-be-here/6780) | Verified. Ready to message |
| L2 | [podcast.thekamclub.com](https://podcast.thekamclub.com/) | Warwick Brown, The KAM Club Podcast | Replit | **Verified in Chrome 2026-11-14.** The HTML the server sends is under 4 KB with 0 words of content, 0 links, no H1 and no structured data; the 782 words, 40 links and structured data only appear after JavaScript runs, and then there are two H1s. Fine already: title, description, social tags, sitemap with 77 URLs, robots.txt. Contact: LinkedIn company page (kam-club), Instagram, YouTube @kamcoach | [Replit forum, 2025-07-22](https://replit.discourse.group/t/how-to-create-an-automated-podcast-website-with-replit/6034) | Verified. Ready to message |
| L4 | [eateryhealth.com](https://eateryhealth.com/) | The YouTuber behind [[Pinterest Affiliate with Meta Muse]] | AI-built (builder not confirmed) | Returns navigation and a tagline but no recipes or articles, and tells visitors to enable JavaScript to use the food library | His video ([[Pinterest Affiliate with Meta Muse]]) | To verify by hand: Claude's browser check timed out twice on 2026-11-14. Never contacted |

## Maybe

| # | Site | Owner | Built with | What the check found | Why only maybe |
| --- | --- | --- | --- | --- | --- |
| L3 | [alpine.vc](https://alpine.vc/) | Ed Suh, Alpine Ventures | Lovable ([Lovable blog, 2025-01-22](https://lovable.dev/blog/2025-01-23-how-a-venture-capitalist-rebuilt-his-website-and-internal-data-platform-with-lovable)) | Description is the same two words as the title; no canonical; no page content returned | A venture firm doesn't depend on search traffic, so the defect costs him little |

## Checked, not a fit

| Site | Built with | Why not |
| --- | --- | --- |
| [kimdoyal.com](https://kimdoyal.com/) | Lovable | Title, description, canonical, H1 and about 500–600 words of content all present. Only structured data missing. She builds AI tools for clients herself |
| [revenueoptimization.io](https://revenueoptimization.io/) | Lovable, hosted on Cloudflare | Content, H1, canonical and social tags all present. Only structured data missing; description is long |
| [helloaria.in](https://helloaria.in/) | Bolt | A startup run by a company (Realityrift Innovations), not a solo creator. Content present. Its canonical points to helloaria.io while its links use helloaria.in |

## First messages

%% Written by Claude from the verified findings. Rewrite in your own voice before sending. %%

**L1, John Ayers** (send through disruptorconfessions.com/contact)

```text
Hi John,

I read your Replit forum post about moving Disruptor Confessions off WordPress, and had a look at the result.

One thing worth knowing: the HTML your server sends for the homepage contains no content at all. No headline, no text, no links to your episodes. All of it (about 500 words and 40 links) is added by JavaScript afterwards. Google can cope with that, slowly. Crawlers that don't run JavaScript, which includes most AI assistants, get a blank page.

Your titles, descriptions and sitemap are fine, so it's one fixable problem, not a rebuild.

I'm a frontend developer and this is the kind of thing I fix. If you'd like, I'll send a one-page write-up of what I found and how I'd fix it. Free, no obligation.

Billy Brown
```

**L2, Warwick Brown** (send through LinkedIn)

```text
Hi Warwick,

I read your Replit write-up of the KAM Club podcast site. Nice build, and the sitemap with all 77 pages is right.

One thing your Replit briefing doesn't tell you: the schema markup and the content only exist after JavaScript runs. The HTML your server actually sends has no headline, no text, no episode links and no structured data. Google can cope with that, slowly. Crawlers that don't run JavaScript, which includes most AI assistants, get a blank page. The homepage also ends up with two H1 headings.

I'm a frontend developer and this is the kind of thing I fix. If you'd like, I'll send a one-page write-up of what I found and how I'd fix it. Free, no obligation.

Billy Brown
```
