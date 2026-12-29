---
type: resource
created: 2026-12-29
tags: [vps, hosting, cloudflare, nginx, how-to]
---
# VPS - Domains and HTTPS

How an address such as `notes-api.dekoubrown.dev` reaches the right container, with HTTPS. Part of [[VPS]]. Do [[VPS - Setup]] first.

```mermaid
sequenceDiagram
  participant V as Visitor
  participant C as Cloudflare
  participant N as Nginx (VPS)
  participant A as notes-api (container)
  V->>C: https://notes-api.dekoubrown.dev
  Note over V,C: Cloudflare's public certificate, renewed by Cloudflare
  C->>N: HTTPS on port 443
  Note over C,N: Origin certificate, created by me
  N->>A: HTTP on port 8080, inside the server
  A-->>V: the answer, by the same way back
```

Steps 1 to 6 are done once. After that, a new app needs only [[#Add an address for an app|one record and one small file]].

> [!note] This waits for a decision
> Cloudflare in front of the server is proposed in [[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare|URL-ADR-013]], not accepted yet. Without Cloudflare, steps 1 to 3 and 6 change.

## 1. Move the domain's DNS to Cloudflare

> [!danger] Copy the existing records first
> If a site or a mailbox already uses `dekoubrown.dev`, its records must exist at Cloudflare **before** the change. A forgotten `MX` record means lost email.

1. At the current DNS host, write down every record, or export them.
2. If DNSSEC is on at the registrar, turn it off first. Otherwise the domain can become unreachable.
3. In Cloudflare: **Domains → Onboard a domain**, enter `dekoubrown.dev`, choose the Free plan.
4. Compare the records Cloudflare found with your list, and add the missing ones.
5. At the registrar, replace the nameservers with the two that Cloudflare gives. Allow up to 24 hours.
6. When the domain is *Active*, DNSSEC can be turned on again, from Cloudflare.

**Check**, from the Mac: two names ending in `ns.cloudflare.com`.

```bash
dig +short NS dekoubrown.dev
```

## 2. Choose the HTTPS settings

In Cloudflare, for the domain:

| Where | Setting | Why |
| --- | --- | --- |
| **SSL/TLS → Overview → Configure** | **Full (strict)** | Cloudflare checks the server's certificate. *Flexible* would send everything to the server unencrypted |
| **SSL/TLS → Edge Certificates** | **Always Use HTTPS**: on | `http://` is redirected to `https://` by Cloudflare, so the server needs port 443 only |

## 3. Create the origin certificate

It encrypts the way between Cloudflare and the server. Browsers don't trust it, and they never see it.

1. In Cloudflare: **SSL/TLS → Origin Server → Create Certificate**.
2. Keep the proposed names: `dekoubrown.dev` and `*.dekoubrown.dev`.
3. Choose the validity, 15 years at most, and the format **PEM**.
4. Leave the page open: the private key is shown only once.

**Server**: paste the certificate into the first file and the key into the second.

```bash
sudo install -d -m 700 /opt/edge/certs
```

```bash
sudo nano /opt/edge/certs/dekoubrown.dev.pem
```

```bash
sudo nano /opt/edge/certs/dekoubrown.dev.key
```

```bash
sudo chmod 600 /opt/edge/certs/*
```

**Check:** the command shows the expiry date. Write it in [[VPS#My server|VPS]], because Cloudflare sends no reminder.

```bash
sudo openssl x509 -in /opt/edge/certs/dekoubrown.dev.pem -noout -enddate
```

> [!tip] One level only
> The certificates cover `notes-api.dekoubrown.dev`, not `api.notes.dekoubrown.dev`. That is why the names use a dash.

## 4. Write Nginx's files

```bash
sudo mkdir -p /opt/edge/conf.d /opt/edge/snippets
```

```text
/opt/edge/
├─ compose.yaml
├─ cloudflare-ips.txt       # Cloudflare's addresses, downloaded
├─ certs/                   # the origin certificate and its key
├─ conf.d/
│  ├─ 00-base.conf          # settings shared by every app
│  └─ notes-api.conf        # one file per app
└─ snippets/
   ├─ cloudflare-ips.conf   # made from cloudflare-ips.txt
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
    ports:
      - "0.0.0.0:443:443"   # the only published port of the whole server
    volumes:
      - ./conf.d:/etc/nginx/conf.d:ro
      - ./snippets:/etc/nginx/snippets:ro
      - ./certs:/etc/nginx/certs:ro
    networks: [edge]
    mem_limit: 128m

networks:
  edge:
    external: true
```

**`/opt/edge/conf.d/00-base.conf`**

```nginx
# The origin certificate serves every address of the domain.
ssl_certificate     /etc/nginx/certs/dekoubrown.dev.pem;
ssl_certificate_key /etc/nginx/certs/dekoubrown.dev.key;
ssl_protocols       TLSv1.2 TLSv1.3;

# Docker's DNS. Apps are looked up at each request, so Nginx starts even when an app is stopped.
resolver 127.0.0.11 valid=10s ipv6=off;

# The visitor's address comes from Cloudflare's header, and only when Cloudflare sends the request.
include /etc/nginx/snippets/cloudflare-ips.conf;
real_ip_header CF-Connecting-IP;

server_tokens off;
client_max_body_size 10m;

# No visitor address and no query string in the access log.
log_format no_address '$time_iso8601 $host $request_method $uri $status $body_bytes_sent $request_time';

# Needed for WebSockets (SignalR, for example).
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      '';
}

# An address that no app claims gets no answer.
server {
    listen 443 ssl default_server;
    server_name _;
    access_log off;
    return 444;
}
```

**`/opt/edge/snippets/site.conf`**

```nginx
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
proxy_read_timeout 120s;
```

**Cloudflare's addresses**

```bash
curl -fsS https://www.cloudflare.com/ips-v4 | sudo tee /opt/edge/cloudflare-ips.txt
```

```bash
sed -E '/^$/d; s/.*/set_real_ip_from &;/' /opt/edge/cloudflare-ips.txt | sudo tee /opt/edge/snippets/cloudflare-ips.conf
```

> [!note] The error log still shows addresses
> The access log above has none, but Nginx writes the visitor's address in its **error** log when a request fails. For an app that promises no addresses in the logs (NFR-007 of the [[URL Shortener - Brief|URL Shortener]]), decide what to do about it in [[URL-122]].

## 5. Start Nginx

```bash
cd /opt/edge && sudo docker compose up -d
```

**Check:** `syntax is ok` and `test is successful`.

```bash
sudo docker compose exec nginx nginx -t
```

## 6. Let only Cloudflare in

Port 443 is now open to the whole internet, and ufw cannot close it ([[VPS - Setup#4. Turn on the firewall|why]]). Someone who finds the server's address could go around Cloudflare. Docker keeps a place for this kind of rule: the chain `DOCKER-USER`.

```bash
sudo nano /usr/local/sbin/cloudflare-only
```

```bash
#!/usr/bin/env bash
# cloudflare-only: new connections from the internet to a container are dropped, unless Cloudflare makes them.
set -euo pipefail

readonly RANGES_FILE=/opt/edge/cloudflare-ips.txt

fail() { echo "cloudflare-only: $*" >&2; exit 1; }

interface="$(ip -4 route show default | grep -oP -m1 'dev \K\S+')" || fail "no network interface found"
[[ -s "$RANGES_FILE" ]] || fail "$RANGES_FILE is missing or empty"

iptables -F DOCKER-USER
iptables -A DOCKER-USER -i "$interface" -m conntrack --ctstate ESTABLISHED,RELATED -j RETURN
while read -r range || [[ -n "$range" ]]; do
  [[ -n "$range" ]] || continue
  iptables -A DOCKER-USER -i "$interface" -s "$range" -j RETURN
done < "$RANGES_FILE"
iptables -A DOCKER-USER -i "$interface" -j DROP

echo "cloudflare-only: active on $interface"
```

The rules disappear at each restart, so systemd puts them back after Docker:

```bash
sudo nano /etc/systemd/system/cloudflare-only.service
```

```ini
[Unit]
Description=Let only Cloudflare reach the containers
Requires=docker.service
After=docker.service

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/local/sbin/cloudflare-only

[Install]
WantedBy=multi-user.target
```

```bash
sudo chmod 755 /usr/local/sbin/cloudflare-only && sudo systemctl daemon-reload && sudo systemctl enable --now cloudflare-only
```

**Check**, from the Mac: port 22 answers, and port 443 ends with a timeout.

```bash
nc -vz -w 5 SERVER_IP 22
```

```bash
nc -vz -w 5 SERVER_IP 443
```

This also protects you from yourself: if a Compose file publishes a database port by mistake, strangers still cannot reach it.

| Other way | When it is better |
| --- | --- |
| The provider's own firewall, if it has one | Simpler: allow 22 from everywhere and 443 from Cloudflare's list, in a web page. It can replace the script |
| Cloudflare Tunnel | A small program on the server calls Cloudflare, and no web port is open at all. One more program to trust and to run |

> [!note] What this does not stop
> Another Cloudflare customer can send traffic through Cloudflare to your server's address. If that ever matters, add Cloudflare's *Authenticated Origin Pulls* with your own certificate; it exists on the free plan.

## Add an address for an app

Do this for each new app. The example is an API named `notes-api` that listens on port 8080.

**1. In Cloudflare, DNS → Records → Add record**

| Type | Name | Content | Proxy |
| --- | --- | --- | --- |
| `A` | `notes-api` | the server's IPv4 address | **Proxied** (orange cloud) |

A grey cloud would publish the server's address, and the firewall would refuse the visitors. Don't add an `AAAA` record: Nginx listens on IPv4 only.

**2. On the server**, `/opt/edge/conf.d/notes-api.conf`

```nginx
server {
    listen 443 ssl;
    server_name notes-api.dekoubrown.dev;
    include /etc/nginx/snippets/site.conf;

    location / {
        # The name is the service's name in the app's compose.yaml.
        set $app http://notes-api:8080;
        proxy_pass $app;
        include /etc/nginx/snippets/proxy.conf;
    }
}
```

Keep the `set` line. With the name written directly in `proxy_pass`, Nginx refuses to start when that app is stopped, and every other app goes down with it.

**3. Test, then reload.** A reload does not cut the visitors who are connected.

```bash
cd /opt/edge && sudo docker compose exec nginx nginx -t && sudo docker compose exec nginx nginx -s reload
```

**Check**, from the Mac: `503` and the "not available" text while the app is not there, then the app's own answer.

```bash
curl -i https://notes-api.dekoubrown.dev/
```

## Limits to know

On Cloudflare's free plan, an upload is limited to 100 MB, and a request that gets no answer for 125 seconds ends with an error `524`. Long work belongs in the background, not in a request. `client_max_body_size` above allows 10 MB; raise it in the app's own file if it needs more.

When Cloudflare's list of addresses changes (rarely), run the two commands of *Cloudflare's addresses* again, then:

```bash
sudo systemctl restart cloudflare-only && cd /opt/edge && sudo docker compose exec nginx nginx -s reload
```

**Next:** [[VPS - Deploy an App]].

## Sources

Read on 2026-12-29. Cloudflare: [moving the DNS](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/), [Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/), [Always Use HTTPS](https://developers.cloudflare.com/ssl/edge-certificates/additional-options/always-use-https/), [origin certificates](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/), [visitor addresses](https://developers.cloudflare.com/support/troubleshooting/restoring-visitor-ips/restoring-original-visitor-ips/), [IP addresses](https://developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses/), [Authenticated Origin Pulls](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/), [Tunnel](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/), [time limits](https://developers.cloudflare.com/fundamentals/reference/connection-limits/), [upload limits](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/) · [Docker's firewall rules](https://docs.docker.com/engine/network/firewall-iptables/) · [Nginx image](https://github.com/docker-library/docs/blob/master/nginx/README.md), [proxy_pass](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_pass), [resolver](https://nginx.org/en/docs/http/ngx_http_core_module.html#resolver).
