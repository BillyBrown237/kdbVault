---
type: resource
created: 2026-12-29
tags: [vps, hosting, hub]
---
# VPS

How my server works, how to use it, and how to put an app or an API on it. Start here.

> [!warning] Not tried on the server yet
> These notes were written on 2026-12-29 from the official documentation. Tested on the Mac: the deployment script with its return to the previous version, the Compose file of the URL Shortener's API (with a stand-in for the API's image), the health checks, the commands inside the Dockerfiles, a backup with its restore (with stand-ins for the encryption and the upload), and Nginx's files with their certificates (with a stand-in for Let's Encrypt). Not run: the building of the images, and every step on Ubuntu, Contabo, Namecheap, Cloudflare and GitHub. When a step behaves differently on the server, correct the note.

## Which note do I need?

| I want to… | Note | How often |
| --- | --- | --- |
| Turn the new server into a safe one | [[VPS - Setup]] | Once |
| Give an app an address with HTTPS | [[VPS - Domains and HTTPS]] | Once, then one file per app |
| Put an app or an API on the server | [[VPS - Deploy an App]] | Once per app |
| Deploy with a `git push` | [[VPS - Automatic Deploys]] | Once per app |
| Not lose my data | [[VPS - Backups]] | Once, then a restore test every month |
| Find a command | [[VPS - Cheat Sheet]] | Every day |
| Repair something | [[VPS - Troubleshooting]] | When it breaks |
| Put Cloudflare in front of the server | [[VPS - Cloudflare Alternative]] | Not used, kept in case I change my mind |

The first five are in the right order for a new server.

## How it works

A VPS is a Linux computer in a data centre that I rent and control over SSH. Nothing on it is managed for me: updates, backups and security are my work.

```mermaid
flowchart LR
  V[Visitor] -->|HTTPS| NG
  GH["GitHub Actions<br/>builds the image"] -->|"SSH: run version X"| S
  ME["My Mac"] -->|SSH| S
  subgraph S["VPS, Ubuntu 24.04"]
    NG["Nginx<br/>/opt/edge"]
    A["Website<br/>/opt/apps/urlshortener/web"]
    B["API<br/>/opt/apps/urlshortener/api"]
    DB[("PostgreSQL<br/>and Redis")]
    NG --> A
    NG --> B
    A --> B
    B --> DB
  end
```

Five rules keep it simple:

1. **Every app runs in Docker.** Nothing is installed on the server for one app.
2. **One folder per app, and one inside it for each part**: `/opt/apps/<app>/api`, `/web`, `/workers`… Each part has its own Compose file and secrets, and is deployed alone. Removing an app is removing its folder and its containers.
3. **Only Nginx is open to the internet.** An app or a database never publishes a port.
4. **GitHub builds, the server only runs.** The server has no source code and no SDK.
5. **What is not backed up outside the server is already lost.**

| Word | Meaning here |
| --- | --- |
| SSH | The encrypted connection used to type commands on the server |
| Image | A packaged version of an app, ready to run. Mine are named after the Git commit |
| Container | A running copy of an image. It can be deleted and started again at any time |
| Volume | The place where a container keeps data that must survive, such as a database |
| Registry | Where images are stored. I use GitHub's, `ghcr.io` |
| Compose | The file that says which containers make up an app |
| Reverse proxy | Nginx: it receives every request and hands it to the right app |
| Certificate | What proves an address is mine and makes HTTPS work. Let's Encrypt gives it for free, and Nginx renews it |

## My server

