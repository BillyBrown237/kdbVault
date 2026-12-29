---
type: resource
created: 2026-12-29
tags: [vps, hosting, cloudflare, how-to]
---
# VPS - Cloudflare Alternative

> [!important] Not used
> On 2026-12-29 I chose to stay with Namecheap ([[VPS - Domains and HTTPS]]). This note keeps the other way ready, in case I change my mind. Part of [[VPS]].

Cloudflare would stand between the visitors and the server: it would manage the domain's DNS and pass on every request.

## When it would be worth it

- Someone floods the server with requests
- I need the visitor's country without keeping a location database
- I want Cloudflare Access in front of a private page. [[URL-ADR-014 - Protect the admin dashboard with Cloudflare Access|URL-ADR-014]] planned it for the URL Shortener's dashboard; a private network replaced it ([[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale|URL-ADR-017]])

## What the free plan costs in other ways

| Drawback | What it means |
| --- | --- |
| Cloudflare can read all the traffic | Visitors' addresses, API keys, what is typed in forms. The privacy notices must say so |
| When Cloudflare is down, so are my apps | In November 2025 an outage lasted about 3 hours for most traffic. The free plan has no uptime guarantee, and its support is a community forum |
| Limits per request | An upload is limited to 100 MB, and a request without an answer for 125 seconds ends with an error `524` |
| Not for videos or many large files | Its terms allow it to limit such a site |
| Bot Fight Mode can block API clients | Custom rules cannot make exceptions, so leave it off |
| Names stay one level deep | The free certificate covers `go-api.dekoubrown.dev`, not `api.go.dekoubrown.dev` |
| Namecheap's email forwarding stops | Its replacement, Email Routing, is free |

## 1. Move the domain's DNS

> [!danger] Prepare the existing records first
> The records that you keep must exist at Cloudflare **before** the change. A forgotten one breaks what uses it, email first.

**What `dekoubrown.dev` has today**, read from the public DNS on 2026-12-29. Namecheap manages it, and DNSSEC is off. Compare with Namecheap's own list (**Advanced DNS**), because a public search cannot find every name.

| Record | What it is for | At Cloudflare |
| --- | --- | --- |
| `A` for `dekoubrown.dev` | Points to a Contabo server, probably this one | Copy it once a site answers there |
| `A` for `*` (every other name) | The same server | Don't copy it: each app gets its own record |
| `MX` to `eforward1` … `eforward5.registrar-servers.com` | Namecheap's email forwarding | **Don't copy.** Replaced by Cloudflare's Email Routing |
| `TXT` starting with `v=spf1 include:spf.efwd…` | Same | Don't copy. Email Routing adds its own |
| `TXT` starting with `brevo-code:` | Brevo, for sending emails | Copy |
| `CNAME` `brevo1._domainkey` and `brevo2._domainkey` | Brevo's signature | Copy, with the **grey** cloud |
| `TXT` `_dmarc` | Email policy, with reports to Brevo | Copy |

> [!warning] Namecheap's email forwarding stops with the move
> It works only while Namecheap manages the DNS. If you receive mail at an address `@dekoubrown.dev`, write down the addresses and where they go, then create them again in Cloudflare's **Email Routing**, which is free. Do it as soon as the domain is *Active*: mail that arrives in between can be lost.

1. At Namecheap, write down every record and every forwarded address.
2. In Cloudflare: **Domains → Onboard a domain**, enter `dekoubrown.dev`, choose the Free plan.
3. Compare the records Cloudflare found with the table above. Add the missing ones, and delete the old `MX` and SPF records: Email Routing refuses to start while another provider's `MX` records are there.
4. At Namecheap, **Domain List → Manage → Nameservers → Custom DNS**: enter the two names that Cloudflare gives. Allow up to 24 hours.
5. When the domain is *Active*, set up Email Routing, then send yourself a test email. Send one through Brevo too.
6. Turn on DNSSEC from Cloudflare, if you want it.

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

