---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-011"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-011: Use .NET 11

**Status:** Accepted 2026-12-29 by Dexter · Replaces the .NET version in [[SPP-ADR-001 - Modular monolith with ASP.NET Core and Next.js|SPP-ADR-001]]; the rest of that decision stands · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
SPP-ADR-001 named .NET 10, chosen when it was the newest release. .NET 11 is now released and is the version installed on Dexter's computer. Almost no code depends on the old version yet, so changing now is cheap.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. .NET 11 | Newest release; nothing extra to install; no upgrade halfway through building | Some third-party packages may support it later than .NET 10 |
| B. Stay on .NET 10 | Long-term release | Same end of support as .NET 11, and a second SDK to install |

## Decision
**A.** The API, the worker and the tests target .NET 11.

## Consequences
- Both versions are supported until 14 November 2028, so no support time is lost. Plan the move to .NET 12 before that date
- The packages in use all have a version for .NET 11. None of Microsoft's published breaking changes for .NET, ASP.NET Core and EF Core 11 required a code change
- Container images and CI, when written, use the 11.0 images and SDK

## Sources
Read 2026-12-29.
- [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core)
- [Breaking changes in .NET 11](https://learn.microsoft.com/en-us/dotnet/core/compatibility/11)
- [Breaking changes in ASP.NET Core 11](https://learn.microsoft.com/en-us/aspnet/core/breaking-changes/11/overview)
- [Breaking changes in EF Core 11](https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-11.0/breaking-changes)
