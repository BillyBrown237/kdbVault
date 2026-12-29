---
type: design-doc
project: "[[QR Platform]]"
doc: DD-006
status: in-review
version: 1.2
owner: Aniki
created: 2026-11-04
updated: 2026-12-29
tags: [qr-platform, design-doc]
---
# QR Platform - DD-006 Infrastructure and Deployment

| | |
| --- | --- |
| **Status** | In review |
| **Author** | Aniki |
| **Reviewers** | Wanted: one experienced .NET or SRE reviewer outside the project |
| **Implements** | NFR-001, NFR-003, NFR-009, NFR-010, NFR-011 in [[QR Platform - PRD]]; [[QR-ADR-004 - Contabo VPS first, migrate when funded\|ADR-004]], [[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend\|ADR-019]] |
| **Related** | [[QR Platform - Decision Log\|Decisions]] · [[QR Platform - Glossary\|Glossary]] |

## 1. Context and scope

Everything runs on one Contabo VPS (4 vCPU, 8 GB RAM, 145 GiB disk, Ubuntu 24.04) behind Cloudflare, operated by one person. This design covers the server layout, networking, deployment pipelines, backups, observability and the path to bigger infrastructure. Its job is to make the single server boring: reproducible, observable, recoverable within 4 hours, and replaceable.

## 2. Goals and non-goals

**Goals**
- Any stack can be deployed or rolled back alone in under 5 minutes, without touching the others.
- A full server loss is recoverable within 4 hours with at most 24 hours of data lost (NFR-010).
- Nothing but Nginx is reachable from the internet; databases are reachable only from the backend stack.
- The server can be rebuilt from the infra repository and backups alone.

**Non-goals**
- High availability across servers (stage 3–4 of the migration path).
- Kubernetes or any orchestrator.
- Infrastructure as code for the VPS provider (provisioning is a documented script; Terraform once there is more than one server).

## 3. Design

### 3.1 Stacks on the server

```text
/opt/qrp/
├─ edge/       # from qr-platform-infra: nginx, uptime-kuma   (compose project "qrp-edge")
├─ frontend/   # from qr-platform-frontend: web               (compose project "qrp-frontend")
└─ backend/    # from qr-platform-backend: api, redirect, worker, postgres, redis (compose project "qrp-backend")
```

The shared network is created once: `docker network create qrp-edge`. Each stack declares it as `external`.

**Edge (`qr-platform-infra`)**

```yaml
services:
  nginx:
    image: nginx:1.29-alpine
    ports: ["80:80", "443:443"]       # the only published ports on the server
    networks: [qrp-edge]
    mem_limit: 128m
    restart: always
networks:
  qrp-edge: { external: true }
```

Nginx resolves upstreams at request time (Docker DNS `resolver 127.0.0.11` with upstream names in variables). Without this, Nginx refuses to start or reload while any stack is down; with it, a stopped frontend only makes `APP_DOMAIN` return a maintenance page while `SHORT_DOMAIN` keeps redirecting.

**Frontend (`qr-platform-frontend`)**

```yaml
services:
  web:
    image: ghcr.io/OWNER/qrp-web:${TAG}
    environment:
      API_INTERNAL_URL: http://api:8080   # server-side calls over qrp-edge
      NEXT_PUBLIC_API_URL: https://${API_DOMAIN}
    networks: [qrp-edge]
    mem_limit: 768m
    restart: always
networks:
  qrp-edge: { external: true }
```

**Backend (`qr-platform-backend`)**

```yaml
services:
  api:
    image: ghcr.io/OWNER/qrp-api:${TAG}
    networks: [qrp-edge, internal, egress]   # egress: synchronous URL check on save
    mem_limit: 768m
    restart: always
  redirect:
    image: ghcr.io/OWNER/qrp-redirect:${TAG}
    networks: [qrp-edge, internal]
    mem_limit: 384m
    restart: always
  worker:
    image: ghcr.io/OWNER/qrp-worker:${TAG}
    networks: [internal, egress]             # Safe Browsing, email
    mem_limit: 512m
    restart: always
  postgres:
    image: postgres:18
    networks: [internal]
    mem_limit: 2g
    volumes: ["pgdata:/var/lib/postgresql"]
  redis:
    image: redis:8-alpine
    networks: [internal]
    mem_limit: 640m
networks:
  qrp-edge: { external: true }
  internal: { internal: true }               # no route to the internet
  egress: {}                                 # outbound only, no published ports
```

