---
type: plan
project: "[[Anti-Theft App]]"
status: draft
created: 2026-10-29
tags: [anti-theft, prototype]
---
# Anti-Theft App - Capture Prototype Plan

The first two weeks of January: prove that a failed unlock can trigger a silent photo over the lock screen on the phones that matter, before building anything else. This is the project's biggest technical risk ([[Anti-Theft App - PRD]] section 9).

## Scope

Design: [[Anti-Theft App - Capture Core Spec]].


- [[AT-D1|D1]] failed-unlock detection via `DeviceAdminReceiver`
- [[AT-E1|E1]] silent front photo from a transparent activity over the lock screen (CameraX)
- [[AT-E2|E2]] location + timestamp
- Launch path 1: transparent activity over the lock screen with "display over other apps"; path 2 (fallback): full-screen intent notification ([[AT-ADR-013 - Capture launch path|ADR-013]])
- 3 photos attempted per event ([[AT-ADR-014 - Two to three photos per event|ADR-014]])
- Event saved locally; no upload yet

## Success criteria

- With threshold 2, two wrong PINs produce exactly one event; a correct PIN after one failure produces none.
- In normal indoor light, at least one of the 3 photos shows a recognisable face 40 cm from the screen, on every phone in the matrix.
- Path 1 works on every brand in the matrix; path 2 is known to work or not on each.
- Works with the app swiped away and after a reboot.
- No shutter sound, flash or visible preview.

## Device matrix

| Brand | Model | Android version | RAM | Detection | Path 1 (overlay) | Path 2 (full-screen) | Usable photos (of 3) | After reboot | App swiped away | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tecno | | | | | | | | | | |
| Infinix | | | | | | | | | | |
| Itel | | | | | | | | | | |
| Samsung | | | | | | | | | | |
| Xiaomi | | | | | | | | | | |
| Phone on Android 14+ | | | | | | | | | | |

## Fallback if capture fails on some devices

- Log the event with metadata and "no photo", and still upload and alert.
- Per-brand tuning or kill switch through Remote Config.
- Publish a compatibility list.

## Results

<!-- Fill after the prototype -->

## Decision

<!-- Go / adjust / no-go, with date -->
