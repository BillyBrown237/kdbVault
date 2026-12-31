---
type: resource
created: 2026-12-29
tags: [vps, hosting, troubleshooting]
---
# VPS - Troubleshooting

What to look at when something is broken. Part of [[VPS]]. The commands are explained in the [[VPS - Cheat Sheet]].

## Where is the problem?

Follow the request from the outside to the inside, and stop at the first step that fails.

```mermaid
flowchart TD
  A["The site does not answer"] --> B{"Does ssh vps work?"}
  B -->|no| B1["Look at the provider's panel and console:<br/>is the server on?"]
  B -->|yes| C{"sudo docker ps -a:<br/>is the app healthy?"}
  C -->|no| C1["Read the app's logs"]
  C -->|yes| D{"Is the edge container up?"}
  D -->|no| D1["cd /opt/edge<br/>sudo docker compose logs nginx"]
  D -->|yes| E["Look at the error code below"]
```

## What the visitor sees

| Code or message | Who says it | Usual cause | What to do |
| --- | --- | --- | --- |
| "This service is not available right now" (`503`) | Nginx | The app is stopped, or its name or port in `/opt/edge/conf.d` is wrong | `sudo docker ps -a`. The name must be the *service* name, and the port the one *inside* the container |
| "Unrecognized name", or `ERR_SSL_UNRECOGNIZED_NAME_ALERT` | Nginx | No file in `conf.d` claims this address | Check `server_name`, then reload Nginx |
| Another TLS or certificate error | Nginx | The certificate is not there yet, or its renewal failed | [[VPS - Domains and HTTPS#If the certificate does not come\|If the certificate does not come]] |
| "Connection refused" | The server | Nothing listens on port 443 | Start Nginx in `/opt/edge` |
| "Connection timed out" | A firewall, or nobody | Wrong address in the `A` record, server off, or port 443 closed in Contabo's firewall | `dig +short A` for this address, then Contabo's panel |
| `413` | Nginx | The upload is bigger than 10 MB | `client_max_body_size` in the app's own file |
| `307` again and again, or "too many redirects" | The app | The API redirects to HTTPS by itself: an HTTPS port is set in its settings | [[VPS - Deploy an App#Open the API's health address\|Remove `ASPNETCORE_HTTPS_PORT`]] |
| The site has no styles or images | The app | The folder `.next/static`, or `public` if the project has one, is not in the image | [[VPS - Deploy an App#3. Write the Dockerfile\|Dockerfile]] |
| A Next.js form fails, but the pages work | The app | The app does not receive the public name | `X-Forwarded-Host` in `proxy.conf` |

## The container does not start

| In the logs or in `docker ps -a` | Cause | What to do |
| --- | --- | --- |
| `exec format error` | The image was built for another type of processor | Build it on GitHub, for the server's type (`uname -m`) |
| `Restarting` in a loop | The app stops at startup, often because a setting is missing | The first error in `sudo docker compose logs --tail 50` |
| `Exited (137)`, or it stops for no reason | Not enough memory | `sudo docker inspect NAME --format '{{.State.OOMKilled}}'`. If `true`, raise `mem_limit` or find the leak |
| `unhealthy`, but the app works | The health address does not answer `200` | `/health` mapped in development only ([[VPS - Deploy an App#Open the API's health address\|how to open it]]), or an API that redirects to HTTPS |
| `password authentication failed` | The password in `db.env` was changed after the first start | [[VPS - Deploy an App#The API, with PostgreSQL and Redis\|The two traps]] |
| `CultureNotFoundException` | The image has no culture data | Use `aspnet:11.0`, or a variant ending in `-extra` |
| `required variable TAG is missing a value` | The app was never started with the script | `sudo deploy-app APP/PART FULL_COMMIT_SHA`, for example `urlshortener/api` |
| `network edge declared as external, but could not be found` | The shared network is missing | `sudo docker network create edge` |

## The deployment fails

| Message | Cause | What to do |
| --- | --- | --- |
| `denied` or `unauthorized` while pulling | The server's GitHub token expired | Create a new one, then `sudo docker login ghcr.io -u BillyBrown237` |
| `manifest unknown` | No image has this name: the build failed, or the SHA is short | Use the 40 characters of a green run |
| `Permission denied (publickey)` in GitHub | The key's line is wrong in `authorized_keys`, or the secret is incomplete | [[VPS - Automatic Deploys#2. Create a key for the app\|Step 2]]. The secret needs the first and last lines of the key |
| `Host key verification failed` | `VPS_KNOWN_HOSTS` holds the comment line or the fingerprint instead of the key, `VPS_HOST` is not the same address as in it, or the server was reinstalled | Do [[VPS - Automatic Deploys#3. Give the key to GitHub\|step 3]] again. If the server was **not** reinstalled, stop and find out why |
| *The previous version runs again* | The new version is not healthy, or its migration failed | Visitors are safe. Read the new version's logs by starting it on the Mac with the same settings |
| *failed to resolve reference … not found* | The registry does not have this version. The server is signed in, otherwise it would say *denied* or *unauthorized* | On GitHub, look at the run of that commit on `main`: the job of the image is still going, or it failed. Check the version too: it is the commit of `main` |
| The API's run on GitHub says that an image of `urlshortener/web` cannot be downloaded, or the opposite | `VPS_DEPLOY_KEY` holds the other app's key | [[VPS - Automatic Deploys#3. Give the key to GitHub\|Step 3]]: each repository has its own key. Nothing was changed on the server |

## I am locked out of SSH

1. Try from another network: fail2ban may have banned your address for an hour.
2. Open the provider's emergency console and log in as `billy`, with the password.
3. `sudo fail2ban-client set sshd unbanip YOUR_IP`, or `sudo ufw allow OpenSSH`, or correct the file in `/etc/ssh/sshd_config.d/`.
4. `sudo sshd -t && sudo systemctl restart ssh.service`

## The disk is full

1. `df -h /`, then `sudo docker system df` to see what takes the space.
2. Usually old images: `sudo docker image prune -a --filter "until=336h"`.
3. System logs: `sudo journalctl --vacuum-size=200M`.
4. Anything else: `sudo du -xh / --max-depth=3 2>/dev/null | sort -h | tail -20`.

A PostgreSQL without disk space stops. Free some space **before** restarting it, and never delete files inside its volume.

## I think someone got in

1. In the provider's panel, cut the network or turn the server off. Don't delete it: it is the evidence.
2. From the Mac, change what was on the server: the database passwords, the API keys, the GitHub token, the R2 token and the deployment keys.
3. Look at the accounts too: provider, registrar, GitHub, and Cloudflare if the backups are there.
4. Build a **new** server from the backups ([[VPS - Backups#The whole server is lost|how]]). Don't clean the old one: you can never be sure.
5. If personal data was reachable, follow the project's incident note, for example [[URL Shortener - Incident Response]].

## Problems I met

Add a line each time something took more than ten minutes to understand.

| Date | What I saw | Cause | Solution |
| --- | --- | --- | --- |
| | | | |
