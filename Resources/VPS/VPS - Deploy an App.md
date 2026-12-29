---
type: resource
created: 2026-12-29
tags: [vps, hosting, docker, deployment, dotnet, nextjs, how-to]
---
# VPS - Deploy an App

How to put a new app or API on the server, from its code to its public address. Part of [[VPS]]. The server must be ready: [[VPS - Setup]] and [[VPS - Domains and HTTPS]].

The example is an invented project called `notes`: an ASP.NET Core API (`notes-api`) with a PostgreSQL database, and a Next.js site (`notes`). Replace the names with your own.

## The path in short

1. [[#1. Choose the name|Choose the name]]
2. [[#2. Get the app ready|Get the app ready]]: a health address, settings from outside
3. [[#3. Write the Dockerfile|Write the Dockerfile]]
4. [[#4. Let GitHub build the image|Let GitHub build the image]]
5. [[#5. Create the app's folder on the server|Create its folder on the server]]: Compose file and secrets
6. [[#6. Start it|Start it]]
7. [[#7. Give it its address|Give it its address]]
8. Then make it automatic ([[VPS - Automatic Deploys]]) and back up its data ([[VPS - Backups]])

## 1. Choose the name

One name is used everywhere. Write it in the table of [[VPS#What runs on it|VPS]] first.

| | API | Site |
| --- | --- | --- |
| Name: folder, service and image | `notes-api` | `notes` |
| Folder on the server | `/opt/apps/notes-api` | `/opt/apps/notes` |
| Image | `ghcr.io/billybrown237/notes-api` | `ghcr.io/billybrown237/notes` |
| Address | `notes-api.dekoubrown.dev` | `notes.dekoubrown.dev` |
| Port inside the container | 8080 | 3000 |

> [!danger] Never call a service just `api` or `web`
> All the apps share the network `edge`, where a service's name is its address. With two services called `api`, Docker gives each caller one or the other at random. Use the full name, `notes-api`. A database can be called `db`, because it stays on the app's private network.

## 2. Get the app ready

Whatever the language, the app must:

- [ ] listen with plain HTTP on one port. Cloudflare and Nginx take care of HTTPS
- [ ] have a health address that answers `200` when the app can work
- [ ] read every address, password and key from environment variables
- [ ] write its logs to the console, not to files
- [ ] keep no data in its own folders: a container's files vanish at each deployment

### An ASP.NET Core API

Two things that work on the Mac stop an API behind Nginx:

```csharp
builder.Services.AddHealthChecks();

WebApplication app = builder.Build();

// In production, Cloudflare redirects HTTP to HTTPS.
if (app.Environment.IsDevelopment())
{
    app.UseHttpsRedirection();
}

app.MapHealthChecks("/health");
```

1. **`UseHttpsRedirection` must be off in production.** With it, a plain HTTP call inside the server gets a `307` to an `https://` address where nothing listens. The health check fails, and so do the calls from your own site. It happens even when `MapHealthChecks` comes first in the code (tried on .NET 11).
2. **`/health` must exist in production.** The templates of Aspire map it in development only.

The setting `ASPNETCORE_FORWARDEDHEADERS_ENABLED=true`, in the Compose file below, makes the API see the visitor's real address and `https` instead of Nginx's. It trusts whoever sends the headers. That is acceptable here because only containers on the server can reach the API.

### A Next.js site

In `next.config.ts`:

```ts
const nextConfig: NextConfig = {
  output: "standalone",
};
```

The build then makes a small folder with only what the site needs to run.

> [!warning] `NEXT_PUBLIC_…` is fixed at build time
> These values are written into the JavaScript when the image is built, and everyone can read them. Changing them on the server does nothing. Every other variable is read on the server and can stay secret.

## 3. Write the Dockerfile

It goes at the root of the repository, with a `.dockerignore` next to it.

**`.dockerignore`**, for both kinds. It keeps secrets and heavy folders out of the image.

```text
.git
.github
.idea
.env*
**/bin
**/obj
**/node_modules
.next
```

**ASP.NET Core API**

```dockerfile
FROM mcr.microsoft.com/dotnet/sdk:11.0 AS build
WORKDIR /src
COPY . .
RUN dotnet publish src/Notes.Api/Notes.Api.csproj -c Release -o /app

FROM mcr.microsoft.com/dotnet/aspnet:11.0
WORKDIR /app
COPY --from=build /app .
USER $APP_UID
EXPOSE 8080
ENTRYPOINT ["dotnet", "Notes.Api.dll"]
```

- `USER $APP_UID` runs the API without root rights. The .NET images define this account.
- The `aspnet:11.0` image has `bash`, which the health check needs, and the culture data, which an API in English and French needs. The smaller `chiseled` images have neither.

**Next.js site**

```dockerfile
FROM node:22-slim AS build
WORKDIR /src
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM node:22-slim
WORKDIR /app
ENV NODE_ENV=production HOSTNAME=0.0.0.0 PORT=3000
RUN mkdir .next && chown node:node .next
COPY --from=build --chown=node:node /src/public ./public
COPY --from=build --chown=node:node /src/.next/standalone ./
COPY --from=build --chown=node:node /src/.next/static ./.next/static
USER node
EXPOSE 3000
CMD ["node", "server.js"]
```

- Use the Node version of the project's `.nvmrc`.
- `public` and `.next/static` are copied by hand because the standalone folder leaves them out. Without them the site has no images and no styles. Delete the `public` line if the project has no such folder.
- `HOSTNAME=0.0.0.0` is needed: otherwise the site can listen where Nginx cannot reach it.

## 4. Let GitHub build the image

GitHub builds the image and keeps it in its registry. The Mac's processor is not the server's, so an image built on the Mac may not start there.

**`.github/workflows/deploy.yml`** in the app's repository:

```yaml
name: Deploy

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  packages: write

# One deployment at a time, and a running one is never cut.
concurrency:
  group: deploy
  cancel-in-progress: false

env:
  IMAGE: ghcr.io/billybrown237/notes-api   # lower case only

jobs:
  image:
    name: Build the image
    runs-on: ubuntu-24.04
    timeout-minutes: 20
    steps:
      # Add the project's tests here, before the image.
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1

      - uses: docker/login-action@8aa5831fb8d48d8f76594c7ddde61ae58019f550 # v4.8.0
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - uses: docker/build-push-action@c3c9e263c25d99ce0380d002d59b67737d91b0dc # v7.4.0
        with:
          context: .
          push: true
          tags: ${{ env.IMAGE }}:${{ github.sha }}
```

The image is named after the commit, so you always know which code runs. There is no `latest`: it would hide that, and a rollback would be impossible.

> [!note] ARM server
> If `uname -m` says `aarch64`, the image must be built on an ARM runner. Look for its name in GitHub's list of runners and change `runs-on`.

**Check:** push to `main`. The run is green, and the image appears under **Packages** on your GitHub profile. A new package is private, which is what you want.

### Let the server download the images

Once for the whole server. GitHub's registry accepts only a **classic** token here.

1. On GitHub: **Settings → Developer settings → Personal access tokens → Tokens (classic)**. Tick `read:packages` and nothing else, and choose an expiry date.
2. Write the expiry date in [[VPS#My server|VPS]]. After it, deployments stop working.
3. **Server**: paste the token when it asks for a password.

```bash
sudo docker login ghcr.io -u BillyBrown237
```

## 5. Create the app's folder on the server

```bash
sudo mkdir -p /opt/apps/notes-api && cd /opt/apps/notes-api
```

### The API with its database

**`/opt/apps/notes-api/compose.yaml`**

```yaml
name: notes-api

services:
  notes-api:
    image: ghcr.io/billybrown237/notes-api:${TAG:?}
    restart: unless-stopped
    env_file: app.env
    environment:
      ASPNETCORE_FORWARDEDHEADERS_ENABLED: "true"
    depends_on:
      db:
        condition: service_healthy
    networks: [edge, data]
    mem_limit: 512m
    healthcheck:
      test: ["CMD", "bash", "-c", "exec 3<>/dev/tcp/127.0.0.1/8080 && printf 'GET /health HTTP/1.0\\r\\nHost: localhost\\r\\n\\r\\n' >&3 && grep -q '200 OK' <&3"]
      interval: 10s
      timeout: 5s
      retries: 6
      start_period: 20s

  db:
    image: postgres:18
    restart: unless-stopped
    env_file: db.env
    networks: [data]
    volumes:
      - db-data:/var/lib/postgresql
    mem_limit: 1g
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $$POSTGRES_USER -d $$POSTGRES_DB"]
      interval: 5s
      timeout: 5s
      retries: 12

networks:
  edge:
    external: true
  data:
    internal: true   # no way in from the internet, no way out

volumes:
  db-data:
```

What to notice:

- **No `ports:`.** Nginx reaches the API through `edge`. The database is on `data`, where only this API can see it.
- **`mem_limit`** stops one app from taking the memory of the others. Adjust it after a few days with `sudo docker stats`.
- **`/var/lib/postgresql`** is the right folder since PostgreSQL 18. With version 17 or older it is `/var/lib/postgresql/data`, and the wrong one loses the data.
- **Never change `postgres:18` to `postgres:19` in this file.** A new major version cannot read the old files. It needs a backup, an empty volume and a restore.

**The secrets**: make one password for the database.

```bash
openssl rand -hex 32
```

**`/opt/apps/notes-api/db.env`**

```text
POSTGRES_USER=notes
POSTGRES_DB=notes
POSTGRES_PASSWORD=the-password
```

**`/opt/apps/notes-api/app.env`**

```text
ConnectionStrings__notes=Host=db;Database=notes;Username=notes;Password=the-password
```

Two underscores replace the `:` of `appsettings.json`: `ConnectionStrings__notes` is `ConnectionStrings:notes`.

```bash
sudo chown root:root *.env && sudo chmod 600 *.env
```

> [!warning] Two traps with these files
> - A `$` in a value is read as a variable, and the password arrives cut. `openssl rand -hex` never makes one. If you must keep a `$`, put the value between single quotes.
> - PostgreSQL reads `POSTGRES_PASSWORD` **only the first time**, when its volume is empty. Changing the file later does not change the password. Use `ALTER USER notes PASSWORD '…'` in the database as well.

### The site

**`/opt/apps/notes/compose.yaml`**

```yaml
name: notes

services:
  notes:
    image: ghcr.io/billybrown237/notes:${TAG:?}
    restart: unless-stopped
    env_file: app.env
    networks: [edge]
    mem_limit: 512m
    healthcheck:
      test: ["CMD", "node", "-e", "fetch('http://127.0.0.1:3000/').then(r => process.exit(r.ok ? 0 : 1), () => process.exit(1))"]
      interval: 10s
      timeout: 5s
      retries: 6
      start_period: 20s

networks:
  edge:
    external: true
```

In its `app.env`, the API's address is `http://notes-api:8080`: the site calls it inside the server, without going through the internet. JavaScript that runs in the visitor's browser cannot use that address. It needs `https://notes-api.dekoubrown.dev`.

## 6. Start it

### Install the deployment script

Once for the whole server. It starts a version, waits until it is healthy, and goes back to the previous one if it is not. You will use it by hand, and GitHub will use the same one later.

```bash
sudo nano /usr/local/sbin/deploy-app
```

```bash
#!/usr/bin/env bash
# deploy-app <app> <tag>: runs version <tag> of /opt/apps/<app>.
# If the new version is not healthy, the previous one is started again and the command fails.
set -euo pipefail

readonly APPS_DIR=/opt/apps
readonly LOCK_DIR=/run/lock
readonly HEALTH_TIMEOUT_SECONDS=120

fail() { echo "deploy-app: $*" >&2; exit 1; }

start() { docker compose up --detach --wait --wait-timeout "$HEALTH_TIMEOUT_SECONDS" --remove-orphans; }

# An app that changes its database has a service named "migrate" in its compose.yaml.
migrate() {
  docker compose --profile migrate config --services | grep -x migrate > /dev/null || return 0
  docker compose run --rm -T migrate
}

app="${1:-}"
tag="${2:-}"
[[ "$app" =~ ^[a-z0-9][a-z0-9-]*$ ]] || fail "the app's name is missing or not valid"
[[ "$tag" =~ ^[0-9a-f]{40}$ ]] || fail "the version must be a full commit SHA, 40 characters"
[[ -f "$APPS_DIR/$app/compose.yaml" ]] || fail "$APPS_DIR/$app/compose.yaml does not exist"
cd "$APPS_DIR/$app"

exec 9> "$LOCK_DIR/deploy-$app.lock"
flock --nonblock 9 || fail "another deployment of $app is running"

previous=""
if [[ -f .env ]]; then previous="$(sed -n 's/^TAG=//p' .env)"; fi

echo "TAG=$tag" > .env
if migrate && start; then
  echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $tag" >> deployments.log
  echo "deploy-app: $app runs $tag"
  exit 0
fi

if [[ -z "$previous" || "$previous" == "$tag" ]]; then
  fail "$app $tag failed, and there is no other version to go back to"
fi
echo "TAG=$previous" > .env
start || fail "$app $tag failed, and the previous version $previous does not start either"
fail "$app $tag failed: its migration or its health check. The previous version $previous runs again"
```

```bash
sudo chmod 755 /usr/local/sbin/deploy-app
```

The script writes the current version in the app's `.env`. Keep that file for the version only: the secrets are in `app.env` and `db.env`.

### Start the first version

Take the full commit SHA from the green run on GitHub, or with `git rev-parse HEAD` on the Mac.

```bash
sudo deploy-app notes-api FULL_COMMIT_SHA
```

**Check:** both containers say `healthy`.

```bash
cd /opt/apps/notes-api && sudo docker compose ps
```

Not healthy? `sudo docker compose logs --tail 50 notes-api` usually says why. See also [[VPS - Troubleshooting]].

## 7. Give it its address

Follow [[VPS - Domains and HTTPS#Add an address for an app|Add an address for an app]]: one record in Cloudflare, one file in Nginx, one reload.

**Check**, from the Mac:

```bash
curl -i https://notes-api.dekoubrown.dev/health
```

> [!tip] Hide the health address
> It is only needed inside the server. To close it to the public, add this line above `location /` in the app's Nginx file, then use another address for the check: `location = /health { return 404; }`

## Go back to an earlier version

The versions that ran are in `deployments.log`, the newest last.

```bash
tail -5 /opt/apps/notes-api/deployments.log
```

```bash
sudo deploy-app notes-api EARLIER_COMMIT_SHA
```

This changes the code, **not the database**. It is safe only when the older code can work with the newer tables. So add first, and delete one release later: a new column in one release, and the removal of the old one in the next ([[Engineering Standards#3.4 SQL and migrations|Engineering Standards, §3.4]]).

## Change the database with EF Core

> [!note] A sketch, not tried
> [[URL-110]] will decide and prove it. The script above is ready for it: a service named `migrate` runs before each new version. If it fails, the new version is not started and the running one is not touched.

The idea is a *migration bundle*, a small program made from the migrations and put in the same image. In the build stage of the Dockerfile, with `dotnet-ef` in the repository's tool manifest:

```dockerfile
RUN dotnet tool restore && dotnet ef migrations bundle --project src/Notes.Api --configuration Release --output /app/efbundle
```

In `compose.yaml`, next to the other services:

```yaml
  migrate:
    image: ghcr.io/billybrown237/notes-api:${TAG:?}
    profiles: [migrate]
    entrypoint: ["./efbundle"]
    env_file: app.env
    depends_on:
      db:
        condition: service_healthy
    networks: [data]
```

## Change a setting

Edit `app.env`, then start again. `restart` is not enough: it keeps the old values.

```bash
cd /opt/apps/notes-api && sudo nano app.env && sudo docker compose up -d
```

## Remove an app

1. Make a last backup if it has a database, and check that it is outside the server.
2. Delete its file in `/opt/edge/conf.d`, reload Nginx, and delete its record in Cloudflare.
3. Stop it. Its data stays in the volume:

```bash
cd /opt/apps/notes-api && sudo docker compose down
```

> [!danger] `down -v` deletes the database
> `-v` removes the volumes too, without asking and without a way back. Use it only when the backup has been restored somewhere and checked.

**Next:** [[VPS - Automatic Deploys]].

## Sources

Read on 2026-12-29. .NET: [image tags](https://github.com/dotnet/dotnet-docker/blob/main/README.aspnet.md), [what `chiseled` leaves out](https://github.com/dotnet/dotnet-docker/blob/main/documentation/image-variants.md), [behind a proxy](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/proxy-load-balancer) · Next.js: [standalone output](https://nextjs.org/docs/app/api-reference/config/next-config-js/output), [self-hosting](https://nextjs.org/docs/app/guides/self-hosting), [example Dockerfile](https://github.com/vercel/next.js/blob/canary/examples/with-docker/Dockerfile) · [PostgreSQL image](https://github.com/docker-library/docs/blob/master/postgres/README.md) · Compose: [`up`](https://docs.docker.com/reference/cli/docker/compose/up/), [services](https://docs.docker.com/reference/compose-file/services/) · GitHub: [container registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry), [publishing images](https://docs.github.com/en/actions/tutorials/publish-packages/publish-docker-images).
