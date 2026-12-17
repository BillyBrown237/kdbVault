---
type: resource
idea: "[[Pinterest Recipe Affiliate Site]]"
source: "[[Pinterest Affiliate with Meta Muse]]"
created: 2026-11-14
tags: [business-idea, prompts, pinterest-recipe-affiliate-site]
---
# Pinterest Recipe Affiliate Site - Prompts

Copy-paste kit for [[Pinterest Recipe Affiliate Site]], verbatim from the free resources of [[Pinterest Affiliate with Meta Muse]] (Skool community). Replace every `[PLACEHOLDER]` before running.

> [!note] Written for Meta Muse, which isn't available in Cameroon. The prompts are plain English and work with any agent that can browse (Claude with a browser, for example). Adapt them under *My variants* and keep the originals intact.

> [!warning] Two fixes before using them as-is
> - Prompt 1 asks for 9:16 (1080×1920) pins. Pinterest recommends 2:3 (1000×1500) for image pins; test both.
> - Prompt 2 asks for 5–10 repins a day from a logged-in agent. Daily automated activity from a foreign cloud browser risks a spam suspension; start low.

## How to use them (from the source)

1. Sign up for Meta Muse at muse.ai (free plan) and get the app on your phone too. Everything happens in your Main chat.
2. Make your Pinterest account first: Pinterest → Add account → Create a free business account (a business account gives you analytics).
3. Paste Prompt 1 into Muse's main chat. Research takes about 25-30 minutes. Read the plan it gives you, then say "yeah, let's go on with it".
4. Upload the logo and banner it makes: Pinterest → the arrow (top right) → Settings → Edit profile → Photo "Change", then the pencil on your profile → Change cover. Name your boards like searches ("15-Minute Dinners", not "My brownie recipe").
5. Say "show the login box for Pinterest" and sign in inside the box (it goes to Muse's secure storage, never the chat). Then send Prompt 2.
6. Build your website with Prompt 3. It takes 45 minutes to 2 hours, so go back and forth until you like it. Download the HTML/site folder and drop it on app.netlify.com/drop (free hosting).
7. Join Amazon Associates (affiliate-program.amazon.com) with your Amazon shopping account. Answer NO to the "children under 13" question. You need 3 sales in your first 180 days (you can reapply).
8. Turn on the SiteStripe "Get link" bar, copy affiliate links for the products in your recipes and paste them into Muse with Prompt 4.
9. Set up your weekly plan with Prompt 5, then approve it every Sunday. Be patient: Pinterest takes about a month before views come in.

## Prompt 1: Launch your Pinterest

```
I'm launching a Pinterest account called [YOUR ACCOUNT NAME] in the [YOUR NICHE] niche: [WHAT YOUR PINS ARE ABOUT, e.g. quick, easy, highly visual recipes for busy home cooks]. My website is [YOUR WEBSITE]. Do this in order, and show me each part before moving on.
1. RESEARCH MY NICHE: Research my niche on Pinterest right now. Find the top 10 accounts that are growing, what they post, how often, and which pins get the most saves and clicks. Find what people search most in the US (Pinterest search suggestions and Pinterest Trends), what's trending this season, and which pin styles stop the scroll. Give me a short summary of what's working and the gaps I can win.
2. MY BRAND: Based on the research, create my brand style: 3-4 colors, 2 fonts and the overall look. Then create my logo (square, 1000x1000, easy to read as a small circle), my banner (1920x1080) and my bio (under 160 characters, with my main keywords and a reason to follow).
3. MY 8 BOARDS: Create 8 starting boards that match what people search for most in my niche. For each board, give me a keyword-rich name, a description with the search terms people use, and a cover image in my brand style.
4. MY POSTING STRATEGY: Build a strategy to post 3 pins a day: the best 3 times to post for a US audience, which board each pin goes to (rotating across all 8 boards), the mix of pin types across the week, how to write pin titles and descriptions with keywords, and how to never repeat the same angle within 2 weeks.
5. MY PIN STYLE: Every pin is vertical 9:16 (1080x1920) and highly visual: the [PRODUCT / FINISHED DISH] fills most of the pin, the title in big bold text in a box in the middle, at most one short extra line, my website at the bottom, my brand colors and fonts, no clutter. Make 3 sample pins so I can approve the style.
6. FIRST WEEK: Once I approve the style, create my first 7 days of pins (21 total). Each gets a title, a keyword description, its board, its posting time and a link to its page on my website.
Don't post, publish or change anything on my Pinterest account until I review it and reply "approved".
```

## Prompt 2: After it's logged in

```
Off of your research, continue to set up proper boards, make sure to repin [5-10] pins a day, and also create [3] brand new pins for my account. Ask me before you publish or schedule anything.
```

## Prompt 3: Build your website (Netlify)

```
Build a [recipe] website for my Pinterest brand [YOUR BRAND] (pinterest.com/[YOUR HANDLE]). Every pin I post will link to its own page on this site, and you will publish a new page here for every new pin. Use the same brand colors, fonts and logo you made for my Pinterest. Don't buy anything or sign me up for any paid tools. Before you build anything, show me the site plan and a design preview of the homepage and one recipe page for approval.
1. HOW THE SITE IS BUILT AND PUBLISHED (NETLIFY): A plain static website (HTML, CSS, JavaScript and images in one folder, index.html at the top, no build step, no server, no database) hosted on Netlify's free plan at [YOUR DOMAIN, or the free Netlify address]. Every recipe gets its own folder with an index.html, so it has a real address like [domain]/recipes/[recipe-name]/ (no # links). Include a 404 page, a sitemap.xml and a robots.txt. Keep one master copy of the whole site folder: Netlify replaces the entire site with whatever you upload, so every upload must include every older page. Publish once a week, all the approved recipes in one upload. Mobile first, compressed WebP images with alt text.
2. PAGES THE SITE NEEDS: Homepage (logo, short welcome, newest and most popular recipes, my 8 categories, email signup); 8 category pages that match my 8 Pinterest boards; an all-recipes page with search and filters (meal type, cook time, dietary needs, cooking method); About; Contact; Privacy policy, terms of use and an affiliate disclosure page.
3. WHAT EVERY RECIPE PAGE MUST INCLUDE: the title (matching the pin and what people search), a big hero photo, a "Jump to Recipe" button, a 2-3 sentence intro, prep/cook/total time, servings, ingredients with exact amounts and a servings switch, numbered steps, tips and swaps, storage and reheating, safe cooking temperatures and an allergen note, estimated nutrition, a "Tools I used" section with my Amazon Associates links (tracking ID: [YOUR TRACKING ID], marked sponsored), the line "As an Amazon Associate I earn from qualifying purchases.", a printable recipe card, the pin image with a Pinterest Save button, a short FAQ and 3-6 related recipes.
4. BEHIND THE SCENES (SEO + PINTEREST): schema.org Recipe data on every recipe page (for Rich Pins and Google), Open Graph tags, a unique title and meta description on every page, a spot for my Pinterest domain verification code, links to my Pinterest, and free Google Analytics.
5. HOW YOU PUBLISH EACH WEEK: after I reply "approved", add the week's pages to the master folder, update the categories, search and sitemap, check every link and that the Amazon links carry my tracking ID, upload the whole folder to Netlify, confirm every new page loads on a phone, and only then schedule the pins (each one linking to its own page). Keep a running list of every page, its link, its pin and the date it went live.
Start with 8 recipes, one for each category, so no page launches empty. Don't publish anything until I reply "approved".
```

## Prompt 4: Add your Amazon links

```
For the recipe about [RECIPE NAME], paste this in: [YOUR AMAZON AFFILIATE LINK] ([WHAT THE PRODUCT IS, e.g. sliced carrots / air fryer]). Put it in the "Tools I used" / ingredients section, mark it as sponsored, and keep the Amazon Associates disclosure line on the page. From now on, when you plan a week, tell me which products you want links for and I'll grab them.
```

## Prompt 5: Your weekly plan

```
Every [SUNDAY] at [TIME], send me next week's Pinterest plan: the [7-14] recipes you want to publish, the pins for each day (Monday through Sunday), any repins, and the Amazon products you want links for. Don't publish or schedule anything until I reply "approved". Once I approve, build everything, publish the recipes to my website, schedule the pins, and tell me when it's done and live.
```

## My variants

%% Your adapted versions (Claude instead of Muse, French niche, Next.js site, etc.). Claude: never overwrite this section. %%
