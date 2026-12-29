---
type: resource
created: 2026-12-29
tags: [vps, hosting, hub]
---
# VPS

How my server works, how to use it, and how to put an app or an API on it. Start here.

> [!warning] Not tried on the server yet
> These notes were written on 2026-12-29 from the official documentation. Tested on the Mac: the deployment script with its return to the previous version, the API's Compose file, the health checks, and a backup with its restore (with stand-ins for the encryption and the upload). Not run: the Dockerfiles, and every Ubuntu, Nginx, Cloudflare and GitHub step. When a step behaves differently on the server, correct the note.

## Which note do I need?

| I want to… | Note | How often |
| --- | --- | --- |
| Turn the new server into a safe one | [[VPS - Setup]] | Once |
| Give an app an address with HTTPS | [[VPS - Domains and HTTPS]] | Once, then one record per app |
| Put an app or an API on the server | [[VPS - Deploy an App]] | Once per app |
| Deploy with a `git push` | [[VPS - Automatic Deploys]] | Once per app |
| Not lose my data | [[VPS - Backups]] | Once, then a restore test every month |
| Find a command | [[VPS - Cheat Sheet]] | Every day |
| Repair something | [[VPS - Troubleshooting]] | When it breaks |

The first five are in the right order for a new server.

## How it works

A VPS is a Linux computer in a data centre that I rent and control over SSH. Nothing on it is managed for me: updates, backups and security are my work.

```mermaid
flowchart LR
  V[Visitor] -->|HTTPS| CF["Cloudflare<br/>DNS, certificate, protection"]
  GH["GitHub Actions<br/>builds the image"] -->|"SSH: run version X"| S
  ME["My Mac"] -->|SSH| S
  subgraph S["VPS, Ubuntu 24.04"]
    NG["Nginx<br/>/opt/edge"]
    A["App 1<br/>/opt/apps/notes"]
    B["App 2<br/>/opt/apps/notes-api"]
    DB[("Its database")]
    NG --> A
    NG --> B
    B --> DB
  end
  CF -->|HTTPS| NG
```

Five rules keep it simple:

1. **Every app runs in Docker.** Nothing is installed on the server for one app.
2. **One folder per app**, `/opt/apps/<app>`, with its Compose file and its secrets. Removing an app is removing its folder and its containers.
3. **Only Nginx is open to the internet**, and only through Cloudflare. An app or a database never publishes a port.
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
| Origin certificate | Cloudflare's certificate that encrypts the way between Cloudflare and the server |

## My server

Fill this in once. The commands are in [[VPS - Setup#1. Look at the server|Setup, step 1]].

| Fact                               | Value                                          |
| ---------------------------------- | ---------------------------------------------- |
| Provider and plan                  | Contabo                                        |
| Region                             | Europe                                         |
| Price and renewal date             | 6.99$ -- Mar 15 2027                           |
| Processor (`uname -m`)             |                                                |
| Cores, memory, disk                |                                                |
| System                             | Ubuntu 24.04 (security updates until May 2029) |
| Emergency console at the provider  |                                                |
| Domain                             | `dekoubrown.dev`                               |
| Domain's registrar                 | NameCheap                                      |
| Origin certificate expires on      |                                                |
| GitHub token for images expires on |                                                |

> [!note] What not to write here
> No password, key or token: those go in a password manager. Leave the server's IP address out too. Cloudflare hides it from visitors, and `~/.ssh/config` on the Mac already knows it under the name `vps`.

## What runs on it

Add a line for each app before deploying it. The naming rule: `<project>.dekoubrown.dev` for a site and `<project>-api.dekoubrown.dev` for its API.

| App (folder and service) | Address | Port inside | Repository | State |
| --- | --- | --- | --- | --- |
| `edge` (Nginx) | — | 443 | | To install |
| `go-api` | `go-api.dekoubrown.dev` | 8080 | `UrlShortener-api` | Planned: [[URL-110]] |
| `go` | `go.dekoubrown.dev` | 3000 | `UrlShortener-web` | Planned: [[URL-114]] |
| QR Platform | | | | Later: [[QR Platform - DD-006 Infrastructure and Deployment\|DD-006]] |

## Every month

- [ ] `sudo apt update && sudo apt upgrade`: Docker is not part of the automatic updates
- [ ] Restore one backup into an empty database ([[VPS - Backups#Restore|how]])
- [ ] Look at the disk and the memory ([[VPS - Cheat Sheet#Is the server healthy?|how]])
- [ ] Look at the two expiry dates in the table above

## Decisions

These notes follow what the projects already decided or proposed. Three points are still mine to settle:

- [ ] Accept or change [[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare|URL-ADR-013]], which puts Cloudflare in front of the server
- [ ] Which server is it? QR Platform counts on an existing Contabo VPS ([[QR-ADR-004 - Contabo VPS first, migrate when funded|QR-ADR-004]]), and the URL Shortener Brief describes a new one without naming the provider (open question 15)
- [ ] Where the server's own files live (`/opt/edge` and the scripts). [[URL-122]] proposes a Git repository of their own

Where these notes differ from [[QR Platform - DD-006 Infrastructure and Deployment|QR Platform's DD-006]]: one Nginx serves the whole server instead of one per project, the folders are `/opt/edge` and `/opt/apps/<app>` instead of `/opt/qrp/<stack>`, and only port 443 is published. DD-006 needs an update when QR Platform moves in.

**Why no control panel?** Coolify and Dokploy put buttons on top of the same Docker containers. DD-006 chose plain scripts: nothing hidden, and no extra service with full access to everything. The images stay the same, so a panel can still come later.