Fill this in once. The commands are in [[VPS - Setup#1. Look at the server|Setup, step 1]].

| Fact                               | Value                                                                                                                                                                                                       |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Provider and plan                  | Contabo                                                                                                                                                                                                     |
| Region                             | European Union: the panel says no more. Probably Lauterbourg, in France ([Contabo's blog](https://contabo.com/blog/contabo-eu-data-centers-latency-gdpr/)), not confirmed for this server                   |
| Price and renewal date             | $6.99 a month, paid for one year. **Expires on 2027-03-15**                                                                                                                                                 |
| Processor (`uname -m`)             | `x86_64`: it runs `amd64` images                                                                                                                                                                            |
| Cores, memory, disk                | 4 cores, 7.8 GiB, 145 GiB (read on 2026-12-29)                                                                                                                                                              |
| System                             | Ubuntu 24.04.5 (security updates until May 2029)                                                                                                                                                            |
| Emergency console at the provider  | VNC. Customer Panel: Servers & Hosting → More → VNC Control ([Contabo's guide](https://help.contabo.com/en/support/solutions/articles/103000407800-how-to-connect-to-your-server-using-vnc)). Not tried yet |
| Domain                             | `dekoubrown.dev`                                                                                                                                                                                            |
| Domain's registrar                 | NameCheap                                                                                                                                                                                                   |
| GitHub token for images expires on | 90 days (Mar 29 2027)                                                                                                                                                                                       |

> [!note] What not to write here
> No password, key or token: those go in a password manager. Leave the server's IP address out too: it is public in the DNS, but nothing here needs it, and `~/.ssh/config` on the Mac already knows it under the name `vps`.

## What runs on it

Add a line for each app before deploying it. The naming rule: `<project>.dekoubrown.dev` for a site and `<project>-api.dekoubrown.dev` for its API.

| Folder | Service | Address | Port inside | Repository | State |
| --- | --- | --- | --- | --- | --- |
| `/opt/edge` | `nginx` | — | 80 and 443 | | Running since 2026-12-29 |
| `urlshortener/api` | `go-api` | `go-api.dekoubrown.dev` | 8080 | `UrlShortener-api` | Planned: [[URL-110]] |
| `urlshortener/web` | `go` | `go.dekoubrown.dev` | 3000 | `UrlShortener-web` | Planned: [[URL-114]] |
| `urlshortener/admin` | `go-admin` | private network only, no line in Nginx | | `UrlShortener-admin` | Planned: [[URL-132]] |
| QR Platform | | | | | Later: [[QR Platform - DD-006 Infrastructure and Deployment\|DD-006]] |

## Don't forget

- [ ] Decide whether to keep this server and this plan. Contabo's [terms](https://contabo.com/en/legal/terms-and-conditions/) (December 2025) extend the contract by the same period unless it is cancelled four weeks before its end, so by 2027-02-15 📅 2027-02-08
- [ ] If I keep it: check that the renewal is paid before 2027-03-15, and that the last backup is outside the server 📅 2027-03-01

## Every month

- [ ] `sudo apt update && sudo apt upgrade`: Docker is not part of the automatic updates
- [ ] Restore one backup into an empty database ([[VPS - Backups#Restore|how]])
- [ ] Look at the disk and the memory ([[VPS - Cheat Sheet#Is the server healthy?|how]])
- [ ] Look at the certificates' dates ([[VPS - Domains and HTTPS#The certificates|how]]): nobody warns me when a renewal fails
- [ ] Look at the expiry date of the GitHub token in the table above

## Decisions

These notes follow what the projects already decided or proposed. What is settled, and what is still mine to settle:

- [x] Cloudflare in front of the server? No: the domain stays at Namecheap, and [[VPS - Cloudflare Alternative|the other way]] is kept in case I change my mind ✅ 2026-12-29
- [x] Private pages, such as the admin dashboard of the URL Shortener: on a private network that only my devices reach, not on the internet ✅ 2026-12-29
- [x] Accept [[URL-ADR-013 - Host version 1 on one VPS|URL-ADR-013]] (this server) and [[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale|URL-ADR-017]] (Tailscale for the private network) ✅ 2026-12-29
- [x] Which server is it? This one, for every project until I say otherwise: the URL Shortener, [[QR Platform]] and my other APIs ✅ 2026-12-29
- [ ] Where the server's own files live (`/opt/edge` and the scripts). [[URL-122]] proposes a Git repository of their own

> [!warning] The memory is shared by everything
> QR Platform's design ([[QR Platform - DD-006 Infrastructure and Deployment|DD-006]], §3.2) counts on all 8 GB for itself: about 5.5 GB of limits, and the rest for the system. The URL Shortener needs about 2 GB more with the limits of [[VPS - Deploy an App|the example]]. Before QR Platform moves in, measure what the shortener really uses (`sudo docker stats`) and lower the limits, or take a bigger plan.

Where these notes differ from [[QR Platform - DD-006 Infrastructure and Deployment|QR Platform's DD-006]]: one Nginx serves the whole server instead of one per project, the folders are `/opt/edge` and `/opt/apps/<app>/<part>` instead of `/opt/qrp/<stack>`, only Nginx publishes ports, and there is no Cloudflare in front. DD-006 needs an update when QR Platform moves in.

**Why no control panel?** Coolify and Dokploy put buttons on top of the same Docker containers. DD-006 chose plain scripts: nothing hidden, and no extra service with full access to everything. The images stay the same, so a panel can still come later.
