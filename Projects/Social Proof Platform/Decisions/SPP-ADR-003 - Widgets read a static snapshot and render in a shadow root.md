---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-003"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-003: Widgets read a static snapshot and render in a shadow root

**Status:** Accepted 2026-12-29 · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
Widgets run on other people's sites. They must be small, must not clash with the host page and must survive our downtime (NFR-001, NFR-004).

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. Script plus static JSON snapshot, rendered in a shadow root | Fast; isolated styles; keeps working when the API is down; adapts to its content height | We must sanitise strictly, because the script runs in the host page |
| B. Iframe | Strongest isolation | Awkward sizing, heavier, one page load per widget |
| C. Script calling the API live | Always current | Every visitor of every customer hits our API; our outage shows on their sites |

## Decision
**A.** A worker publishes one JSON file per widget to object storage behind the CDN whenever its content changes. The script fetches that file only.

## Consequences
- Changes appear within minutes, not instantly (FR-044)
- The script inserts text only as text, never as HTML
- The snippet URL is permanent: `/w/v1.js` receives fixes, and a breaking change needs a new major file
- An iframe variant can be added later for sites that forbid external scripts
