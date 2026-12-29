---
type: resource
created: 2026-12-29
tags: [vps, hosting, backup, postgresql, how-to]
---
# VPS - Backups

Every night, an encrypted copy of each database and of the server's files goes to another company's storage. Part of [[VPS]]. For the URL Shortener this is the work of [[URL-123]].

```mermaid
flowchart LR
  DB[("Databases")] --> E
  F["/opt/edge, /opt/apps<br/>and the scripts"] --> E["Encrypted on the server<br/>(age)"]
  E --> R2["Cloudflare R2<br/>locked, then deleted after N days"]
  E -.->|"done"| H["Healthchecks.io"]
  H -.->|"nothing came"| M["Email to me"]
```

> [!warning] The provider's snapshots are not enough
> They disappear with the account, and a copy of a running database can be unusable. They are a good extra, not a replacement.

**My choices to confirm** (proposals, also open in [[URL-123]]):

- [ ] The place: Cloudflare R2, with 10 GB free a month. Backblaze B2 is the other candidate in QR Platform's design
- [ ] The time: copies are locked for 7 days and deleted after 30. A copy keeps personal data longer than the app does, so this belongs in the app's privacy documents
- [ ] The alert: an email from Healthchecks.io, free for 20 checks

## 1. Create the encryption key

The server can encrypt, but it cannot decrypt. If it is hacked, the old copies stay unreadable.

**Mac**

```bash
brew install age
```

```bash
age-keygen -pq=false -o vps-backup-key.txt
```

> [!warning] `-pq=false` is needed
> Recent versions of age create a new kind of key (`age1pq…`) that the version in Ubuntu 24.04, 1.1.1, does not know. The public key must start with `age1` and **not** with `age1pq`. The Mac may warn that this kind of key is old. When the server moves to a newer Ubuntu, create a new key and keep the old one for the old copies.

Put the whole file in the password manager **and** in a second place outside the server, then delete it from the Mac. Without this key, every backup is useless. Keep the public key for step 4.

## 2. Create the storage

In Cloudflare, **R2 object storage → Overview**:

1. Create a bucket named `vps-backups`.
2. In its **Settings → Bucket lock rules**, add a rule: keep for 7 days. During that time nobody can delete or overwrite a copy, not even with the server's key.
3. In **Settings → Object Lifecycle Rules**, add a rule: delete after 30 days.
4. Back in **Overview → Account Details → API Tokens → Manage**, create a token with **Object Read & Write**, for this bucket only. Note the access key, the secret and the endpoint.

## 3. Create the alarm

