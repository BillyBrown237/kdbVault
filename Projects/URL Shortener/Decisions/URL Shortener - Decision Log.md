---
type: decision-log
project: "[[URL Shortener]]"
created: 2026-12-21
updated: 2026-12-29
tags: [url-shortener, adr]
---
# URL Shortener - Decision Log

Architecture decision records in the options-considered format. An accepted ADR is never edited except its status; a changed decision gets a new ADR that supersedes the old one. Back to [[URL Shortener]].

| ADR | Decision | Status |
| --- | --- | --- |
| [[URL-ADR-001 - Orchestrate the solution with Aspire\|ADR-001]] | Orchestrate the solution with Aspire | accepted |
| [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis\|ADR-002]] | ASP.NET Core minimal API with PostgreSQL and Redis | proposed |
| [[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy\|ADR-003]] | Deploy version 1 to Docker Compose with aspire deploy | rejected |
| [[URL-ADR-004 - Host version 1 for free on Vercel, Render, Neon and Upstash\|ADR-004]] | Host version 1 for free on Vercel, Render, Neon and Upstash | superseded |
| [[URL-ADR-005 - Next.js web app on Vercel\|ADR-005]] | Next.js web app on Vercel | superseded |
| [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]] | Click records store coarse, non-identifying fields only | accepted |
| [[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]] | QR Platform uses the URL Shortener API and keeps a link mapping table | proposed |
| [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]] | Host version 1 for free on Vercel, Render, Aiven and Upstash | superseded |
| [[URL-ADR-009 - Redirect short links with 302 Found\|ADR-009]] | Redirect short links with 302 Found | accepted |
| [[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]] | Start the web app and the backend separately | accepted |
| [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]] | The web app reaches Redis only through the API | accepted |
| [[URL-ADR-012 - Organise the web app by feature with next-intl and Zustand\|ADR-012]] | Organise the web app by feature with next-intl and Zustand | accepted |
| [[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]] | Host version 1 on one VPS | accepted |
| [[URL-ADR-014 - Protect the admin dashboard with Cloudflare Access\|ADR-014]] | Protect the admin dashboard with Cloudflare Access | superseded |
| [[URL-ADR-015 - Run the admin dashboard as its own app on the VPS\|ADR-015]] | Run the admin dashboard as its own app on the VPS | accepted |
| [[URL-ADR-016 - Alert Aniki about abuse reports with ntfy\|ADR-016]] | Alert Aniki about abuse reports with ntfy | accepted |
| [[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale\|ADR-017]] | Put the admin dashboard on a private network with Tailscale | accepted |
| [[URL-ADR-018 - Look up the country in the web app with DB-IP Lite\|ADR-018]] | Look up the country in the web app with DB-IP Lite | accepted |
