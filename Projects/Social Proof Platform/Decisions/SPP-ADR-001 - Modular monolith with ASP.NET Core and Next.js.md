---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-001"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-001: Modular monolith with ASP.NET Core and Next.js

**Status:** Accepted 2026-12-29; the .NET version is replaced by [[SPP-ADR-011 - Use .NET 11|SPP-ADR-011]] · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
One or very few people will build and run this. The hub already leans towards ASP.NET Core and Next.js. The public pages must be light and the business rules must live in one place.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. ASP.NET Core API plus Next.js front end | Strong typed domain code; good server-rendered public pages; matches the existing plan | Two runtimes to deploy |
| B. Next.js only | One language, one deployment | Background jobs, isolation and later audio processing fit less naturally |
| C. Microservices | Independent scaling | Far too much operational work for this stage |

## Decision
**A**, as one API application split into modules (Accounts, Collection, Review, Display, Safety) with a separate worker process built from the same code. Use .NET 10 and Next.js 16.

## Consequences
- All business rules and database access stay in the API; Next.js only renders and forwards
- A module can be split out later along its boundary
- .NET 10 is a long-term release supported until 14 November 2028, the same date as .NET 11, so there is no support gain in taking the short-term release

## Sources
Read 2026-12-29.
- [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core)
- [Next.js support policy](https://nextjs.org/support-policy)
