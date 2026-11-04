---
type: resource
idea: "[[Product Listing Images]]"
source: "[[Local Business Repo Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, product-listing-images]
---
# Product Listing Images - Prompts

Copy-paste kit for [[Product Listing Images]], verbatim from [[Local Business Repo Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Local Business Repo Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Set up the open-source ComfyUI image studio from https://github.com/Comfy-Org/ComfyUI on a rented cloud GPU. Pick the cheapest option that runs it well, and shut the GPU down when I'm not using it so I'm not paying for idle time.

Then build me a repeatable 7-image listing workflow:

1. Input: 3 to 5 real photos of one product from {PRODUCT_PHOTO_FOLDER}, plus the product's top 5 selling points from {LISTING_URL}.
2. The product must look exactly like the real product in every image: same shape, color, label, and size. Never invent features or text on the packaging.
3. Output 7 images at 2000 x 2000 pixels:
   - Image 1: main image on a pure white background (Amazon's main image rules).
   - Images 2 to 4: lifestyle scenes showing the product in use by {TARGET_CUSTOMER}.
   - Images 5 to 7: infographics, one selling point each, with short readable text.
4. Save the set to a folder named "{BRAND_NAME}/{PRODUCT_NAME}" and save the workflow so I can rerun it on the next product in minutes.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me two lead lists.

List one: ecommerce brands whose website runs on Shopify (use a tech stack lookup) and sells 10 or more products.
List two: Amazon brands with 10 or more products where the listings have fewer than 7 images or white-background-only images.
People: title contains founder, owner, or ecommerce manager.
For each person return: first name, last name, title, brand, website or Amazon storefront link, the product with the weakest images, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 50 records per list into a Google Sheet called "ComfyUI Leads" with one tab per list. Skip anyone without a verified email.
```

## Cold email

```
Subject: redid your {PRODUCT_NAME} main image

Hi {FIRST_NAME},

I took your {PRODUCT_NAME} listing and redid the main image for free. It's attached, side by side with your current one.

Your product's in it exactly as it is. Same shape, same label, no AI weirdness. That's the whole point.

I make 7-image listing sets (lifestyle scenes plus infographics) built from your real product photos, turned around in about 48 hours. It's $750 per product.

Got a launch coming up? Want me to do the first set?

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
