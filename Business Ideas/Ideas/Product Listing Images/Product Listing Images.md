---
type: business-idea
idea: Product Listing Images
summary: "Listing images that sell, with the product shown exactly as it is."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Per project
category: Ecommerce
tool: ComfyUI
repo: https://github.com/Comfy-Org/ComfyUI
license: "GPL-3.0"
src_setup_usd: 
src_monthly_usd: 
src_price: "$750 per 7-image set"
delivery_cost: "A few dollars of GPU time per set"
source: "[[Local Business Repo Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, product-listing-images, ecommerce]
---
# Product Listing Images

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Listing images that sell, with the product shown exactly as it is.

> [!warning] 4 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Local Business Repo Playbook]] · prompts in [[Product Listing Images - Prompts]] · my tests in [[Product Listing Images - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | A 7-image listing set per product: main white-background image, 3 lifestyle scenes and 3 infographics, built from the client's real product photos in about 48 hours. |
| Who buys (source's target) | Shopify and Amazon brands with 10+ products and weak images. Contact: founder, owner, ecommerce manager. |
| Source's price (USD, YouTuber pitch) | $750 per 7-image set |
| Source's target math (not a result) | 10 sets = $7,500/mo in project revenue |
| Delivery cost (source) | A few dollars of GPU time per set |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | Redo the main image of their weakest product for free and send it side by side with the current one. |
| Repo | https://github.com/Comfy-Org/ComfyUI |
| License | GPL-3.0 |

## How it works

ComfyUI is the most popular open-source AI image studio. On a rented GPU, you build one reusable workflow: 3–5 real product photos plus the top 5 selling points in, 7 images at 2000×2000 out, saved per brand and product so the next product takes minutes.

## Why it could work

Accuracy is what brands struggle with, so “your product exactly as it is” beats generic AI images. Brands launching 5–7 products a month can be repeat buyers.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~143.5k stars, license GPL-3.0. Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ **Accuracy is the product.** Throw out any image that changes the product's shape, colour, label or size (source).
- [ ] ⚠️ Check each AI model's license for commercial use before using it for clients; ComfyUI is GPL-3.0, but the models you load have their own licenses.
- [ ] ⚠️ Shut the rented GPU down when idle, or the cost stops being “a few dollars” (source prompt).
- [ ] ⚠️ Amazon has strict main-image rules (pure white background).

## Getting started (from the source)

- [ ] Have Claude Code set up ComfyUI on a rented GPU and build the 7-image workflow from one product (see [[Product Listing Images - Prompts]])
- [ ] Compare every output to the real product and throw out anything that changes its shape, color, or label
- [ ] Pull 100 brands with weak listings
- [ ] Redo the main image for each of your top 10 leads and send it free
- [ ] Then follow [[Local Business Repo Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Product Listing Images - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Test it on product photos from a shop I'm already building for a client (with their OK)? | |
| Q2 | Local buyers: Douala/Yaoundé brands selling on Instagram, Jumia or WhatsApp catalogues? | |
| Q3 | My per-set price in FCFA? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Local Business Repo Playbook]]
