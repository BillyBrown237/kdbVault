---
type: glossary
project: "[[URL Shortener]]"
status: draft
version: "0.7"
owner: Aniki
created: 2026-12-21
updated: 2026-12-29
tags: [url-shortener, glossary]
---
# URL Shortener - Glossary

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Rule** | One meaning per term, used identically in documents, code and UI |

| Term | Meaning |
| --- | --- |
| Short link | A link created by the service: the service's domain followed by a short code. Opening it redirects to the destination URL |
| Short code | The unique part of a short link after the domain. Never reused, even after its link is disabled |
| Destination URL | The absolute `http` or `https` URL a short link redirects to |
| Redirect | The HTTP response that sends a visitor from a short link to its destination URL |
| Click | One opening of a short link that ended in a redirect |
| Active link / disabled link | An active link redirects; a disabled link returns the not-found page and keeps its short code |
| Blocked link | A link disabled with the admin key, for abuse. Its owner cannot undo it |
| Abuse report | What a visitor sends about a harmful short link: the link and a reason, never who sent it. It is open until its link is blocked or Aniki dismisses it |
| Admin dashboard | The private website where Aniki handles abuse reports, blocks links and manages API keys. Planned, after version 1 |
| API client | Any program that creates or reads links through the API |
| Visitor | A person who opens a short link or uses the web page |
| API key | A secret Aniki issues to a person or app; every API call needs one. Stored only as a hash; a key sees only the links created with it |
| Idempotency key | A value an API client sends with a create request so that a retry returns the same link instead of creating a second one |
| Click record | The stored row for one click: only the fields listed in ADR-006. Kept 12 months, and only for links created with an API key |
| Statistics | What the click records of one link add up to. Only the key that created the link reads them |
| Bot | A program that opens a link, recognised by its user agent. Its clicks are stored, and left out of the statistics unless asked for |
| Free tier | A hosting provider's no-cost plan, with usage limits and, for some, sleep after idle time |
| VPS | The rented server that runs version 1 since 2026-12-29: the web app, the API, PostgreSQL and Redis |
| Reverse proxy | The program that receives every request to the VPS and passes it to the right app by its host name. Here: Nginx |
| Private network | A network between chosen devices only, over the internet and encrypted. The admin dashboard is on one: a device that is not in it cannot reach the dashboard at all |
| Tailscale | The service that builds the private network, chosen in [[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale\|ADR-017]]. Its app runs on each device, and next to the dashboard on the server |
| Staging | A second, separate copy of the service for trying a version before visitors get it. Production is the copy visitors use |
| Aspire | Microsoft's open-source (MIT) toolkit for describing, running, observing and deploying a multi-service application from code ([aspire.dev](https://aspire.dev/)) |
| AppHost | The Aspire project that declares every resource of the solution and how they reference each other; `aspire run` starts it |
| Resource | Anything the AppHost runs or connects to: a .NET project, a container (PostgreSQL, Redis), a JavaScript app, a parameter |
| Reference | A declared link from one resource to another; Aspire passes the connection details to the consuming resource |
| Hosting integration | An Aspire package used in the AppHost to add a resource, such as `Aspire.Hosting.PostgreSQL` |
| Client integration | An Aspire package used in a service to connect to a resource with health checks and telemetry, such as `Aspire.Npgsql.EntityFrameworkCore.PostgreSQL` |
| Service defaults | The shared project every .NET service calls at startup: OpenTelemetry, health checks, service discovery, resilience |
| Aspire dashboard | The web page `aspire run` opens: resources, console logs, structured logs, traces and metrics |
| Parameter | A value the AppHost needs but doesn't hold, such as a password; supplied at run or deploy time, never committed |