On [healthchecks.io](https://healthchecks.io/), create a check named `vps-backup`: period **1 day**, grace time **1 hour**. Note its address, `https://hc-ping.com/…`.

The script calls it when everything succeeded. If the call does not come, because the backup failed or because the server is dead, you get an email.

## 4. Configure the server

```bash
sudo apt install -y age rclone
```

```bash
sudo install -d -m 700 /root/.config/rclone && sudo nano /root/.config/rclone/rclone.conf
```

```ini
[backups]
type = s3
provider = Cloudflare
access_key_id = ACCESS_KEY
secret_access_key = SECRET
region = auto
endpoint = https://ACCOUNT_ID.r2.cloudflarestorage.com
no_check_bucket = true
```

```bash
sudo nano /etc/vps-backup.conf
```

```bash
RECIPIENT="age1…"
REMOTE="backups:vps-backups"
PING_URL="https://hc-ping.com/…"
```

```bash
sudo chmod 600 /root/.config/rclone/rclone.conf /etc/vps-backup.conf
```

## 5. Install the script

It finds the databases by itself: every `/opt/apps/<app>/<part>/compose.yaml` that has a service named `db`. A new app is backed up from its first night, with nothing to change here. A Compose file in another place is **not** backed up.

```bash
sudo nano /usr/local/sbin/vps-backup
```

```bash
#!/usr/bin/env bash
# vps-backup: sends an encrypted copy of every app's PostgreSQL database and of the server's files outside the server.
set -euo pipefail
umask 077

readonly APPS_DIR=/opt/apps
readonly CONFIG_FILE=/etc/vps-backup.conf
# Paths without their first slash. A path that does not exist makes the backup fail: remove what this server does not have.
readonly SERVER_FILES=(
  opt/edge
  opt/apps
  usr/local/sbin
  etc/vps-backup.conf
  root/.config/rclone/rclone.conf
  etc/systemd/system/vps-backup.service
  etc/systemd/system/vps-backup.timer
)

source "$CONFIG_FILE"
stamp="$(date -u +%Y-%m-%dT%H%M%SZ)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

send() {
  [[ -s "$1" ]] || { echo "vps-backup: $1 is empty" >&2; exit 1; }
  rclone copyto "$1" "$REMOTE/$2"
  echo "vps-backup: sent $2"
}

for compose_file in "$APPS_DIR"/*/*/compose.yaml; do
  [[ -f "$compose_file" ]] || continue
  folder="$(dirname "$compose_file")"
  app="${folder#"$APPS_DIR"/}"   # urlshortener/api
  app="${app//\//-}"             # urlshortener-api
  services="$(docker compose --project-directory "$folder" config --services)"
  grep -qx db <<< "$services" || continue
  # The names are read inside the container, from the app's db.env.
  docker compose --project-directory "$folder" exec -T db \
    sh -c 'pg_dump --format=custom --username="$POSTGRES_USER" "$POSTGRES_DB"' < /dev/null \
    | age --recipient "$RECIPIENT" > "$work/$app.dump.age"
  send "$work/$app.dump.age" "$app/$app-$stamp.dump.age"
done

tar -C / -czf - "${SERVER_FILES[@]}" | age --recipient "$RECIPIENT" > "$work/server.tar.gz.age"
send "$work/server.tar.gz.age" "server/server-$stamp.tar.gz.age"

curl -fsS --max-time 10 --retry 3 --output /dev/null "$PING_URL"
echo "vps-backup: done"
```

Run it every night at 02:00 UTC, before the possible restart of 03:30:

```bash
sudo nano /etc/systemd/system/vps-backup.service
```

```ini
[Unit]
Description=Send encrypted backups outside the server
After=docker.service network-online.target
Wants=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/local/sbin/vps-backup
```

```bash
sudo nano /etc/systemd/system/vps-backup.timer
```

```ini
[Unit]
Description=Nightly backup

[Timer]
OnCalendar=*-*-* 02:00:00 UTC
Persistent=true

[Install]
WantedBy=timers.target
```

```bash
sudo chmod 755 /usr/local/sbin/vps-backup && sudo systemctl daemon-reload && sudo systemctl enable --now vps-backup.timer
```

**Check:** run it now, then look at its messages. The last line is `vps-backup: done`, the files are in the bucket, and the check on Healthchecks.io is green.

```bash
sudo systemctl start vps-backup && sudo journalctl -u vps-backup -n 20 --no-pager
```

> [!note] What is not copied
> Files that visitors upload, if an app keeps them in a volume of its own: that app needs a line of its own here. Redis is not copied either, on purpose, because it is only a cache in my projects.

## Restore

**A backup that was never restored is only a hope.** Do this once before launching an app, then every month. Note the date and the time it took in the log below.

**1. Mac**: download the newest `urlshortener-api-….dump.age` from the bucket in Cloudflare's dashboard, and take the key out of the password manager.

```bash
age --decrypt -i vps-backup-key.txt -o urlshortener-api.dump urlshortener-api-DATE.dump.age
```

**2. Mac**: start an empty PostgreSQL of the same major version, and restore into it.

```bash
docker run -d --name restore-test -e POSTGRES_PASSWORD=test postgres:18.6
```

```bash
docker exec -i restore-test pg_restore --username=postgres --dbname=postgres --no-owner --exit-on-error < urlshortener-api.dump
```

**3. Look for something you know**, and not only for the absence of errors.

```bash
docker exec -it restore-test psql -U postgres -c '\dt'
```

**4. Clean up**: the copy contains real data.

```bash
docker rm -f -v restore-test; rm urlshortener-api.dump vps-backup-key.txt
```

### Restore on the server, for real

This replaces the app's data. Make a fresh backup first if the database still answers.

```bash
scp urlshortener-api.dump vps:/tmp/
```

```bash
cd /opt/apps/urlshortener/api && sudo docker compose stop go-api
```

```bash
sudo docker compose exec -T db sh -c 'pg_restore --username="$POSTGRES_USER" --dbname="$POSTGRES_DB" --clean --if-exists --no-owner --exit-on-error' < /tmp/urlshortener-api.dump
```

Empty Redis too: it can still hold links that the restored database does not have.

```bash
sudo docker compose restart cache
```

```bash
sudo docker compose start go-api && rm /tmp/urlshortener-api.dump
```

### The whole server is lost

1. Order a new server and follow [[VPS - Setup]].
2. Decrypt the newest `server-….tar.gz.age` on the Mac. It holds Nginx's files, the scripts and their settings, and the Compose files and secrets of every app. Copy it to the new server.
3. Unpack it over the new server's own folders: `sudo tar -xzf server.tar.gz -C /`.
4. At Namecheap, put the new address in the two `A` records, and wait until `dig +short A dekoubrown.dev` shows it. Nginx can get its certificates only after that.
5. Log in to GitHub's registry again (`sudo docker login ghcr.io -u BillyBrown237`), start Nginx, then turn on the backup's timer (`sudo systemctl enable --now vps-backup.timer`).
6. For each app: start `db` alone (`sudo docker compose up -d db`), restore its copy, then start the rest (`sudo docker compose up -d`).
7. Create the account `deploy` and new keys again ([[VPS - Automatic Deploys]]), and change `VPS_HOST` and `VPS_KNOWN_HOSTS` on GitHub.

## Restore log

| Date | App | Copy of | Time taken | Result |
| --- | --- | --- | --- | --- |
| | | | | |

## Sources

Read on 2026-12-29. Cloudflare R2: [price](https://developers.cloudflare.com/r2/pricing/), [locks](https://developers.cloudflare.com/r2/buckets/bucket-locks/), [automatic deletion](https://developers.cloudflare.com/r2/buckets/object-lifecycles/), [tokens](https://developers.cloudflare.com/r2/api/tokens/) · [rclone with R2](https://rclone.org/s3/#cloudflare-r2) · [age](https://github.com/FiloSottile/age), [age-keygen](https://github.com/FiloSottile/age/blob/main/doc/age-keygen.1.ronn) and [its version in Ubuntu 24.04](https://packages.ubuntu.com/noble/age) · Healthchecks.io: [how it works](https://healthchecks.io/docs/), [price](https://healthchecks.io/pricing/).
