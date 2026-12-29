---
type: adr
project: "[[URL Shortener]]"
adr: "017"
status: accepted
date: 2026-12-29
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-017 · Put the admin dashboard on a private network with Tailscale

**Status:** accepted · **Date:** 2026-12-29 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

> **Supersedes [[URL-ADR-014 - Protect the admin dashboard with Cloudflare Access|ADR-014]].** It also changes one point of [[URL-ADR-015 - Run the admin dashboard as its own app on the VPS|ADR-015]], the dashboard's address; the rest of ADR-015 stays. Aniki decided the points under *Decided* on 2026-12-29, and accepted those under *Proposed* the same day.

## Context and problem

ADR-014 put Cloudflare Access in front of the admin dashboard ([[URL-E05]]). Later the same day Aniki decided against Cloudflare: the domain's DNS stays at Namecheap ([[URL-ADR-013 - Host version 1 on one VPS|ADR-013]]). Cloudflare Access needs the DNS at Cloudflare, so the dashboard needs another door.

The need has not changed. Whoever opens the dashboard can block any link and issue API keys. It has one user, and it must also work from a phone.

One fact limits the choice: browsers open a `.dev` address over HTTPS only. A private page therefore still needs a certificate that browsers trust, and Let's Encrypt cannot check an address it cannot reach.

## Decision drivers

- Nobody but Aniki gets in, and a stolen password alone is not enough
- The admin key never reaches a browser
- As little security code of our own as possible: established products first
- A valid HTTPS address, on a computer and on a phone
- One person operates it, on a server whose memory is shared
- It costs nothing beyond the VPS (NFR-006)

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Tailscale**, in a container next to the dashboard | Nothing of the dashboard is on the internet. Gives the page a name and a trusted certificate, and tells the dashboard who is there. Apps for Mac, iPhone and Android. No service of our own to run. $0 | An account at one more company, whose server is closed source. The free plan is for non-commercial use. Every device needs the app |
| **NetBird**, its hosted service (open source: BSD-3-Clause and AGPL-3.0) | Open source to the end, so it can be self-hosted later. Free for 5 users and 100 machines. Could keep the name `go-admin.dekoubrown.dev` | No certificate for a private page: Nginx would have to get it and then refuse strangers by address, so the door is on the internet after all. Its own HTTPS proxy is in beta. Nothing found on telling the app who is there |
| **Headscale** (BSD-3-Clause): Tailscale's apps with a server of our own | No company in the middle | One more service open to the internet, to update and back up, for one user. No certificates found in its feature list |
| **WireGuard** alone (GPL-2.0) | The smallest: no account, no company, free apps | No names, no certificates, no sign-in: a stolen key is enough. Keys are copied by hand to each device |
| **Pangolin** on the VPS (AGPL-3.0, or its commercial licence) | Open source, private pages, its own sign-in, apps for phones | Three more containers, and it wants ports 80 and 443, which Nginx uses |
| ZeroTier, Nebula, EasyTier, Netmaker, OpenZiti, Octelium | Each builds a private network | None describes a trusted certificate for a private page. Netmaker and Octelium name no phone app, EasyTier no iPhone app |
| A passkey login in the dashboard, on a public page | Nothing to install on a device | The login page is open to the internet. The dashboard would need a database, and more security code to write, test and update |

## Decision

We choose **Tailscale, in a container next to the dashboard**.

**Decided by Aniki on 2026-12-29:**
- No Cloudflare in front of the server.
- The dashboard is on a private network: only Aniki's own devices can reach it.

**Proposed by Claude, accepted by Aniki on 2026-12-29:**
- **The network is Tailscale's,** on its free Personal plan. The shortener is non-commercial today ([[URL Shortener - Threat Model|threat model]], open question 1). If it ever earns money, this plan no longer fits: pay, or move to another network.
- **Nothing is installed on the server itself.** Tailscale runs in a container named `go-admin`, and the dashboard shares its network. The dashboard listens to that container only, and no port is published. Nginx does not know it.
- **The address is `https://go-admin.<network>.ts.net`,** where Tailscale chooses `<network>`. It replaces `go-admin.dekoubrown.dev`: see the certificate problem above.
- **Aniki signs in to Tailscale with GitHub.** That account already has two-factor authentication (NFR-012) and already controls the code, so there is no new account to protect. Tailscale cannot move a network away from GitHub later: changing means starting a new network.
- **Two rules in the network.** Aniki's devices reach the dashboard on port 443 and nothing else. The dashboard's container cannot open a connection to any device.
- **A device signs in again every 30 days.** Tailscale's default is 180.
- **The dashboard still checks who is there.** Tailscale adds the signed-in name to each request. Each page and each action compares it with the one name allowed; anything else gets `403`, and the API is not called. This replaces the check of Access's signed token, so the package `jose` is not needed.
- **Carried over from ADR-014:** a missing setting closes the door, so the dashboard does not start without the allowed name; only `npm run dev` works without it, with a stand-in user. The dashboard has an admin key of its own, which can be revoked alone.

