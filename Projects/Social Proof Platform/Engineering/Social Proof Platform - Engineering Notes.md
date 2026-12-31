---
type: standard
project: "[[Social Proof Platform]]"
status: draft
version: 0.3
owner: Aniki
created: 2026-11-04
updated: 2026-12-29
tags: [social-proof-platform, standard]
---
# Social Proof Platform - Engineering Notes

| | |
| --- | --- |
| **Status** | Draft, for review |
| **Owner** | Aniki |
| **Code layout** | Two projects since 2026-12-29, at Dexter's request: backend in RiderProjects, web app in WebstormProjects |
| **Inherits** | [[Engineering Standards]] (vault-wide); this note lists only additions and exceptions |

## 1. Critical path

Changes to these parts need extra tests and a rollback plan:
1. **The widget script,** because a mistake reaches every customer's site.
2. **The rule that decides what is public,** including snapshots and withdrawal.
3. **Workspace isolation:** row policies and the workspace context.
4. **Submission:** losing an author's testimonial cannot be undone.

## 2. Stack and versions

All choices are proposed until their ADR is accepted. Use the newest patch release at the start of M0.

| Layer | Choice | ADR |
| --- | --- | --- |
| API and worker | .NET 11, ASP.NET Core, EF Core | 001, 008, 011 |
| Web | Next.js 16, TypeScript, axios, TanStack Query, Tailwind CSS 4, shadcn/ui. Add other packages when they save work | 001 |
| Widget | TypeScript, no framework | 003 |
| Database | PostgreSQL, a version supported by the chosen host | 002 |
| Storage and CDN | Cloudflare R2 | 004 |
| Hosting | Containers on one EU server | 009 |
| CI | GitHub Actions | — |

## 3. Additions and exceptions to the vault standards

| Topic | Rule | Reason |
| --- | --- | --- |
| New table with workspace data | Must include `workspace_id`, a row policy and an isolation test | NFR-005 |
| Snapshot fields | Adding one needs a DPIA check | NFR-006 |
| Jobs | Must be safe to run twice | ADR-008 |
| Text shown to users | Never hard-coded; French and English added together | FR-023 |
| Logs | Identifiers only | SR-3 |
| Emails | One template file per email and language in the module's `Emails` folder; the shared look is in `Messages/Templates`; the plain-text version comes from the same file | Asked for by Dexter 2026-12-29 |

## 4. Repositories

| Repository | Contains | Publishes |
| --- | --- | --- |
| `social-proof-platform-api` | API, worker, tests, deployment files | Container images |
| `social-proof-platform-web` | Web app; the widget will be added here | Container image, widget script |

## 5. Skills used at each step

Dexter asked on 2026-12-29 to use the project's `Claude Skills` folder at each step. Read the skill before the step.

| Step | Skill | Exceptions |
| --- | --- | --- |
| Design screens | `PL Coding Skills Bundle/design` | — |
| Add or change endpoints | `dotnet-aspnetcore/dotnet-webapi` | No interface per service: tests use the real database, so interfaces only where something is replaced |
| Queries and tables | `dotnet-data/optimizing-ef-core-queries` | — |
| Review tests | `dotnet-test/test-anti-patterns` | — |
| Change .NET version | `dotnet-upgrade/migrate-dotnet10-to-dotnet11` | It covers previews only; also read Microsoft's final lists |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-04 | First draft (template) |
| 0.2 | 2026-12-29 | First full draft, written for the owner's review |
| 0.3 | 2026-12-29 | .NET 11; skills used at each step; web packages; email templates |
