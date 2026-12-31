---
type: resource
created: 2026-12-29
tags: [vps, hosting, docker, deployment, dotnet, nextjs, how-to]
---
# VPS - Deploy an App

How to put a new app or API on the server, from its code to its public address. Part of [[VPS]]. The server must be ready: [[VPS - Setup]] and [[VPS - Domains and HTTPS]].

The example is the [[URL Shortener]]: its API (`go-api`, ASP.NET Core) with PostgreSQL and Redis, and its website (`go`, Next.js). For another app, follow the same steps with its own names.

> [!note] For the URL Shortener, steps 2 and 3 are done
> The code of both repositories is ready since 2026-12-29 ([[URL-110]], [[URL-114]]). Go from step 1 to step 4. Before step 5, have the Google key ([[URL-116]]) and the secret key of the Turnstile widget, which exists since 2026-12-29 ([[URL-117]]).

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

**The folder** is the app, then its part: `api`, `web`, `workers`… Everything about one app is in one place.

```text
/opt/apps/
├─ urlshortener/
│  ├─ api/          # the API, with PostgreSQL and Redis
│  ├─ web/          # the website
│  └─ admin/        # later: the dashboard, URL-132
└─ another-app/
   ├─ api/
   ├─ web/
   └─ workers/
```

**The name** is the first part of the address, and the same for the service and the image. Write both in the table of [[VPS#What runs on it|VPS]] first.

| | API | Website |
| --- | --- | --- |
| Folder on the server | `/opt/apps/urlshortener/api` | `/opt/apps/urlshortener/web` |
| Name: service and image | `go-api` | `go` |
| Repository | `UrlShortener-api` | `UrlShortener-web` |
| Image | `ghcr.io/billybrown237/go-api` | `ghcr.io/billybrown237/go` |
| Address | `go-api.dekoubrown.dev` | `go.dekoubrown.dev` |
| Port inside the container | 8080 | 3000 |

> [!danger] Never call a service just `api` or `web`
> All the apps share the network `edge`, where a service's name is its address. With two services called `api`, Docker gives each caller one or the other at random. Use the full name, `go-api`. The database can be called `db` and Redis `cache`, because they stay on the app's private network. Keep the name `db`: [[VPS - Backups|the backup script]] looks for it.

Each part has its own `compose.yaml`, so it is deployed, stopped and rolled back alone. Two rules follow:

- **Always write `name:` at the top of the file.** Without it, Docker uses the folder's name. Two apps with a folder `api` would then be one project called `api`, and starting one would remove the containers of the other.
- **A worker that needs the API's database** cannot see it from its own folder, because the database is on the API's private network. If it comes from the same repository, make it one more service in `api/compose.yaml`. If it has its own repository and folder, let it join that network, whose name is the API's `name:` followed by `_data`:

```yaml
networks:
  data:
    external: true
    name: go-api_data
```

## 2. Get the app ready

Whatever the language, the app must:

- [ ] listen with plain HTTP on one port. Nginx takes care of HTTPS
- [ ] have a health address that answers `200` when the app can work
- [ ] read every address, password and key from environment variables
- [ ] write its logs to the console, not to files
- [ ] keep no data in its own folders: a container's files vanish at each deployment

The URL Shortener already does all of this.

### Open the API's health address

Aspire's template maps `/health` in development only. In production it answers `404`, so the container would never become healthy, and every deployment would fail.

**The URL Shortener's API has the change since 2026-12-29** ([[URL-110]]): nothing to do. For another ASP.NET Core API, add this where the endpoints are mapped:

```csharp
if (!app.Environment.IsDevelopment())
{
    app.MapHealthChecks("/health").RequireHost("localhost");
}
```

`RequireHost("localhost")` keeps the address inside the container: through the public name it does not exist. The answer should not depend on something the app can work without. The URL Shortener leaves Redis out of it.

> [!note] `UseHttpsRedirection`
> Do not call it: Nginx takes care of HTTPS. Never set `ASPNETCORE_HTTPS_PORT` on the server either.

### Make the website's build small

**The URL Shortener's website has the change since 2026-12-29** ([[URL-114]], waiting for a review): nothing to do. For another Next.js app, add one line at the top of `nextConfig`, in `next.config.ts`:

```ts
output: "standalone",
```

The build then makes a folder with only what the website needs to run.

> [!warning] `NEXT_PUBLIC_…` is fixed at build time
> These values are written into the JavaScript when the image is built, and everyone can read them. Changing them on the server does nothing. The URL Shortener has none: all its settings are read on the server.

## 3. Write the Dockerfile

It goes at the root of the repository, with a `.dockerignore` next to it.

**`.dockerignore`**, for both kinds. It keeps secrets and heavy folders out of the image.

```text
.git
.github
.idea
**/.env*
**/bin
**/obj
**/node_modules
.next
```

**The API**, in `UrlShortener-api`. The repository has its own `Dockerfile` and `.dockerignore` since 2026-12-29 ([[URL-110]]): use those. This is the idea, for another API:

```dockerfile
FROM mcr.microsoft.com/dotnet/sdk:11.0 AS build
WORKDIR /src
COPY . .
RUN dotnet publish src/UrlShortener.Api/UrlShortener.Api.csproj -c Release -o /app
# The command line tool that creates the API keys.
RUN dotnet publish tools/UrlShortener.Keys/UrlShortener.Keys.csproj -c Release -o /app/keys
# A small program that creates and changes the tables.
RUN dotnet tool restore && dotnet ef migrations bundle --project src/UrlShortener.Api --configuration Release --output /app/efbundle

FROM mcr.microsoft.com/dotnet/aspnet:11.0
WORKDIR /app
COPY --from=build /app .
USER $APP_UID
EXPOSE 8080
ENTRYPOINT ["dotnet", "UrlShortener.Api.dll"]
```

- `USER $APP_UID` runs the API without root rights. The .NET images define this account.
- The `aspnet:11.0` image has `bash`, which the health check needs, and the culture data, which the API needs for its errors in English and French ([[URL-118]]). The smaller `chiseled` images have neither.

**The website**, in `UrlShortener-web`. The repository has its own files since 2026-12-29 ([[URL-114]]): use those. This is the idea, for another Next.js app:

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
COPY --from=build --chown=node:node /src/.next/standalone ./
COPY --from=build --chown=node:node /src/.next/static ./.next/static
USER node
EXPOSE 3000
CMD ["node", "server.js"]
```

- Node 22 is the version of the project's `.nvmrc`. Change both together.
- `.next/static` is copied by hand because the standalone folder leaves it out. Without it the website has no styles. The project has no `public` folder; if it gets one, copy it the same way, to `./public`.
- `HOSTNAME=0.0.0.0` is needed: otherwise the website can listen where Nginx cannot reach it.
- The build needs none of the website's settings.

> [!note] Both images are tried, on the Mac
> On 2026-12-29 they were built and ran together with the Compose files of step 5, behind Nginx.

## 4. Let GitHub build the image

GitHub builds the image and keeps it in its registry. The Mac's processor is not the server's, so an image built on the Mac may not start there.

> [!note] The URL Shortener already has this
> In both repositories, `ci.yml` builds the image after the tests and sends it to the registry on `main` ([[URL-110]], [[URL-114]]). Do not add a `deploy.yml` there: each push would build and deploy twice.
> 
> `main` was moved up to `develop` in both on 2026-12-29, so GitHub builds the first images. For the next versions: once `develop` is green on GitHub, run `git push origin develop:main` in the folder of the repository on the Mac.
> 
> **The first run ends in red, and that is normal:** the image is sent, then the job *Deploy to the server* stops, because the repository has no secrets yet. They come with [[VPS - Automatic Deploys]]. Until then, start each version by hand (step 6).

**`.github/workflows/deploy.yml`** for another app, with its own name in the name of the image:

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
  IMAGE: ghcr.io/billybrown237/go-api   # lower case only

jobs:
  image:
    name: Build the image
    runs-on: ubuntu-24.04
    timeout-minutes: 20
    steps:
      # The tests are in ci.yml. Put them before this job: VPS - Automatic Deploys, step 4.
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

**Check:** push to `main` (the daily work is on `develop`, which deploys nothing). The run is green, and the image appears under **Packages** on your GitHub profile. A new package is private, which is what you want.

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
sudo mkdir -p /opt/apps/urlshortener/api /opt/apps/urlshortener/web
```

### The API, with PostgreSQL and Redis

**`/opt/apps/urlshortener/api/compose.yaml`**

```yaml
name: go-api

services:
  go-api:
    image: ghcr.io/billybrown237/go-api:${TAG:?}
    restart: unless-stopped
    env_file: app.env
    environment:
      ASPNETCORE_FORWARDEDHEADERS_ENABLED: "true"
    depends_on:
      db:
        condition: service_healthy
      cache:
        condition: service_healthy
    networks: [edge, data]
    mem_limit: 512m
    healthcheck:
      test: ["CMD", "bash", "-c", "exec 3<>/dev/tcp/127.0.0.1/8080 && printf 'GET /health HTTP/1.0\\r\\nHost: localhost\\r\\n\\r\\n' >&3 && grep -q '200 OK' <&3"]
      interval: 10s
      timeout: 5s
      retries: 6
      start_period: 20s

  # Creates and changes the tables. deploy-app runs it before each new version.
  migrate:
    image: ghcr.io/billybrown237/go-api:${TAG:?}
    profiles: [migrate]
    entrypoint: ["./efbundle"]
    env_file: app.env
    depends_on:
      db:
        condition: service_healthy
    networks: [data]

  db:
    image: postgres:18.6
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

  cache:
    image: redis:8.10
    restart: unless-stopped
    user: redis
    env_file: cache.env
    command: ["sh", "-c", "exec redis-server --save '' --requirepass \"$$REDIS_PASSWORD\""]
    networks: [data]
    mem_limit: 256m
    healthcheck:
      test: ["CMD-SHELL", "REDISCLI_AUTH=\"$$REDIS_PASSWORD\" redis-cli ping | grep -q PONG"]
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

It is the file that `aspire publish` writes from the AppHost ([[URL-ADR-013 - Host version 1 on one VPS|ADR-013]]), completed for this server. When the AppHost gets a new part, run `aspire publish` again and carry the change over here. What differs from Aspire's file:

- **Aspire's dashboard is left out.** Its `ports:` line would open it to the internet.
- **`api` is called `go-api`, and `postgres` is called `db`**, for the reasons given in step 1.
- **No `ports:`.** Nginx reaches the API through `edge`. PostgreSQL and Redis are on `data`, where only this API can see them.
- **`mem_limit`** stops one app from taking the memory of the others. Adjust it after a few days with `sudo docker stats`.
- **`migrate`** creates the tables before the first start, and changes them later. It uses the API's own image.
- **Redis keeps nothing on disk** (`--save ''`). It is only a cache: the API fills it again.

Two things to know about PostgreSQL:

- **`/var/lib/postgresql`** is the right folder since PostgreSQL 18. With version 17 or older it is `/var/lib/postgresql/data`, and the wrong one loses the data.
- **Never change `postgres:18.6` to `postgres:19` in this file.** A new major version cannot read the old files. It needs a backup, an empty volume and a restore. `18.7` is fine.

**The secrets**: make two passwords, one for PostgreSQL and one for Redis. Run this twice.

```bash
openssl rand -hex 32
```

**`/opt/apps/urlshortener/api/db.env`**

```text
POSTGRES_USER=urlshortener
POSTGRES_DB=urlshortener
POSTGRES_PASSWORD=the-postgresql-password
```

**`/opt/apps/urlshortener/api/cache.env`**

```text
REDIS_PASSWORD=the-redis-password
```

**`/opt/apps/urlshortener/api/app.env`**

```text
ConnectionStrings__urlshortener=Host=db;Database=urlshortener;Username=urlshortener;Password=the-postgresql-password
ConnectionStrings__cache=cache:6379,password=the-redis-password
Links__PublicBaseUrl=https://go.dekoubrown.dev
SafeBrowsing__ApiKey=the-google-key
```

- Two underscores replace the `:` of `appsettings.json`: `Links__PublicBaseUrl` is `Links:PublicBaseUrl`.
- `Links__PublicBaseUrl` is the **website's** address, because short links start with it.
- `SafeBrowsing__ApiKey` is the Google key that checks destinations ([[URL-116]]). Create it before the first start.
- Without one of the last two, the API stops at startup and its log names the missing setting.

```bash
cd /opt/apps/urlshortener/api && sudo chown root:root *.env && sudo chmod 600 *.env
```

> [!warning] Two traps with these files
> - A `$` in a value is read as a variable, and the password arrives cut. `openssl rand -hex` never makes one. If you must keep a `$`, put the value between single quotes.
> - PostgreSQL reads `POSTGRES_PASSWORD` **only the first time**, when its volume is empty. Changing the file later does not change the password. Use `ALTER USER urlshortener PASSWORD '…'` in the database as well.

### The website

**`/opt/apps/urlshortener/web/compose.yaml`**

```yaml
name: go

services:
  go:
    image: ghcr.io/billybrown237/go:${TAG:?}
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

**`/opt/apps/urlshortener/web/app.env`**

```text
SHORTENER_API_URL=http://go-api:8080
SHORTENER_API_KEY=the-key-made-in-step-6
SHORTENER_VISITOR_SALT=the-output-of-openssl-rand
SHORTENER_TURNSTILE_SITE_KEY=0x4AAAAAAHH4_tkzKjf15acU
SHORTENER_TURNSTILE_SECRET_KEY=the-widget-secret-key
```

- `http://go-api:8080` calls the API inside the server, without going through the internet. It works because only the website's server calls the API, never the visitor's browser.
- The salt hides the visitors' addresses. Make it with `openssl rand -base64 32`.
- The Turnstile site key above is the one of my widget ([[URL-117]]). It is public: every visitor's browser gets it. **The secret key is not:** copy it from the Cloudflare dashboard (Turnstile, the widget, its settings) straight into this file, and nowhere else. In production the website refuses Cloudflare's test keys. Turnstile works although the domain stays at Namecheap.
- In the same place in the dashboard, check two things: the widget's host names contain `go.dekoubrown.dev`, and pre-clearance is off.
- With a missing setting, the website answers `500` everywhere, so its health check fails. Its log names the setting.

```bash
sudo chown root:root /opt/apps/urlshortener/web/app.env && sudo chmod 600 /opt/apps/urlshortener/web/app.env
```

## 6. Start it

### Install the deployment script

Once for the whole server. It downloads a version, starts it, waits until it is healthy, and goes back to the last healthy one if it is not. When the image cannot be downloaded, it changes nothing. You will use it by hand, and GitHub will use the same one later.

```bash
sudo nano /usr/local/sbin/deploy-app
```

```bash
#!/usr/bin/env bash
# deploy-app <app>/<part> <tag>: runs version <tag> of /opt/apps/<app>/<part>, for example urlshortener/api.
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
[[ "$app" =~ ^[a-z0-9][a-z0-9-]*/[a-z0-9][a-z0-9-]*$ ]] || fail "the app must be written <app>/<part>, for example urlshortener/api"
[[ "$tag" =~ ^[0-9a-f]{40}$ ]] || fail "the version must be a full commit SHA, 40 characters"
[[ -f "$APPS_DIR/$app/compose.yaml" ]] || fail "$APPS_DIR/$app/compose.yaml does not exist"
cd "$APPS_DIR/$app"

exec 9> "$LOCK_DIR/deploy-${app//\//_}.lock"
flock --nonblock 9 || fail "another deployment of $app is running"

# The last version that was healthy. One that never started is not a version to go back to.
previous=""
if [[ -f deployments.log ]]; then previous="$(tail -n 1 deployments.log | cut -d ' ' -f 2)"; fi

# First the download: when an image is missing, the running version is not touched.
TAG="$tag" docker compose --profile migrate pull --quiet --policy missing \
  || fail "an image of $app $tag cannot be downloaded, so nothing was changed. Did GitHub send it?"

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

**Before you start,** look at **Packages** on your GitHub profile: the image must be there with this version. The job that sends it runs last, after the tests, so it takes a few minutes after a push to `main`.

Start with the API: the website needs a key that the API's image creates. The version is the full commit SHA that `main` points to: take it from the run on GitHub, or with `git rev-parse origin/main` in the API's repository on the Mac.

```bash
sudo deploy-app urlshortener/api FULL_COMMIT_SHA
```

**Check:** `go-api`, `db` and `cache` say `healthy`.

```bash
cd /opt/apps/urlshortener/api && sudo docker compose ps
```

Not healthy? `sudo docker compose logs --tail 50 go-api` usually says why. See also [[VPS - Troubleshooting]].

### Create the API keys

Each key is shown once. The first is mine, for the admin work: it goes in the password manager.

```bash
cd /opt/apps/urlshortener/api && sudo docker compose run --rm --no-deps --entrypoint dotnet go-api keys/UrlShortener.Keys.dll issue --name admin --kind admin
```

The second is the website's. It goes in `/opt/apps/urlshortener/web/app.env`, as `SHORTENER_API_KEY`.

```bash
cd /opt/apps/urlshortener/api && sudo docker compose run --rm --no-deps --entrypoint dotnet go-api keys/UrlShortener.Keys.dll issue --name web-app --kind webApp
```

The API accepts a new key within a minute.

### Start the website

This time the SHA comes from the website's repository.

```bash
sudo deploy-app urlshortener/web FULL_COMMIT_SHA
```

**Check:** `go` says `healthy`.

```bash
cd /opt/apps/urlshortener/web && sudo docker compose ps
```

## 7. Give it its address

If `go-api.conf` and `go.conf` are already in Nginx, the "not available" text has already been replaced by the apps. If not, follow [[VPS - Domains and HTTPS#Add an address for an app|Add an address for an app]].

**Close the health address.** Only the server needs it ([[URL-110]], scenario 5). The URL Shortener's API already refuses it through its public name; this line is a second lock, and the only one for an app that does not. In `/opt/edge/conf.d/go-api.conf`, add this line above `location /`:

```nginx
    location = /health { return 404; }
```

```bash
cd /opt/edge && sudo docker compose exec nginx nginx -t && sudo docker compose exec nginx nginx -s reload
```

**Check**, from the Mac. The API answers `401` with the code `auth.required`: it works, and it wants a key.

```bash
curl -i https://go-api.dekoubrown.dev/v1/api-keys
```

The health address answers `404`.

```bash
curl -i https://go-api.dekoubrown.dev/health
```

Then open `https://go.dekoubrown.dev` in a browser, shorten a link and follow it.

## Go back to an earlier version

The versions that ran are in `deployments.log`, the newest last.

```bash
tail -5 /opt/apps/urlshortener/api/deployments.log
```

```bash
sudo deploy-app urlshortener/api EARLIER_COMMIT_SHA
```

This changes the code, **not the database**. It is safe only when the older code can work with the newer tables. So add first, and delete one release later: a new column in one release, and the removal of the old one in the next ([[Engineering Standards#3.4 SQL and migrations|Engineering Standards, §3.4]]).

## Change the database

Write the migration as usual and deploy. `deploy-app` runs the service `migrate` before each new version, and `migrate` runs `efbundle`, a small program that EF Core makes from the migrations. If it fails, the new version is not started and the running one is not touched.

> [!note] Tried in the container, on the Mac
> With PostgreSQL 18.6, the first run created the tables and the second found nothing to do. The proof on the server belongs to [[URL-110]].

## Change a setting

Edit `app.env`, then start again. `restart` is not enough: it keeps the old values.

```bash
cd /opt/apps/urlshortener/api && sudo nano app.env && sudo docker compose up -d
```

## Remove an app

1. Make a last backup if it has a database, and check that it is outside the server.
2. Delete its file in `/opt/edge/conf.d` and reload Nginx.
3. Stop it. Its data stays in the volume:

```bash
cd /opt/apps/urlshortener/api && sudo docker compose down
```

> [!danger] `down -v` deletes the database
> `-v` removes the volumes too, without asking and without a way back. Use it only when the backup has been restored somewhere and checked.

**Next:** [[VPS - Automatic Deploys]].

## Sources

The code of the URL Shortener: `UrlShortener-api` at `26dd76d` and `UrlShortener-web` at `491a33d`, with Aspire 17.0.2 for `aspire publish`. The rest was read on 2026-12-29. .NET: [image tags](https://github.com/dotnet/dotnet-docker/blob/main/README.aspnet.md), [what `chiseled` leaves out](https://github.com/dotnet/dotnet-docker/blob/main/documentation/image-variants.md), [behind a proxy](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/proxy-load-balancer) · Next.js: [standalone output](https://nextjs.org/docs/app/api-reference/config/next-config-js/output), [self-hosting](https://nextjs.org/docs/app/guides/self-hosting), [example Dockerfile](https://github.com/vercel/next.js/blob/canary/examples/with-docker/Dockerfile) · [PostgreSQL image](https://github.com/docker-library/docs/blob/master/postgres/README.md) · Compose: [`up`](https://docs.docker.com/reference/cli/docker/compose/up/), [services](https://docs.docker.com/reference/compose-file/services/) · GitHub: [container registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry), [publishing images](https://docs.github.com/en/actions/tutorials/publish-packages/publish-docker-images).
