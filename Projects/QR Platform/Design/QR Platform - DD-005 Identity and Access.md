---
type: design-doc
project: "[[QR Platform]]"
doc: DD-005
status: in-review
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, design-doc]
---
# QR Platform - DD-005 Identity and Access

| | |
| --- | --- |
| **Status** | In review |
| **Author** | Aniki |
| **Reviewers** | Wanted: one experienced .NET or SRE reviewer outside the project |
| **Implements** | FR-020–FR-023, FR-080, FR-081, NFR-009 in [[QR Platform - PRD]] |
| **Related** | [[QR Platform - Decision Log\|Decisions]] · [[QR Platform - Glossary\|Glossary]] |

## 1. Context and scope

Accounts exist for persistence, not access ([[QR-ADR-005 - Accounts for persistence, not access|ADR-005]]). This design covers sign-up and sign-in, sessions between the Next.js app and the API, authorization through workspaces, data export and account deletion. API keys for the public API (M5) are sketched so the model doesn't need changing later.

## 2. Goals and non-goals

**Goals**
- Meet OWASP ASVS 4 Level 2 for authentication and session management.
- No token readable by JavaScript; a stolen XSS on the app can't exfiltrate a session.
- Workspace isolation proven by automated tests.
- Deleting an account leaves no personal data behind and never frees short IDs.

**Non-goals**
- Teams and roles UI (M3), SSO with corporate identity providers (M6), passkeys (later, supported by Identity in .NET 10).

## 3. Design

### 3.1 Authentication and sessions

([[QR-ADR-016 - Cookie authentication with ASP.NET Core Identity|ADR-016]])

- **ASP.NET Core Identity** in schema `accounts`: email and password with confirmation, Google sign-in, TOTP two-factor, passkeys (added to Identity in .NET 10) as a later option.
- **Browser sessions:** Identity cookie, `HttpOnly`, `Secure`, `SameSite=Lax`, scoped to the app's registrable domain so `APP_DOMAIN` and `API_DOMAIN` share it. CORS allows only `APP_DOMAIN` with credentials. State-changing requests also require an antiforgery header, defending against CSRF beyond SameSite.
- **Next.js server components** forward the cookie to `GET /v1/me` when they need the session; no tokens in JavaScript-readable storage.
- **API keys (P5):** `qrp_<prefix>_<secret>`; only a hash and the prefix are stored; scopes per key.
- **Workspaces:** every user gets a personal workspace at registration, and resources belong to a workspace, not directly to a user. Teams (P3) then add members and roles to the same workspace without migrating data.
- **Authorization:** policy-based; every query filters by workspace; an `IWorkspaceAccess` check runs in each application service; roles `owner`, `admin`, `editor`, `viewer` per workspace, plus platform role `operator` for the admin area. Integration tests assert that one workspace can never read another's data.

### 3.2 Credentials policy

| Area | Rule |
| --- | --- |
| Passwords | Minimum 10 characters, no composition rules, maximum 128; checked against a breached-password list using a k-anonymity range query (only a 5-character hash prefix leaves the server) (NIST SP 800-63B style) |
| Hashing | ASP.NET Core Identity's PBKDF2 hasher with its current default iteration count; rehash on login when defaults rise |
| Lockout | 5 failed attempts → 15-minute lockout per account; per-IP rate limit on the login endpoint |
| Email confirmation | Required before creating dynamic codes or pages (abuse control, [[QR Platform - DD-007 Trust and Safety\|DD-007]]); static library features work before confirmation |
| Recovery | Reset links valid 1 hour, single use; all sessions revoked after a password change |
| 2FA | TOTP with 10 single-use recovery codes; enabling it revokes other sessions |
| Session lifetime | Sliding 14 days; absolute 30 days; "sign out everywhere" in settings |
| Notifications | Email on new sign-in from a new browser, password change, 2FA change, account deletion request |

### 3.3 Authorization model

