---
type: resource
created: 2026-11-12
tags: [resource, claude-skills, ai-influencer, ai-video]
---
# influencer-clawic

Third-party Claude skill **Influencer** by clawic ([github.com/clawic/skills](https://github.com/clawic/skills), folder `skills/influencer`, MIT, see `LICENSE.txt`). Version 1.0.0, downloaded 2026-11-12 at commit `f825206` (2026-07-27). The files in this folder are an unchanged copy: plain Markdown only, no scripts (the only command is an example ElevenLabs `curl` in `voice.md`).

Install command: `npx -y skills add clawic/skills --skill influencer --agent claude-code`. It copies the skill to `./.claude/skills/influencer` of the folder you run it from (project scope). Add `-g` to install it for all projects (`~/.claude/skills`).

Goal: use it as the starting point for an **AI influencer that looks like Aniki** (digital twin), improved with the stronger parts of [[dramas-ia]].

## What's in it

| File | Covers |
| --- | --- |
| `SKILL.md` | Workspace layout (`~/influencers/<slug>/`), persona checklist, consistency rules, daily flow, tool config |
| `persona.md` | Identity template, niche matrix, 8 reference-image variations, what may / may never change |
| `image-gen.md` | IP-Adapter / InstantID, LoRA training, face swap, prompt structure, QC checklist, batch flow |
| `video-gen.md` | Talking head (HeyGen, D-ID), image-to-video, platform specs, batch production |
| `voice.md` | ElevenLabs cloning, voice settings, loudness pipeline, script style |
| `content.md` | Content pillars, caption templates, hashtags, calendar, posting frequency, analytics |
| `platforms.md` | TikTok, Instagram, YouTube, X: formats, tactics, AI disclosure labels |
| `monetization.md` | Creator funds, affiliates, sponsored rates, digital products, media kit |
| `compliance.md` | Disclosure (FTC, EU AI Act), likeness rules, sponsored content, records to keep |

## Comparison with dramas-ia

| Area | influencer (clawic) | dramas-ia | Verdict |
| --- | --- | --- | --- |
| Scope | Whole business: persona, content, platforms, money, law | One format, done in depth: scripted vertical episodes | Complementary: keep the influencer's breadth, import the drama's depth |
| Workflow with the user | Checklists, no questions step, no validation point | 3 questions, then one pilot pack to validate, then batches | Import the drama's flow |
| Face / character prompts | One generic line: `[age] [ethnicity] … 4K` | Two-step: passport-style identity photo, then three-panel sheet with that photo as reference; precise skin tone, "no skin smoothing, no skin lightening" | Drama is far better, and it matters most for a dark-skinned face |
| Reference naming | `face-ref-1.png` in a folder | Stable `@face_`, `@char_`, `@loc_` names reused in every prompt | Import the drama's naming |
| Video prompts | One-line image-to-video prompt, 4–16 s tools | 30 s clips, second-by-second shots, REFERENCES / LOOK / SOUND / KEEP CONSISTENT, clip-to-clip continuity table | Import the drama's format |
| Hook | Text hooks ("Stop doing X wrong…") | Visual 3-second hook, sound-off test, 8 cliffhanger types | Import for every video; text hooks stay for captions |
| Voice | ElevenLabs clone, settings, loudness | French pronunciation pitfalls, no accent requests, no generated music | Merge both |
| Locations | "settings" in one line | Recurring locations with anchor prompts | Import |
| Quality check | Per-image and per-video checklists | Pre-delivery check incl. prompt timing | Merge |
| Business side | Niches, calendar, analytics, monetization, media kit | None | Keep from influencer |
| Market | US-centric: USD, ET posting times, FTC, Amazon Associates | West African francophone settings, names, codes | Adapt to Cameroon and Aniki's audience |
| Ethics | Disclosure rules, but also "Avoiding detection" sections | Red lines (real people, minors, violence) | Remove the evasion sections, merge the red lines |

## Problems found in the influencer skill

1. **It assumes a fictional face.** `compliance.md` says faces should have "no resemblance to real people" and `persona.md` says never claim to be a real person. A twin of Aniki is a real person's likeness used with his own consent: the skill needs a *self-likeness* mode (references from real photos of him, consent recorded, disclosure worded as "AI version of Aniki", training photos kept private).
2. **"Avoiding Detection" sections** in `image-gen.md` and `video-gen.md` teach hiding AI content, which contradicts `compliance.md` and platform labelling rules. Remove them; keep "look natural" advice that doesn't aim to deceive.
3. **Generic image prompts.** No skin-tone precision, no anti-smoothing / anti-lightening line: models tend to lighten and smooth dark skin, so the twin would drift away from his real face.
4. **Outdated tools and specs** (to verify before rewriting): Runway Gen-3 / Pika 2.1 / 4–10 s clips; YouTube Shorts listed as 60 s max (Shorts have allowed up to 3 min since late 2024); Reels listed as 90 s; "TikTok Creator Fund" (replaced by the Creator Rewards Program). No mention of Seedance or the tools Aniki already uses.
5. **US-only money and timing.** Rates in USD, ET posting times, Amazon Associates. For the vault, prices go in FCFA, and creator-fund eligibility for a Cameroon-based account must be checked per platform.
6. **Workspace outside the vault.** It writes to `~/influencers/`; in kdb this belongs in a project folder (or a Business Idea first).
7. **No series format.** Content is single posts; nothing on recurring formats or episodes, which is where the drama skill's hook / cliffhanger engine pays off.

## Proposed improved skill (to discuss)

Working name: **influencer-twin** (French + English).

- **Step 0, three questions**: niche, main platform(s), language(s) of the content (FR, EN or both).
- **Twin anchors** (from dramas-ia): `@face_aniki` built from real photos rather than a generated face; then `@char_aniki` three-panel sheets, one per signature outfit; recurring locations as `@loc_…` anchor prompts.
- **Optional LoRA** trained on 20–50 of his own photos, for photo consistency.
- **Voice**: clone of his own voice (FR and EN), with the drama's pronunciation rules.
- **Pilot pack, single validation point**: identity note, anchors, one week of content (3 short videos with full timed prompts + captions), then batches.
- **Formats**: talking head, lifestyle b-roll, and a recurring *series* format using the drama's hook and cliffhanger rules.
- **Business**: content pillars, calendar, analytics and monetization kept from clawic, localised (FCFA, local brands, posting times in Africa/Douala).
- **Compliance**: disclosure on every post, consent record for his own likeness, no evasion of AI detection, the drama's red lines.

## Decisions (2026-11-12)

The influencer is **Naya**, a female version of Aniki's face, openly AI: see [[Naya AI Influencer]]. Niche: eating well, home and routines, women's money tips, fun videos. English on Instagram, French on TikTok. Content tool: Higgsfield. Anchor images made in ChatGPT with the dramas-ia two-step method.

## Open questions

- [ ] Niche and audience of the twin (tech / dev, lifestyle, business in Africa…)?
- [ ] Platforms to start with?
- [ ] Content in French, English or both?
- [ ] Image and video tools to standardise on (Seedance 2.5 as in dramas-ia? Higgsfield?)
- [ ] Keep it a separate skill, or one skill with a "drama" mode and an "influencer" mode?
- [ ] Track it as a Business Idea first, or as a project under the Project Documentation Standard?
