---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-006"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-006: Text first, voice second, video third

**Status:** Accepted 2026-12-29 · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
Competitors lead with video. Our authors often have modest phones and limited data.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. Text in M1, voice in M2, video in M3 | Smallest first version; each step adds one kind of difficulty | The beta lacks our most distinctive feature |
| B. Voice in M1 | Tests the differentiator at once | Adds recording across phones, storage, transcription and moderation before the basic loop is proven |
| C. Video in M1 | Matches competitors | Heaviest to build, store and upload |

## Decision
**A.** If beta interviews show voice is the reason people join, move it ahead of billing in M2.

## Consequences
- Media goes through one MediaAsset model from the start, so voice and video add types and not a redesign
- Test transcription on French, English and Pidgin samples during M1, because it decides whether voice is viable