| Principal | Can | Enforced by |
| --- | --- | --- |
| Anonymous | Public tools, public pages, report a code | Endpoint metadata `AllowAnonymous` explicitly listed |
| Workspace member (M2: the owner only) | Everything in their workspace | `IWorkspaceAccess` in every application service + workspace filter in every query (EF global query filter as a second layer) |
| Operator | Admin area: reports, blocks, limits, ledger | Platform role `operator`, separate admin routes, 2FA mandatory |
| API key (M5) | Scopes granted to the key, within its workspace | Key hash lookup, scope policy |

### 3.4 Data export

`POST /v1/account/export` creates a job; the worker writes a ZIP (JSON and CSV for codes, destination history, folders, pages, analytics aggregates, plus each code's SVG) to private storage, and emails a link valid 24 hours that requires the session to download.

### 3.5 Account deletion

Implements [[QR-ADR-008 - Account deletion clears everything|ADR-008]]:
1. User confirms; the dialog shows active dynamic codes and pages, and offers an export.
2. Accounts deletes the Identity user and API keys, and publishes `UserDeleted`.
3. Codes, Pages, Analytics and Files delete everything they own for that user.
4. Routing tombstones every short ID of that user (`target_id = null`, `status = tombstone`) and projects state `deleted`.
5. Redirect host serves the neutral page for those IDs. Nothing about the former owner remains.

Handlers are idempotent; a nightly job verifies that no rows remain for deleted users.

```mermaid
sequenceDiagram
  participant U as User
  participant A as API (Accounts)
  participant O as Outbox / worker
  participant M as Codes, Pages, Analytics, Files
  participant R as Routing
  U->>A: DELETE /v1/account (after warning + re-authentication)
  A->>A: delete Identity user, sessions, API keys; record UserDeleted
  A-->>U: 202 Accepted, signed out
  O->>M: UserDeleted → delete owned rows and files
  O->>R: UserDeleted → tombstone short IDs, state = deleted
  R-->>R: invalidate caches → neutral 410 page
```

Deletion requires re-entering the password (or a fresh Google sign-in) within the last 5 minutes.

## 4. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Identity provider | Hosted (Auth0, Clerk); self-hosted Keycloak; Auth.js in Next.js; ASP.NET Core Identity | **ASP.NET Core Identity** ([[QR-ADR-016 - Cookie authentication with ASP.NET Core Identity\|ADR-016]]). Hosted providers cost money per user at scale and hold user data elsewhere; Keycloak needs about 1 GB of RAM; Auth.js would put identity in the frontend, against [[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend\|ADR-019]] |
| Session transport | JWT in localStorage; JWT in memory + refresh cookie; HttpOnly session cookie | **HttpOnly cookie.** Simplest secure option when app and API share a registrable domain; revocation is immediate |
| Ownership | Resources owned by users; by workspaces | **Workspaces from day one**, so teams in M3 need no data migration |
| Deletion | Soft delete with grace period; immediate hard delete | **Immediate hard delete** after re-authentication, matching the promise in the terms; export offered first |
| Login | Passwords; magic links only | **Passwords + Google**, magic links considered later: email delivery in some markets is slow or lands in spam |

## 5. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Security | Threats and mitigations in [[QR Platform - Threat Model]] (spoofing, session theft, CSRF, account takeover) |
| Privacy | Minimal profile: email, optional display name; no phone number; deletion cascades |
| Reliability | Auth outage doesn't affect redirects or public pages |
| Observability | Security events (sign-in, failures, lockouts, 2FA, deletion) in a separate audit log without passwords or tokens |

## 6. Testing and rollout

Integration tests for every auth flow, lockout, session revocation, CSRF rejection without the antiforgery header, and cross-workspace access attempts on every endpoint (generated from the OpenAPI document). OWASP ZAP authenticated scan before M2 launch.

## 7. Open questions

| # | Question | Status |
| --- | --- | --- |
| 1 | Breached-password check needs an outbound call per registration or password change; acceptable? | Leaning yes |
| 2 | SMTP provider with good delivery to African mail providers | Open |

## 8. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | From TAS §5.4 and §11 (archived); added credentials policy, authorization model, export, alternatives |
