---
type: feature
project: '[[QR Platform]]'
id: FND-003
feature: Infra repository and edge stack
summary: qrp-edge network, Nginx with Cloudflare real IP and runtime DNS, maintenance page, firewall
phase: P0
order: 3
area: Foundations
effort: M
impact: H
depends_on: []
flags:
- Security
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# FND-003 · Infra repository and edge stack

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

qrp-edge network, Nginx with Cloudflare real IP and runtime DNS, maintenance page, firewall

## Acceptance criteria

- Only Nginx publishes ports 80 and 443; ufw accepts them from Cloudflare ranges only; SSH is key-only
- Nginx routes APP_DOMAIN, API_DOMAIN and SHORT_DOMAIN by host and starts even when the frontend or backend stack is down
- With the frontend stack stopped, APP_DOMAIN shows the maintenance page while SHORT_DOMAIN still answers
- `nginx -t` runs before every reload

## Depends on

- Nothing

## Unlocks

- [[QR-FND-006|FND-006]] Uptime monitoring and alerts
- [[QR-FND-007|FND-007]] Backend CI/CD
- [[QR-FND-008|FND-008]] Frontend CI/CD
- [[QR-DYN-004|DYN-004]] Redirect service

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#14.1 Stacks on the server|TAS §14.1]] · [[QR Platform v1 - Technical Architecture Specification#14.3 Network and host hardening|TAS §14.3]]
