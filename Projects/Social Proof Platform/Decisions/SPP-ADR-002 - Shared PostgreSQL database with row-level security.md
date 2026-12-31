---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-002"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-002: Shared PostgreSQL database with row-level security

**Status:** Accepted 2026-12-29 · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
Many small workspaces share the system. A leak between two businesses would be the worst realistic failure.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. Shared tables, workspace_id, row-level security | Cheap; one migration; the database itself refuses cross-workspace access | Needs care with connection settings and tests |
| B. Shared tables, application filters only | Simplest | One forgotten filter leaks data |
| C. One database per workspace | Strongest separation | Costly and slow to operate with many small customers |

## Decision
**A.** The API also filters by workspace, so two independent layers must fail before data leaks.

## Consequences
- The application connects with a role that does not own the tables and cannot bypass the policies
- The workspace is set per transaction, never per connection
- An isolation suite runs on every pull request (NFR-005)
