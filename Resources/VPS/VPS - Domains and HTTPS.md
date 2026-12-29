---
type: resource
created: 2026-12-29
tags: [vps, hosting, dns, https, nginx, how-to]
---
# VPS - Domains and HTTPS

How an address such as `go-api.dekoubrown.dev` reaches the right container, with HTTPS. Part of [[VPS]]. Do [[VPS - Setup]] first.

The example is the [[URL Shortener]]: its API at `go-api.dekoubrown.dev`, and its website at `go.dekoubrown.dev`.

```mermaid
sequenceDiagram
  participant V as Visitor
  participant D as Namecheap (DNS)
  participant N as Nginx (VPS)
  participant A as go-api (container)
  V->>D: where is go-api.dekoubrown.dev?
  D-->>V: the server's address
  V->>N: HTTPS on port 443
  Note over V,N: Let's Encrypt's certificate, renewed by Nginx
  N->>A: HTTP on port 8080, inside the server
  A-->>V: the answer, by the same way back
```

Steps 1 to 4 are done once. After that, a new app needs only [[#Add an address for an app|one small file]].

> [!note] Decided on 2026-12-29
> The domain stays at Namecheap, and nothing stands between the visitors and the server. The other way is kept in [[VPS - Cloudflare Alternative]].

## 1. Check that the domain points to the server

At Namecheap, **Domain List → Manage → Advanced DNS** already has two `A` records: one for `dekoubrown.dev`, and one for `*`, which means every other name. A new app therefore needs no new record.

**Check**, from the Mac: the address of the first command is also in the answer of the second.

```bash
dig +short A go-api.dekoubrown.dev
```

```bash
ssh vps hostname -I
```

If it is not, put the server's address in both `A` records at Namecheap, wait until the first command shows it, then go on.

> [!warning] Leave the other records alone
> The domain also has Namecheap's email forwarding (`MX` and `v=spf1`) and Brevo's records (`brevo-code`, `brevo1._domainkey`, `brevo2._domainkey`, `_dmarc`). Nothing here touches them. Don't add an `AAAA` record: Nginx listens on IPv4 only.

## 2. Write Nginx's files

```bash
sudo mkdir -p /opt/edge/conf.d /opt/edge/snippets
```

```text
/opt/edge/
├─ compose.yaml
├─ nginx.conf               # loads the module that gets the certificates
├─ conf.d/
│  ├─ 00-base.conf          # settings shared by every app
│  ├─ go-api.conf           # one file per app: the URL Shortener's API
│  └─ go.conf               # and its website
└─ snippets/
   ├─ site.conf             # included by every app's file
   └─ proxy.conf            # included by every app's file
```

**`/opt/edge/compose.yaml`**

```yaml
name: edge

services:
  nginx:
    image: nginx:1.30-alpine
    restart: unless-stopped
    ports:                  # the only published ports of the whole server
      - "0.0.0.0:80:80"     # Let's Encrypt's checks, and the redirect to HTTPS
      - "0.0.0.0:443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./conf.d:/etc/nginx/conf.d:ro
      - ./snippets:/etc/nginx/snippets:ro
      - certificates:/var/lib/nginx-acme
    networks: [edge]
    mem_limit: 128m

volumes:
  certificates:

networks:
  edge:
    external: true
```

**`/opt/edge/nginx.conf`**

```nginx
load_module modules/ngx_http_acme_module.so;

user  nginx;
worker_processes  auto;
error_log  /var/log/nginx/error.log notice;
pid  /run/nginx.pid;

events {
    worker_connections 1024;
}

http {
    include       /etc/nginx/mime.types;
    default_type  application/octet-stream;
    sendfile      on;
    include       /etc/nginx/conf.d/*.conf;
}
```

**`/opt/edge/conf.d/00-base.conf`**

```nginx
ssl_protocols TLSv1.2 TLSv1.3;
http2 on;

# Docker's DNS. Apps are looked up at each request, so Nginx starts even when an app is stopped.
resolver 127.0.0.11 valid=10s ipv6=off;

# Let's Encrypt gives the certificates. Nginx asks for them and renews them by itself.
acme_issuer letsencrypt {
    uri https://acme-v02.api.letsencrypt.org/directory;
    state_path /var/lib/nginx-acme/letsencrypt;
    accept_terms_of_service;
}
acme_shared_zone zone=acme:1m;

server_tokens off;
client_max_body_size 10m;

# No visitor address and no query string in the access log.
log_format no_address '$time_iso8601 $host $request_method $uri $status $body_bytes_sent $request_time';

# Each app has its own limits, in its own file. A refused visitor gets a 429.
limit_req_status 429;

# Needed for WebSockets (SignalR, for example).
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      '';
}

# Port 80 answers Let's Encrypt's checks, and sends everyone else to HTTPS.
server {
    listen 80 default_server;
    server_name _;
    access_log off;
    location / {
        return 301 https://$host$request_uri;
    }
}

# An address that no app claims gets no answer.
server {
    listen 443 ssl default_server;
    server_name _;
    access_log off;
    ssl_reject_handshake on;
}
```

`accept_terms_of_service` means that you accept Let's Encrypt's [subscriber agreement](https://letsencrypt.org/repository/).

**`/opt/edge/snippets/site.conf`**

```nginx
# One certificate per app, for the names in its server_name.
acme_certificate      letsencrypt;
ssl_certificate       $acme_certificate;
ssl_certificate_key   $acme_certificate_key;
ssl_certificate_cache max=2;

access_log /var/log/nginx/access.log no_address;

# The app is stopped, missing or too slow.
error_page 502 504 = @unavailable;
location @unavailable {
    default_type text/plain;
    return 503 "This service is not available right now. Please try again in a few minutes.\n";
}
```

**`/opt/edge/snippets/proxy.conf`**

```nginx
proxy_set_header Host              $host;
proxy_set_header X-Forwarded-Host  $host;
proxy_set_header X-Forwarded-Proto https;
# One address only: the visitor's. Whatever the visitor sent in this header is dropped.
proxy_set_header X-Forwarded-For   $remote_addr;
proxy_set_header Upgrade           $http_upgrade;
proxy_set_header Connection        $connection_upgrade;
# An app that has just stopped: say so after 3 seconds, not after a minute.
proxy_connect_timeout 3s;
proxy_read_timeout 120s;
```

> [!warning] The error log holds addresses
> The access log above has none, but Nginx's **error** log has the visitor's address in each line, and not only for failures: a large script on an ordinary visit is enough (seen on the Mac, 2026-12-29). An app that promises no addresses, like the URL Shortener (NFR-007 of the [[URL Shortener - Brief|Brief]]), gets the `error_log` line that is in its file below. Its failures are still in the access log, as `503`, and in the app's own log. Remove the line for an hour when that is not enough to find a problem.

## 3. Start Nginx

```bash
cd /opt/edge && sudo docker compose up -d
```

**Check:** `syntax is ok` and `test is successful`.

```bash
sudo docker compose exec nginx nginx -t
```

**Check**, from the Mac: `301`, and a `Location` that starts with `https://`.

```bash
curl -sI http://dekoubrown.dev/
```

## 4. Check what is open

ufw does not see the ports that Docker publishes ([[VPS - Setup#4. Turn on the firewall|why]]), so a `ports:` line in the wrong Compose file opens a database to the whole internet. Contabo has a free firewall that filters the traffic before the server, so it stops that mistake too.

In Contabo's Customer Panel, **Network Services → Firewalling**: create a firewall that lets in only these ports, then give it to the server.

| Port (TCP) | From       | For                                               |
| ---------- | ---------- | ------------------------------------------------- |
| 22         | everywhere | SSH, for me and for GitHub's deployments          |
| 80         | everywhere | Let's Encrypt's checks, and the redirect to HTTPS |
| 443        | everywhere | The apps                                          |

> [!warning] Add port 22 before giving the firewall to the server
> It blocks everything that has no rule. If SSH stops answering, correct the rules in the panel. Keep one `ssh vps` open while you do this step.

**Check**, from the Mac: port 22 answers, and `ssh vps` still works in a new window.

```bash
nc -vz -w 5 dekoubrown.dev 22
```

**Check**, on the server: only Nginx's container is listed. Do it again after each new app.

```bash
sudo docker ps --format '{{.Names}}: {{.Ports}}' | grep -E '0\.0\.0\.0|\[::\]'
```

## Add an address for an app

Do this for each new app. The example is the URL Shortener's API, `go-api`, which listens on port 8080 ([[URL-110]]). It works before the app is deployed: the address then answers "not available".

**1. On the server**, `/opt/edge/conf.d/go-api.conf`

```nginx
# One address may send 10 requests a second, and 50 at once.
limit_req_zone $binary_remote_addr zone=go_api:10m rate=10r/s;

server {
    listen 443 ssl;
    server_name go-api.dekoubrown.dev;
    include /etc/nginx/snippets/site.conf;
    # Nginx's error log holds the visitor's address, so this app does without (NFR-007).
    error_log /var/log/nginx/error.log emerg;

    # The API answers 429 in the same words when a key makes too many calls.
    error_page 429 = @too_many;
    location @too_many {
        default_type application/problem+json;
        add_header Retry-After 5 always;
        return 429 '{"title":"Too Many Requests","status":429,"code":"rate_limit.exceeded"}';
    }

    location / {
        limit_req zone=go_api burst=50 nodelay;

        # The name is the service's name in the app's compose.yaml.
        set $app http://go-api:8080;
        proxy_pass $app;
        include /etc/nginx/snippets/proxy.conf;
    }
}
```

The website, `go` ([[URL-114]]), listens on port 3000 and has three limits: `/opt/edge/conf.d/go.conf`

```nginx
# The forms are what is sent with POST. Any other request has an empty name here, and is not counted.
map $request_method $go_form {
    default '';
    POST    $binary_remote_addr;
}

# For one address: 10 pages and short links a second, 30 forms a minute, 50 files a second.
limit_req_zone $binary_remote_addr zone=go:10m rate=10r/s;
limit_req_zone $go_form zone=go_forms:10m rate=30r/m;
limit_req_zone $binary_remote_addr zone=go_files:10m rate=50r/s;

server {
    listen 443 ssl;
    server_name go.dekoubrown.dev;
    include /etc/nginx/snippets/site.conf;
    # Nginx's error log holds the visitor's address, so this app does without (NFR-007).
    error_log /var/log/nginx/error.log emerg;

    error_page 429 = @too_many;
    location @too_many {
        default_type text/plain;
        charset utf-8;
        add_header Retry-After 5 always;
        return 429 "Too many requests. Wait a few seconds, then try again.\nTrop de requêtes. Attendez quelques secondes, puis réessayez.\n";
    }

    location / {
        limit_req zone=go burst=50 nodelay;
        limit_req zone=go_forms burst=10 nodelay;

        set $app http://go:3000;
        proxy_pass $app;
        include /etc/nginx/snippets/proxy.conf;
    }

    # The scripts, styles and fonts. A browser asks for about ten of them at once.
    location /_next/static/ {
        limit_req zone=go_files burst=200 nodelay;

        set $app http://go:3000;
        proxy_pass $app;
        include /etc/nginx/snippets/proxy.conf;
    }
}
```

> [!note] What the limits mean
> `rate` is what an address may do all the time, and `burst` what it may do at once. They are high on purpose: with mobile internet, many people often share one address. If real visitors get the 429 page, raise `rate` first. For another app, copy `go-api.conf` and give the zone another name: two apps with one zone would share the count.

Keep the `set` line. With the name written directly in `proxy_pass`, Nginx refuses to start when that app is stopped, and every other app goes down with it.

**2. Test, then reload.** A reload does not cut the visitors who are connected.

```bash
cd /opt/edge && sudo docker compose exec nginx nginx -t && sudo docker compose exec nginx nginx -s reload
```

Nginx now asks for the certificate. Until it has it, the address answers with a TLS error.

**Check**, from the Mac: `503` and the "not available" text while the app is not there, then the app's own answer.

```bash
curl -i https://go-api.dekoubrown.dev/
```

### If the certificate does not come

1. Read what happened:

```bash
cd /opt/edge && sudo docker compose logs nginx | grep -i acme | tail -20
```

2. From the Mac, check that the name points to the server and that port 80 answers `301`:

```bash
curl -sI http://go-api.dekoubrown.dev/
```

3. If both are right, reload Nginx once more, and wait a minute.

> [!note] A known bug of Nginx's module
> Just after a reload, Nginx's old processes can answer Let's Encrypt's check in place of the new ones, and the check fails. It is [reported](https://github.com/nginx/nginx-acme/issues/257) and was still open on 2026-12-29. In my tests on the Mac, it happened only when the check came at once; a tenth of a second later, everything worked. Don't reload again and again: Let's Encrypt allows 5 failed checks an hour for one name.

## The certificates

- **Renewal is automatic**, and needs port 80 open and the domain still pointing to the server.
- **Nobody warns me if it fails**: Let's Encrypt stopped sending emails in June 2025. And every browser refuses a `.dev` address without valid HTTPS. Look at the dates once a month, from the Mac. Nginx renews when about a third of the time is left (30 days out of 90), so less than that means that something is wrong:

```bash
echo | openssl s_client -connect go-api.dekoubrown.dev:443 -servername go-api.dekoubrown.dev 2>/dev/null | openssl x509 -noout -enddate
```

- **They are not in the backups.** They live in the Docker volume `edge_certificates`. On a new server, Nginx asks for new ones.
- **There are limits:** 50 new certificates a week for the whole domain, 5 a week for exactly the same names, and 5 failed checks an hour for one name. Don't delete the volume to "try again".
- **They get shorter:** 90 days today, 64 days from 2027-02-10, 45 days from 2028-02-16. Nothing to change here, because Nginx renews them.

## Limits to know

- **Contabo filters most DDoS attacks** by itself and for free, [without a guarantee](https://help.contabo.com/en/support/solutions/articles/103000269957-does-my-server-come-with-a-ddos-protection-). It says nothing about floods of requests that look normal, so each public app needs its own limit per visitor ([`limit_req`](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html)): see the two files above.
- **The server's address is public**, in the DNS. SSH with keys only, updates and closed ports are what protects it.
- `client_max_body_size` allows uploads of 10 MB, and `proxy_read_timeout` gives an app 120 seconds to answer. Raise them in the app's own file if it needs more.

**Next:** [[VPS - Deploy an App]].

## Sources

Read on 2026-12-29. Nginx: [ACME module](https://nginx.org/en/docs/http/ngx_http_acme_module.html), [its project](https://github.com/nginx/nginx-acme), [image](https://github.com/docker-library/docs/blob/master/nginx/README.md), [proxy_pass](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_pass), [resolver](https://nginx.org/en/docs/http/ngx_http_core_module.html#resolver) · Let's Encrypt: [limits](https://letsencrypt.org/docs/rate-limits/), [checks](https://letsencrypt.org/docs/challenge-types/), [shorter certificates](https://letsencrypt.org/2025/12/02/from-90-to-45), [no more emails](https://letsencrypt.org/2025/06/26/expiration-notification-service-has-ended/) · [Contabo's firewall](https://help.contabo.com/en/support/solutions/articles/103000390430-firewall-what-is-it-and-how-does-it-protect-my-vps-vds-) · Namecheap: [`A` records](https://www.namecheap.com/support/knowledgebase/article.aspx/319/2237/how-can-i-set-up-an-a-address-record-for-my-domain/) · [`.dev` needs HTTPS](https://www.registry.google/domains/dev/) · [Docker's firewall rules](https://docs.docker.com/engine/network/firewall-iptables/).
