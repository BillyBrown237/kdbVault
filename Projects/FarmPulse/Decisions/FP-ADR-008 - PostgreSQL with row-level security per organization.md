---
type: adr
project: "[[FarmPulse]]"
adr: "008"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-008 · PostgreSQL with row-level security per organization

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

All farms share one platform. One farmer must never see another farmer's counts, prices or debts, even when a developer, or an AI that writes code, forgets a filter. Which database do we use, and how do we separate the organizations?

## Decision drivers

- A forgotten filter must not become a leak (NFR-011)
- One database to run, back up and restore by one person
- Plots, distances and areas from M3 (FR-069)
- Thousands of very small organizations, each worth little money
- Later, data kept in another region for some countries (FR-111)

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **One PostgreSQL database, row-level security per organization** | The database itself refuses the rows of other organizations. One backup. PostGIS handles maps. Free software | Every table needs its policy. The organization must be set for each transaction. Some faults remain possible, see below |
| One PostgreSQL database, filters in the application only | Simplest | One forgotten filter is a leak |
| One schema or one database per organization | Strong separation, easy to export one farm | Thousands of schemas to migrate. Too heavy for small farms |
| SQL Server or MySQL (looked at in February 2026) | Known tools | SQL Server has a licence cost. Neither gives an advantage here |

## Decision

We choose **one PostgreSQL database, row-level security per organization**. It comes from Aniki's February 2026 (PostgreSQL) and July 2026 (row-level security, PostGIS) documents.

- Every table with an organization's data has an `organization_id` and a policy.
- At the start of each transaction, the application sets the current organization, for that transaction only. If it is not set, no row is visible.
- The application also checks the organization and the role. The database is the second lock, not the only one.
- Three database users: one that owns the tables and runs migrations, one for the API and the worker, one that can only read for checks. The application never connects as the owner.

Facts from the [PostgreSQL documentation](https://www.postgresql.org/docs/current/ddl-rowsecurity.html), read 2027-01-01, that shape these rules:

| Fact | What we do |
| --- | --- |
| Superusers and roles with `BYPASSRLS` always ignore the policies. Table owners normally do too, unless security is forced | The application uses neither. Security is also forced on the owner |
| With security on and no policy, no row is visible | A forgotten policy breaks a screen, it does not leak. The build also checks that every table has one |
| Unique and foreign keys are checked without the policies, and an error can reveal that a hidden row exists | Unique keys and foreign keys include the organization. Identifiers are random enough not to be guessed |

**Version:** the newest major version that PostGIS and the chosen host both support when [[FP-101]] starts. The documentation shows PostgreSQL 19 as current on 2027-01-01.

**Licence, to confirm by Aniki:** Npgsql and its EF Core provider, version 11.0.0, use the *PostgreSQL* licence ([NuGet](https://www.nuget.org/packages/Npgsql/11.0.0), read 2027-01-01). It is short and permissive, close to MIT and BSD, but it is not in the list of the [[Engineering Standards]]. This ADR proposes to allow it. There is no realistic alternative for .NET and PostgreSQL.

## Consequences

- Good: two independent locks. A mistake in one is stopped by the other.
- Good: one database to watch, and restore works for everybody at once.
- Bad: row-level security separates organizations, not roles. Hiding money from a worker is the application's work ([[FP-ADR-018 - Roles per organization, with money hidden from workers|ADR-018]]).
- Bad: figures about the whole platform cannot be read with a simple query. A job goes through the organizations one by one ([[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]]).
- Bad: restoring one single farm from a backup is manual work.
- Bad: a very large organization shares the machine with the small ones until it is moved.

## Confirmation

- [[FP-119]]: automated tests try to read and change another organization's data through every route, on each change.
- A test fails the build when a table with `organization_id` has no policy.
- Review when a country requires its data at home, or when one organization uses more than a quarter of the database.

## Links

- [[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]] · [[FarmPulse - DD-001 System Architecture|DD-001]] · [[FarmPulse - Threat Model]] · [[FP-ADR-002 - Modular monolith on .NET 11|ADR-002]]
