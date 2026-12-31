---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-004"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-004: Cloudflare R2 for media and snapshots

**Status:** Accepted 2026-12-29 · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
Photos now, audio in M2 and video in M3. Playback traffic is the cost that can surprise us.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. Cloudflare R2 with its CDN | No charge for outgoing traffic; S3-compatible | One more supplier |
| B. A classic S3 bucket and CDN | Mature | Outgoing traffic is billed |
| C. The server's own disk | No new supplier | Backups, growth and availability become our problem |

## Decision
**A**, through the S3 interface so the supplier can be changed.

## Consequences
- Listed price for new accounts is $0.0185 per GB-month with 10 GB free and free outgoing traffic
- Video processing is not decided here. Cloudflare Stream lists $5 per 1,000 minutes stored and $1 per 1,000 minutes delivered, to be compared in M3

## Sources
Read 2026-12-29.
- [R2 pricing](https://developers.cloudflare.com/r2/pricing/)
- [Stream pricing](https://developers.cloudflare.com/stream/pricing/)