**Check:** the command shows the expiry date. Write it in the table of [[VPS#My server|VPS]], because Cloudflare sends no reminder.

```bash
sudo openssl x509 -in /opt/edge/certs/dekoubrown.dev.pem -noout -enddate
```

> [!tip] One level only
> The certificates cover `go-api.dekoubrown.dev`, not `api.go.dekoubrown.dev`. That is why the names use a dash.

## 4. Change Nginx's files

Start from the files of [[VPS - Domains and HTTPS#2. Write Nginx's files|the current guide]].

**Cloudflare's addresses**

```bash
curl -fsS https://www.cloudflare.com/ips-v4 | sudo tee /opt/edge/cloudflare-ips.txt
```

```bash
sed -E '/^$/d; s/.*/set_real_ip_from &;/' /opt/edge/cloudflare-ips.txt | sudo tee /opt/edge/snippets/cloudflare-ips.conf
```

| File | Change |
| --- | --- |
| `compose.yaml` | Delete the line of port 80, and add the volume `./certs:/etc/nginx/certs:ro` |
| `conf.d/00-base.conf` | Delete `acme_issuer`, `acme_shared_zone` and the server of port 80. Add the lines below |
| `snippets/site.conf` | Delete the four lines of the certificate |

```nginx
ssl_certificate     /etc/nginx/certs/dekoubrown.dev.pem;
ssl_certificate_key /etc/nginx/certs/dekoubrown.dev.key;

# The visitor's address comes from Cloudflare's header, and only when Cloudflare sends the request.
include /etc/nginx/snippets/cloudflare-ips.conf;
real_ip_header CF-Connecting-IP;
```

Without the last lines, every visitor would have Cloudflare's address, and they would all share one limit.

Then, for each app, add an `A` record at Cloudflare with the server's address and the **orange** cloud. Don't add an `AAAA` record: Nginx listens on IPv4 only.

## 5. Let only Cloudflare in

With Cloudflare in front, a stranger who knows the server's address could still go around it, and ufw cannot stop that ([[VPS - Setup#4. Turn on the firewall|why]]). The address of this server has been public in the DNS, so this step is not optional. Docker keeps a place for this kind of rule: the chain `DOCKER-USER`.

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

Add `etc/systemd/system/cloudflare-only.service` to the list `SERVER_FILES` of the [[VPS - Backups#5. Install the script|backup script]].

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
| [[VPS - Domains and HTTPS#4. Check what is open\|Contabo's own firewall]] | Simpler: allow 22 from everywhere and 443 from Cloudflare's list only, in a web page, and remove 80. It can replace the script |
| Cloudflare Tunnel | A small program on the server calls Cloudflare, and no web port is open at all. One more program to trust and to run |

> [!note] What this does not stop
> Another Cloudflare customer can send traffic through Cloudflare to your server's address. If that ever matters, add Cloudflare's *Authenticated Origin Pulls* with your own certificate; it exists on the free plan.

## Sources

Read on 2026-12-29. Cloudflare: [moving the DNS](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/), [Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/), [Always Use HTTPS](https://developers.cloudflare.com/ssl/edge-certificates/additional-options/always-use-https/), [origin certificates](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/), [visitor addresses](https://developers.cloudflare.com/support/troubleshooting/restoring-visitor-ips/restoring-original-visitor-ips/), [IP addresses](https://developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses/), [Authenticated Origin Pulls](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/), [Tunnel](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/), [time limits](https://developers.cloudflare.com/fundamentals/reference/connection-limits/), [upload limits](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/) · Email: [Namecheap's forwarding](https://www.namecheap.com/support/knowledgebase/article.aspx/308/2214/how-to-set-up-free-email-forwarding/), [Cloudflare's Email Routing](https://developers.cloudflare.com/email-service/get-started/route-emails/) · The free plan: [comparison](https://www.cloudflare.com/plans/network-cdn.md), [terms](https://www.cloudflare.com/service-specific-terms-application-services/), [Bot Fight Mode](https://developers.cloudflare.com/bots/get-started/bot-fight-mode/), [the outage of November 2025](https://blog.cloudflare.com/18-november-2025-outage/) · [Docker's firewall rules](https://docs.docker.com/engine/network/firewall-iptables/).