PostgreSQL and Redis sit only on `internal`, which has no route to the internet and is invisible to the other stacks. Backups run on the host (§16), not in a container.

**Moving stacks apart later:** because the frontend talks to the backend only over HTTP, it can move to another server (or a static/edge host) by changing `API_INTERNAL_URL` to the public `API_DOMAIN`. Nothing else changes.

### 3.2 Memory budget

| Component | Limit |
| --- | --- |
| PostgreSQL (`shared_buffers` 512 MB, `effective_cache_size` 1.5 GB) | 2 GB |
| Redis | 640 MB |
| api / web | 768 MB each |
| worker | 512 MB |
| redirect | 384 MB |
| nginx, uptime-kuma | about 400 MB |
| OS, Docker, page cache headroom | about 2.5 GB |
| **Total** | **about 8 GB** |

### 3.3 Network and host hardening

- Cloudflare proxies all three hostnames (two registrable domains); origin firewall (ufw) accepts 80/443 only from Cloudflare's IP ranges, and SSH with keys only. Docker bypasses ufw for published ports, which is why only Nginx publishes any. *Alternative:* a Cloudflare Tunnel (`cloudflared`) removes public 80/443 entirely.
- Nginx trusts `CF-Connecting-IP` only from Cloudflare ranges, sets security headers, limits request body sizes, and routes by host.
- Unattended security upgrades, fail2ban on SSH, a non-root deploy user, Docker log rotation (`max-size 20m`, 5 files).

### 3.4 Secrets

- Production secrets live only in `/opt/qrp/<stack>/.env` (owner root, mode 600) and in GitHub Actions encrypted secrets for the deploy keys. Repositories contain `.env.example` only.
- Each host gets its own database role: `api` (read/write on module schemas), `redirect` (`SELECT` on `routing.routes`), `worker` (what its services need), `migrator` (DDL, used only during deploys).
- Rotation procedure in [[QR Platform - RB-006 Leaked Secret|RB-006]]; rotate at least yearly.

### 3.5 Backups and recovery

- **PostgreSQL:** nightly `pg_dump -Fc`, encrypted with `age`, uploaded with `rclone` to an off-site bucket (Cloudflare R2 or Backblaze B2). Kept 7 daily, 4 weekly, 6 monthly. Run by a systemd timer on the host, not by the app.
- **Files volume:** nightly `rclone sync` to the same bucket, encrypted.
- **Server configuration** (`deploy/` plus `.env` files): encrypted copy after every change.
- **Not backed up:** Redis (rebuildable by design, and the visitor salt must not be kept).
- **Restore drill:** monthly, restore the latest dump into a scratch container and run a smoke query; result noted in the vault.
- **Targets:** RPO 24 hours, RTO 4 hours at first. Point-in-time recovery (pgBackRest with WAL archiving) once real users depend on it.
- **Failure handling:** a failed, missing or late backup raises an alert and is handled with [[QR Platform - RB-007 Backup Failure|RB-007]].

### 3.6 Observability

- Serilog structured JSON to stdout, collected by Docker with rotation; a correlation id across Nginx, API and worker.
- Health endpoints `/health/live` and `/health/ready` on api, redirect and worker.
- Uptime Kuma checks every minute: the website, the API, and a canary dynamic code on `SHORT_DOMAIN` that must return `302`; alerts by email and Telegram.
- Disk, memory and container restarts reported by a nightly script to the same alert channel.
- OpenTelemetry metrics and tracing later, when the stack moves off the single VPS.

SLIs and alerting thresholds: [[QR Platform - SLOs and Error Budgets]]. Alert routing and response: [[QR Platform - Incident Response]].

### 3.7 Delivery pipelines

Each repository has its own pipeline, image tags and deploy script; neither deploy touches the other stack.

```mermaid
flowchart LR
  subgraph Backend repo
    BPR[PR: build, unit, integration,<br/>architecture tests] --> BM[main]
    BM --> BI[Images qrp-api, -redirect,<br/>-worker, -migrator]
    BI --> BD[Deploy backend stack]
    BD --> BMG[Run migrator]
    BMG --> BUP[compose up -d]
    BUP --> BSM[Smoke: canary code 302,<br/>API /health]
    BSM -->|fail| BRB[Previous backend tag]
    BM --> OA[Release openapi.json]
  end
  subgraph Frontend repo
    FPR[PR: lint, typecheck, Vitest,<br/>engine golden tests, Playwright] --> FM[main]
    FM --> FI[Image qrp-web]
    FI --> FD[Deploy frontend stack]
    FD --> FSM[Smoke: home and generator pages]
    FSM -->|fail| FRB[Previous frontend tag]
    FM --> NP[Publish @qrp/qr-engine<br/>when its version changes]
  end
```

