---
type: resource
created: 2026-11-12
tags: [resource, claude-skills, ai-video, micro-drama]
---
# dramas-ia

Aniki's own Claude skill for writing vertical micro-dramas (bible, episode map, scripts with a 3-second hook, second-by-second video prompts for Seedance 2.5), from a novel or an original idea. Written in French; image and video prompts in English. The skill itself is `SKILL.md` in this folder: this is the reference copy, keep it unchanged and make edits in a new version.

Saved 2026-11-12 as the baseline for the AI influencer project: its character-consistency method (identity photo → three-view sheet, `@face_` / `@char_` / `@loc_` references) and its timed video-prompt format are the parts to reuse. See [[influencer-clawic]] for the comparison.

## What it contains

- Step 0: three questions (novel or idea, drama type, number of episodes), then a single validation point on the pilot pack.
- Story engine: logline, status ladder, central secret and its calendar, debt ledger, series question.
- Cast and locations: max 4 characters per episode, two-prompt character workflow (passport-style face, then three-panel sheet), location anchor prompts.
- Episode map, script format, hook (ordinary state + visible break + question), cliffhanger test and 8 types.
- Video prompts: 30 s clips, timed shots, REFERENCES / LOOK / CHARACTERS / WHERE EVERYONE IS / SHOTS / SOUND / KEEP CONSISTENT, French-voice pitfalls.
- Quality check, generation budget (480p test first), red lines.
