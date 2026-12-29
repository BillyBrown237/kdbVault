---
type: resource
created: 2026-12-29
tags: [vps, hosting, docker, cheat-sheet]
---
# VPS - Cheat Sheet

The commands of every day. Part of [[VPS]]. The example is `go-api`, the API of the [[URL Shortener]]. For another app, change the name.

## Connect

| I want to… | Command |
| --- | --- |
| Open a terminal on the server | `ssh vps` |
| Send a file | `scp file.txt vps:/tmp/` |
| Fetch a file | `scp vps:/tmp/file.txt .` |
| Leave | `exit` |

## An app

First go to its folder: `cd /opt/apps/urlshortener/api`

| I want to… | Command |
| --- | --- |
| See if it runs | `sudo docker compose ps` |
| Follow its logs (Ctrl+C to stop) | `sudo docker compose logs -f --tail 100 go-api` |
| Logs of the last hour | `sudo docker compose logs --since 1h go-api` |
| Restart it as it is | `sudo docker compose restart go-api` |
| Apply a change in `app.env` or `compose.yaml` | `sudo docker compose up -d` |
| Stop it, and keep its data | `sudo docker compose stop` |
| Know which version runs | `cat .env` |
| See the earlier versions | `tail deployments.log` |
| Start another version | `sudo deploy-app urlshortener/api FULL_COMMIT_SHA` |
| Open a shell inside | `sudo docker compose exec go-api bash` |

## Its database

| I want to… | Command |
| --- | --- |
| Type SQL | `sudo docker compose exec db sh -c 'psql -U "$POSTGRES_USER" "$POSTGRES_DB"'` |
| See its size | the same, then `\l+` |
| Save it outside the server now | `sudo systemctl start vps-backup` |

**From Rider or DataGrip**, through SSH, with no port opened to the internet. On the server, ask for the database's address inside Docker:

```bash
sudo docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' go-api-db-1
```

On the Mac, open the tunnel with that address and leave it open. The database is then at `localhost:5433`. The address changes when the container is created again.

```bash
ssh -N -L 5433:DATABASE_IP:5432 vps
```

## Nginx

| I want to… | Command |
| --- | --- |
| Test the files, then apply them | `cd /opt/edge && sudo docker compose exec nginx nginx -t && sudo docker compose exec nginx nginx -s reload` |
| Follow the requests | `cd /opt/edge && sudo docker compose logs -f --tail 50 nginx` |

## Is the server healthy?

| I want to see… | Command | Worry when |
| --- | --- | --- |
| Every container | `sudo docker ps -a` | *unhealthy*, *Restarting* or *Exited* |
| Memory and processor per app | `sudo docker stats --no-stream` | An app stays close to its limit |
| Memory of the server | `free -h` | *available* is under 10% |
| Disk | `df -h /` | More than 80% used |
| What fills Docker's part of the disk | `sudo docker system df` | |
| Services that failed | `systemctl --failed` | The list is not empty |
| How long it has been running | `uptime` | A restart you did not expect |
| Last backup | `systemctl list-timers vps-backup.timer` | *LAST* is older than a day |
| Failed logins that were blocked | `sudo fail2ban-client status sshd` | |

## Update

| What | How |
| --- | --- |
| Ubuntu's security updates | They install themselves at night |
| Everything else, Docker included | `sudo apt update && sudo apt upgrade`, every month |
| Does it need a restart? | `ls /var/run/reboot-required` |
| Nginx and PostgreSQL, small versions | In the app's folder: `sudo docker compose pull nginx` (or `db`), then `sudo docker compose up -d` |
| PostgreSQL, from 18 to 19 | Not like this: [[VPS - Deploy an App#5. Create the app's folder on the server\|a backup and a restore]] |

## Clean up

Old images take the most space. This deletes the ones that no container uses and that are older than two weeks. GitHub still has them, so a rollback only takes longer.

```bash
sudo docker image prune -a --filter "until=336h"
```

> [!danger] Two commands that delete data
> `docker compose down -v` and `docker volume prune -a` can delete databases. Neither has an undo.