```mermaid
flowchart LR
  A["Aniki's Mac or phone<br/>Tailscale app"] -->|"private, encrypted"| TS
  X[Stranger] -->|"HTTPS"| NG["Nginx<br/>does not know the dashboard"]
  subgraph VPS["VPS"]
    subgraph N["One shared network, no published port"]
      TS["Tailscale container<br/>go-admin, HTTPS"] -->|"adds the signed-in name"| D["Dashboard<br/>checks the name"]
    end
    D -->|"its own admin key"| API["API"]
    NG --> API
  end
```

## Consequences

- Good: a stranger has nothing to attack, not even a sign-in page. A flaw in the dashboard's pages is out of reach.
- Good: less code than ADR-014: no token to verify, no signing keys to fetch.
- Good: Tailscale cannot read the traffic, unlike a proxy in front.
- Good: staging ([[URL-124]]) and QR Platform's private pages can use the same network later.
- Bad: every device needs the Tailscale app, switched on. iPhone and Android run one VPN at a time.
- Bad: on a device that is signed in, nothing more is asked. Access would have asked again after 8 hours. An unlocked phone opens the dashboard until its 30 days end or the device is removed.
- Bad: the signed-in name is a plain header, not a signed proof. It can be believed only because nothing but Tailscale's container reaches the dashboard, and that has to be proven ([[URL-132]]).
- Bad: whoever takes Aniki's GitHub or Tailscale account can add a device. *Tailnet Lock*, on the free plan too, stops that, but needs two signing devices and careful recovery codes. Not proposed for now.
- Bad: Tailscale learns which device connects to which, and when. The [[URL Shortener - Data Protection Impact Assessment|DPIA]] names it.
- Bad: the name `go-admin.<network>.ts.net` is written in the public lists of certificates. It leads nowhere from outside the network.

Facts read on 2026-12-29:

| Topic | What the official page says |
| --- | --- |
| Price | Personal is $0, "Free forever", up to 6 users, 50 tagged resources, "only suitable for non-commercial use" ([pricing](https://tailscale.com/pricing)). Whether a payment card is asked was not found |
| Private page | *Serve* gives a page to the network only, over HTTPS, with "an automatically provisioned TLS certificate" ([Serve](https://tailscale.com/kb/1242/tailscale-serve)) |
| Who is there | The header `Tailscale-User-Login` holds the name. The same header sent by a visitor is removed. The app must listen on localhost only, or someone could forge it ([Serve](https://tailscale.com/kb/1312/serve)) |
| Container | One Tailscale container per app, which shares its network with it ([Tailscale's guide](https://tailscale.com/blog/docker-tailscale-guide)) |
| Public by mistake | *Funnel* publishes a page to the internet. It works only if the network's rules allow it ([Funnel](https://tailscale.com/kb/1223/funnel)): ours must not |
| Rules | By default every device reaches every other. Once rules are written, what they do not allow is refused ([access rules](https://tailscale.com/kb/1018/acls)) |
| Ends of sign-ins | 180 days by default, 1 to 180 possible. A tagged server does not expire ([key expiry](https://tailscale.com/kb/1028/key-expiry)) |
| Sign-in | Through GitHub, Google, Apple, Microsoft or a passkey; the second step is the provider's. A network cannot be moved from or to GitHub or Apple ([providers](https://tailscale.com/kb/1013/sso-providers)) |
| Traffic | "Tailscale cannot read your traffic"; it does get which devices connect to which ([security](https://tailscale.com/security)). The client is BSD-3-Clause ([licence](https://github.com/tailscale/tailscale/blob/main/LICENSE)), the coordination server closed source ([open source](https://tailscale.com/opensource)) |
| Phones | iOS and Android allow one VPN at a time ([other VPNs](https://tailscale.com/kb/1105/other-vpns)) |
| The others | [NetBird](https://netbird.io/pricing), [its zones](https://docs.netbird.io/manage/dns/custom-zones), [its proxy](https://docs.netbird.io/manage/reverse-proxy) · [Headscale](https://headscale.net/stable/about/features/) · [WireGuard](https://www.wireguard.com/) · [Pangolin](https://docs.pangolin.net/self-host/quick-install) · [ZeroTier](https://www.zerotier.com/pricing/) · [Nebula](https://github.com/slackhq/nebula) · [EasyTier](https://github.com/EasyTier/EasyTier) · [Netmaker](https://github.com/gravitl/netmaker) · [OpenZiti](https://github.com/openziti/ziti) · [Octelium](https://github.com/octelium/octelium) |

## Confirmation

- Tests: no name, another name, several names all get `403`, for a page and for an action, and the API is not called ([[URL-126]]).
- From the internet, from a device outside the network and from another container on the server, the dashboard does not answer ([[URL-132]]).
- Checked when it is set up, because no page read says it: whether a payment card is asked, and that the certificate renews by itself. Its date is looked at before its 90 days end ([[URL-132]]).

## Links

- Supersedes [[URL-ADR-014 - Protect the admin dashboard with Cloudflare Access|ADR-014]]
- [[URL-126]] · [[URL-132]] · [[URL-ADR-013 - Host version 1 on one VPS|ADR-013]] · [[URL-ADR-015 - Run the admin dashboard as its own app on the VPS|ADR-015]] · [[URL Shortener - Threat Model|Threat model]] (T7, T23 to T26) · [[URL Shortener - Brief]] (NFR-015, NFR-016)
