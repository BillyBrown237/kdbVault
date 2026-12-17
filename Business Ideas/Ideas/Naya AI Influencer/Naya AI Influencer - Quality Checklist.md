---
type: resource
idea: "[[Naya AI Influencer]]"
created: 2026-11-13
tags: [business-idea, checklist, ai-influencer, ugc]
---
# Naya AI Influencer - Quality Checklist

Working method for every Naya beauty or UGC piece before it is posted or shown to a brand. Built from the free guide of the reference account (see [[Naya AI Influencer - References]]; the PDF is in this folder), rewritten for Naya and merged with the checks from [[dramas-ia]].

## 1. Brief, before generating

One line, written down:

> This piece is for **(one viewer with one question)**. It shows them **(one thing: packaging, shade, application, texture or a routine step)**. It is made for **(one placement: organic reel, product page image, brand pitch)**.

If the line can't be written, the piece has no job yet.

## 2. Gather, before prompting

- [ ] Sharp photo of the real product (front, label readable)
- [ ] Photo of the applicator or the product open
- [ ] Real shade reference in neutral light, if colour matters. No reference, no shade claim
- [ ] `face_naya` (and nothing else as identity reference)

## 3. Check each piece: Pass / Fix

| # | Check | What to look at |
| --- | --- | --- |
| 1 | Purpose | The brief line above exists |
| 2 | Product | Shape, cap, label, colour and size match the real photos |
| 3 | Contact | Fingers grip plausibly; the tool touches the skin; product appears only after it touches |
| 4 | Skin and hair | Naya's skin tone unchanged, texture uneven like real skin, no stamped pores, no smoothing; cornrows and edges believable |
| 5 | Continuity | Same face, tone, outfit, product and light in every shot |
| 6 | Honesty | No invented result, no "I used it", no benefit the brand doesn't state |
| 7 | Framing | The product and the action are visible, not cropped or hidden |
| 8 | Delivery | Plays correctly, no stray text or glitch frames, voice-over clear |
| 9 | Label | AI label on the post; for portfolio work: "Independent AI concept, not commissioned by the brand" |

**Gate:** a Fix on 2, 3, 5 or 6 means the piece does not go out.

## 4. Repair: change the smallest thing

| Problem | Fix |
| --- | --- |
| Product looks wrong | Clearer reference, simpler angle. If the label keeps warping, use the real product photo as a cut-in instead |
| Skin looks fake | Fix lighting and face volume first; don't ask for "more pores" |
| Movement looks robotic | One action per shot: where it starts, where it touches, the path, where it ends |
| Pretty but says nothing | Add the shot that answers the viewer's question |
| Product deforms when the hand moves | Animate with a fixed camera and a still hand (breathing and a blink only), or keep the still |

Log each fix in one line in the [[Naya AI Influencer - Test Log]]: what failed, what stayed locked, what changed.

## 5. Review in three passes

1. On a phone, full speed, no pausing: is the product identifiable and the idea clear?
2. Pause on the first frame, every cut, every contact moment, the last frame: compare with the references.
3. Zoom to 100% on edges, label and skin.

## 6. Video skeleton (12 to 20 s)

| Time | Beat | Content |
| --- | --- | --- |
| 0–3 s | Hook + pain point | The product or the look, with the viewer's question |
| 3–7 s | Value | The shot that answers it |
| 7–10 s | Rehook | A new, tighter angle that adds information |
| 10–12 s | Close | Clean product shot, label visible |

Matches the reference reel: about 1 second per shot, face macro alternating with product-only shots, one colour story.

## 7. First portfolio: three pieces, three jobs

Same category, same visual style, one at a time:

- [ ] **Product clarity:** a hero still or short detail clip. Proves accuracy and lighting.
- [ ] **One believable action:** opening a cap, lifting an applicator. Proves grip, contact and continuity.
- [ ] **A full product story:** 12 to 20 s with the skeleton above. Proves she can turn a brief into an edit.

Finish and pass the first before starting the second.

## 8. Spending fewer credits

Every Higgsfield generation costs credits, and every edit of an image costs again and wears down text and skin.

- [ ] **Draft elsewhere, finish in Higgsfield.** Work out the composition, pose and wording in ChatGPT first; spend Higgsfield credits only on the final image or the video.
- [ ] **Set the aspect ratio in the tool** (9:16) before generating. Asking for it in the prompt doesn't work.
- [ ] **One complete prompt, not a chain of edits.** Put every known correction into the prompt before generating. If a result is wrong, fix the prompt and regenerate once rather than editing the image two or three times.
- [ ] **Prefer close-ups.** Lips-only or eye-only shots have no face, no label held in a hand, fewer things to get wrong, so fewer retries.
- [ ] **Avoid hard products.** Transparent packaging, fine white lettering and glitter gradients cost retries. Pick opaque packaging with a short, bold label.
- [ ] **Cut in the real product photo** for the label instead of regenerating until the text is perfect.
- [ ] **Test video at low resolution first** (see [[dramas-ia]]), and go to high resolution only when the clip is right.
- [ ] **Decide "good enough" by destination.** An organic post tolerates small product flaws; a brand pitch doesn't. Stop when the piece is good enough for where it is going.
- [ ] **Fix free things for free.** Format, bars, text overlays and cropping are done in an editor, not by generating again.
- [ ] **Log every paid session** in the [[Naya AI Influencer - Test Log]] costs table, to know the real cost per finished piece.