- GitHub Actions in each repository; each deploys with its own restricted SSH key to `/opt/qrp/backend/deploy.sh TAG` or `/opt/qrp/frontend/deploy.sh TAG`.
- The infra repository is applied by hand at first (`/opt/qrp/edge`), with Nginx config tested (`nginx -t`) before reload.
- **Migrations are expand-then-contract:** each backend release must work with the previous schema, because the redirect host may run old code for a few seconds and rollbacks only redeploy images. Destructive steps ship one release after the code stops using them.
- **Contract checks:** the frontend pipeline fails if the pinned OpenAPI version's generated client no longer compiles; the backend pipeline validates its fixture designs and payloads against the pinned `qr-engine` schemas.
- Environments: local and production. Locally, the frontend runs `pnpm dev` against the backend's `compose.dev.yaml` (or against production's API for UI-only work, with a test account). Feature flags in `platform.feature_flags` hide unfinished work.

### 3.8 Migration path

| Stage | Trigger | Change |
| --- | --- | --- |
| 1 Initial | Now | One VPS, three stacks |
| 2 Stabilize | M2 live | Point-in-time recovery for PostgreSQL, second redirect replica, tested restore runbook |
| 3 Dedicated production | Resource needs justify it **and** 6 months of costs funded **and** restore tested **and** rollback plan exists | Backend on a larger server or managed PostgreSQL; frontend can move separately |
| 4 Scale | Sustained growth | Separate database server, object storage (R2) for files, multiple redirect instances behind a load balancer, optional edge redirect layer |
| 5 Reuse | Migration complete | Original VPS freed for other projects |

Because all state is in PostgreSQL and the files volume, and every stack talks to others only over HTTP or the shared network, each move is a restore plus a DNS or configuration change.

## 4. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Orchestration | Kubernetes / k3s; Nomad; Docker Compose | **Compose.** k3s alone uses roughly 0.5–1 GB of RAM and adds concepts without benefit on one node |
| Deployment tooling | Self-hosted PaaS (Coolify, Dokploy); plain scripts | **Scripts in each repository**: transparent, no extra service with admin access to everything; a PaaS can be adopted later without changing images |
| Origin exposure | Firewall allow-list of Cloudflare IPs; Cloudflare Tunnel | **Allow-list first**, Tunnel as a candidate: the Tunnel removes open ports entirely but adds a dependency and a daemon; decide in M0 |
| Backups | Provider snapshots; `pg_dump`; pgBackRest with WAL | **`pg_dump` nightly now**, pgBackRest at stage 2: snapshots are on the same provider and not application-consistent |
| Hosting | Managed platform (Azure App Service, Fly.io, Render) | **VPS** already paid for; managed hosting deferred until donations fund it |

## 5. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | Host hardening, network isolation, least-privilege roles, secret handling; [[QR Platform - Threat Model]] |
| Reliability | Independent stacks, automatic rollback, restore drills; [[QR Platform - SLOs and Error Budgets]] |
| Cost | Monthly costs published; per-million-scan cost tracked; [[QR Platform - Capacity Plan]] |
| Operability | Every alert links to a runbook in `Operations/Runbooks` |

## 6. Testing and rollout

The whole M0 milestone is this design: empty stacks deployed end to end, a rollback exercised on purpose, a restore drill completed, and alerts proven by stopping each service once. Exit criteria in [[QR Platform - Roadmap]].

## 7. Open questions

| # | Question | Status |
| --- | --- | --- |
| 1 | Cloudflare Tunnel vs allow-list | Decide in M0 |
| 2 | Off-site backup provider: Cloudflare R2 or Backblaze B2 | Decide in M0 (both have low storage cost; R2 has no egress fees) |

## 8. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | From TAS §14, §16–§18 (archived); added secrets, roles, migration path, alternatives |
| 1.1 | 2026-12-19 | Fixed memory headroom to 2.5 GB with a total row; clarified two domains and three hostnames; linked RB-007 for backup failure |
| 1.2 | 2026-12-29 | The server's disk is 145 GiB, not 200 GB (measured on the server). The design is unchanged. The server is shared with the [[URL Shortener]] and other APIs (Aniki's decision), so the memory budget of §3.2, which counts on all of it, has to be looked at again: see [[VPS]] |
