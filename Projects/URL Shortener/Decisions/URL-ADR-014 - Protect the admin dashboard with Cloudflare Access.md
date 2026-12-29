---
type: adr
project: "[[URL Shortener]]"
adr: "014"
status: superseded
date: 2026-12-29
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-014 · Protect the admin dashboard with Cloudflare Access

**Status:** superseded by [[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale|ADR-017]] on 2026-12-29 · **Date:** 2026-12-29 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

> Aniki decided the points under *Decided* on 2026-12-29, and accepted those under *Proposed* the same day, with the plan of [[URL-E05]].

## Context and problem

Aniki wants an admin dashboard ([[URL-E05]]). Whoever opens it can block any link and issue API keys, so the way in is the main security decision. It has one user, and it must also work from a phone.

The rest of the project has no accounts: programs call the API with keys, and visitors need nothing. So there is no sign-in to reuse.

## Decision drivers

- Nobody but Aniki gets in, and a stolen password alone is not enough
- The admin key never reaches a browser
- As little security code of our own as possible: established products first
- One person operates it, on a server whose memory is shared ([[URL-ADR-013 - Host version 1 on one VPS|ADR-013]])
- It costs nothing beyond the VPS (NFR-006)

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Cloudflare Access in front of the dashboard, and the dashboard checks Access's proof | A stranger is stopped before reaching the server. The second step can be a fingerprint, a security key or an authenticator app. No login page, password or session to write. Free for up to 50 users | Needs Cloudflare in front, as ADR-013 proposes. Whoever takes the Cloudflare account gets in. Signing up asks for payment details, also for the free plan |
| No public address: an SSH tunnel, or a private network such as Tailscale or the lesser-known NetBird | A stranger cannot even try | Every device must be set up, a phone included. One more program to run and keep updated |
| A passkey login in the dashboard, with a library such as Better Auth (MIT) | Does not depend on Cloudflare. A fingerprint signs in | The login page is open to the internet. The passkeys need a database, which the dashboard would not have otherwise. More security code to write, test and update |
| A login server of our own: Pocket ID (BSD-2-Clause) with oauth2-proxy (MIT), or Authelia (Apache-2.0) | One login for every future app, [[QR Platform]] included | One or two more services to update, back up and give memory to, for one user |

## Decision

We choose **Cloudflare Access in front of the dashboard, and the dashboard checks Access's proof**.

**Decided by Aniki on 2026-12-29:**
- Cloudflare Access asks who is there before a request reaches the server.
- The dashboard is at `https://go-admin.dekoubrown.dev`, on the VPS.
- The admin key stays on the server.

**Proposed by Claude, accepted by Aniki on 2026-12-29:**
- **Who gets in:** one email address, Aniki's. Every other identity is refused, by Access and again by the dashboard.
- **How:** the Cloudflare account itself is the identity, limited to the members of that account. It is Access's default for a new organization, and it adds no provider. A second step is asked by Access: a fingerprint, a face or a security key.
- **How long:** a session lasts 8 hours. Access's default is 24.
- **The dashboard trusts nobody, Access included.** Each page and each action checks the token that Access adds to the request: its signature, its issuer, the application it was made for, its dates and the email address. Without a valid one it answers `403` and calls nothing. The library is `jose` (MIT).
- **A missing setting closes the door.** Without Access's settings the dashboard does not start. Only `npm run dev` works without them, with a stand-in user.
- **A key of its own:** the dashboard gets an admin key made for it, so it can be revoked without touching another one.

```mermaid
flowchart LR
  A["Aniki's browser"] -->|"1. sign in, second step"| CA["Cloudflare Access"]
  CA -->|"2. request with a signed token"| NG["Nginx"]
  subgraph VPS["VPS"]
    NG --> D["Dashboard<br/>3. checks the token again"]
    D -->|"4. admin key"| API["API"]
  end
```

## Consequences

- Good: a flaw in the dashboard's pages is out of a stranger's reach.
- Good: someone who finds the server's address, or another container on it, has no token and gets `403`.
- Good: the same Access organization can protect staging ([[URL-124]]) and other apps later.
- Bad: the Cloudflare account becomes the key to the dashboard. It already controls the domain and sees the traffic; its two-factor authentication (NFR-012) matters even more.
- Bad: when Cloudflare is down, so is the dashboard. The command line tool still issues and revokes keys, and an admin key still blocks a link through the API inside the server.
- Bad: when a session ends while a page is open, the next action is sent to the sign-in page and fails. The dashboard has to say so.
- Bad: Cloudflare keeps the sign-in log for up to 24 hours only on the free plan.

Facts read on 2026-12-29:

| Topic | What the official page says |
| --- | --- |
| Price | The free plan is $0 for up to 50 users, with logs kept up to 24 hours ([plans](https://www.cloudflare.com/plans/sase-zero-trust.md)). When signing up, payment details are asked: on the free plan "this step is still needed but you will not be charged" ([setup](https://developers.cloudflare.com/cloudflare-one/setup/)) |
| Identity | A new organization uses the Cloudflare account as its default login, limited to the account's members ([Cloudflare as identity provider](https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/cloudflare/)). A one-time code by email can be added ([one-time PIN](https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/one-time-pin/)) |
| Second step | Access can ask for an authenticator app, a security key or biometrics itself ([independent MFA](https://developers.cloudflare.com/cloudflare-one/access-controls/access-settings/independent-mfa/)). The page does not say which plans include it |
| The token | Sent as `Cf-Access-Jwt-Assertion`. "Your origin must validate the token to reject requests that bypass Access" ([application token](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/application-token/)). The signing keys change every 6 weeks ([validate JWTs](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/)) |
| Next.js | The proxy "should not be your only line of defense": check where the data is read, and in every action (Next.js 16.5.3's own guide, *Authentication*) |
| Licences | Read on each project's GitHub page |

## Confirmation

- Tests: no token, an expired one, one made for another application and one of another person all get `403`, for a page and for an action, and the API is not called ([[URL-126]]).
- From outside, a request that goes around Access gets nothing ([[URL-132]]).
- [[URL-ADR-013 - Host version 1 on one VPS|ADR-013]] is accepted with Cloudflare in front. If it is not, this ADR falls with it.
- Checked when Access is set up: the second step works on the free plan. If it does not, the two-factor authentication of the Cloudflare account is the second step.

## Links

- [[URL-126]] · [[URL-132]] · [[URL-ADR-013 - Host version 1 on one VPS|ADR-013]] · [[URL-ADR-015 - Run the admin dashboard as its own app on the VPS|ADR-015]] · [[URL Shortener - Threat Model|Threat model]] (T7, T23 to T26) · [[URL Shortener - Brief]] (NFR-015, NFR-016)
