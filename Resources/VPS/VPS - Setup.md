---
type: resource
created: 2026-12-29
tags: [vps, hosting, security, how-to]
---
# VPS - Setup

From a brand-new Ubuntu 24.04 server to a safe one with Docker. Part of [[VPS]]. This is also the work of [[URL-122]].

Do the steps in order. Each one ends with a check: don't go on until the check passes.

> [!danger] Before touching SSH
> Find the **emergency console** in the provider's control panel (often called VNC, KVM or rescue) and log in with it once. If a mistake locks you out of SSH, it is the only way back in.

**Also before you start:** turn on two-factor authentication at the VPS provider, the domain's registrar (Namecheap) and GitHub. Whoever controls one of these accounts controls the server or its address.

In the commands, replace `SERVER_IP` with the server's address. **Mac** and **Server** say where to type.

## 1. Look at the server

**Mac**

```bash
ssh root@SERVER_IP
```

**Server**

```bash
uname -m; nproc; free -h; df -h /; lsb_release -ds
```

Write the answers in the table of [[VPS#My server|VPS]]. `uname -m` matters most: `x86_64` runs `amd64` images, `aarch64` runs `arm64` images. An image built for the other type does not start.

Then install the pending updates:

```bash
apt update && apt full-upgrade -y
```

```bash
[ -f /var/run/reboot-required ] && reboot
```

Leave the clock in UTC. The logs, the backups and GitHub then all show the same time.

## 2. Create your own account

Working as `root` turns every typing mistake into damage. You will use an account of your own and ask for root rights with `sudo`.

**Mac**: create a key for this server only. Give it a passphrase.

```bash
ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519_vps -C "billy@vps"
```

**Server**, as root. Choose a strong password: `sudo` will ask for it.

```bash
adduser billy
```

```bash
usermod -aG sudo billy
```

**Mac**: send the public key.

```bash
ssh-copy-id -i ~/.ssh/id_ed25519_vps.pub billy@SERVER_IP
```

> [!tip] "Permission denied (publickey)" here?
> The provider already refuses passwords. Copy root's key to the new account instead, on the server: `install -d -m 700 -o billy -g billy /home/billy/.ssh`, then put the line of `id_ed25519_vps.pub` into `/home/billy/.ssh/authorized_keys`, then `chown billy:billy /home/billy/.ssh/authorized_keys` and `chmod 600 /home/billy/.ssh/authorized_keys`.

**Mac**: add this at the end of `~/.ssh/config`, so that `ssh vps` is enough.

```text
Host vps
  HostName SERVER_IP
  User billy
  IdentityFile ~/.ssh/id_ed25519_vps
  IdentitiesOnly yes
  AddKeysToAgent yes
  UseKeychain yes
```

**Check**, from the Mac: this logs in without the server's password, then answers `root`.

```bash
ssh -t vps sudo whoami
```

## 3. Refuse passwords and root

> [!danger] Keep the root session open
> Do this step in a second terminal. Close the first one only when the check has passed.

**Server**: create the file.

```bash
sudo nano /etc/ssh/sshd_config.d/00-hardening.conf
```

```text
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
```

The name starts with `00` on purpose. SSH keeps the **first** value it reads, and many providers ship a `50-cloud-init.conf` in the same folder that allows passwords. A file named `99-…` would be ignored without a word.

```bash
sudo sshd -t && sudo systemctl restart ssh.service
```

**Check 1**, on the server: the three lines must say `no`.

```bash
sudo sshd -T | grep -Ei '^(permitrootlogin|passwordauthentication|kbdinteractiveauthentication)'
```

**Check 2**, from the Mac: the first command still logs in, and the other two are refused with `Permission denied (publickey)`.

```bash
ssh vps exit && echo "my key works"
```

```bash
ssh -o PubkeyAuthentication=no vps
```

```bash
ssh root@SERVER_IP
```

SSH stays on port 22. Another port only makes the logs quieter, and on Ubuntu 24.04 the port also involves a systemd socket. Keys are what protects the server.

## 4. Turn on the firewall

**Server**. The order matters: allow SSH first.

```bash
sudo ufw allow OpenSSH
```

```bash
sudo ufw default deny incoming && sudo ufw default allow outgoing
```

```bash
sudo ufw enable
```

**Check:** `OpenSSH` is the only service in the list, and a new `ssh vps` still works.

```bash
sudo ufw status verbose
```

> [!warning] ufw does not see Docker
> A port published by a container is open to the internet **even if ufw refuses it**. Docker sends the traffic elsewhere before ufw looks at it. That is why only Nginx publishes a port, and why [[VPS - Domains and HTTPS#4. Check what is open|Contabo's own firewall]] is worth turning on: it filters before the server.

## 5. Block repeated failed logins

With passwords refused, nobody can guess their way in. This step stops the robots that keep trying and fill the logs.

```bash
sudo apt install -y fail2ban python3-systemd
```

```bash
sudo nano /etc/fail2ban/jail.d/sshd.local
```

```text
[sshd]
enabled = true
backend = systemd
maxretry = 5
findtime = 10m
bantime = 1h
```

```bash
sudo systemctl enable fail2ban && sudo systemctl restart fail2ban
```

**Check:** the answer shows the jail `sshd` with its counters.

```bash
sudo fail2ban-client status sshd
```

Banned yourself? Use the provider's console, then `sudo fail2ban-client set sshd unbanip YOUR_IP`.

## 6. Let security updates install themselves

Ubuntu does this by default, once a day. What it does not do is restart when an update needs it. Allow a restart at night:

```bash
sudo nano /etc/apt/apt.conf.d/52unattended-upgrades-local
```

```text
Unattended-Upgrade::Automatic-Reboot "true";
Unattended-Upgrade::Automatic-Reboot-Time "03:30";
```

A restart stops every app for a minute or two. They come back alone.

**Check:** the dry run ends without an error. Later runs are in `/var/log/unattended-upgrades/`.

```bash
sudo unattended-upgrade -v --dry-run
```

> [!note] Docker is not included
> Only Ubuntu's own packages are updated automatically. Docker comes from Docker's repository, so it is updated by hand, every month.

## 7. Add swap

Swap is disk space used when the memory is full. It is slow, but it avoids the sudden death of a database. See if there is some already:

```bash
swapon --show
```

If the answer is empty, create 2 GB:

```bash
sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile
```

```bash
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

**Check:** `free -h` shows 2 GB of swap.

## 8. Install Docker

Use Docker's own packages, not Ubuntu's `docker.io`.

```bash
sudo apt install -y ca-certificates curl && sudo install -m 0755 -d /etc/apt/keyrings
```

```bash
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc && sudo chmod a+r /etc/apt/keyrings/docker.asc
```

```bash
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
```

```bash
sudo apt update && sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

Set two options **before** the first container, because they only apply to new ones:

```bash
sudo nano /etc/docker/daemon.json
```

```json
{
  "log-driver": "local",
  "live-restore": true
}
```

- `local` keeps at most 100 MB of logs per container. Docker's default keeps everything until the disk is full.
- `live-restore` keeps the apps running while Docker itself restarts for a small update.

```bash
sudo systemctl restart docker
```

**Check:** the first answer is `local`, the second says "Hello from Docker!".

```bash
sudo docker info --format '{{.LoggingDriver}}'
```

```bash
sudo docker run --rm hello-world
```

> [!warning] Keep typing `sudo docker`
> Many guides add the user to the `docker` group to avoid `sudo`. That group is the same as root without a password: anyone who gets into the account owns the server.

## 9. Prepare the folders

```bash
sudo mkdir -p /opt/edge /opt/apps
```

```bash
sudo docker network create edge
```

The network `edge` is how Nginx reaches the apps.

## 10. Restart and look again

```bash
sudo reboot
```

One minute later, from the Mac:

```bash
ssh -t vps 'sudo ufw status; sudo docker network ls; sudo fail2ban-client status sshd; swapon --show'
```

- [x] The firewall is active and allows only SSH ✅ 2026-12-29
- [x] The network `edge` is still there ✅ 2026-12-29
- [x] fail2ban watches `sshd` ✅ 2026-12-29
- [x] The swap is on ✅ 2026-12-29

**Next:** [[VPS - Domains and HTTPS]].

## Sources

Read on 2026-12-29: [OpenSSH](https://ubuntu.com/server/docs/how-to/security/openssh-server/), [firewall](https://ubuntu.com/server/docs/how-to/security/firewalls/) and [automatic updates](https://ubuntu.com/server/docs/how-to/software/automatic-updates/) in Ubuntu's documentation · [sshd_config](https://manpages.ubuntu.com/manpages/noble/en/man5/sshd_config.5.html) ("the first obtained value will be used") · Docker: [install on Ubuntu](https://docs.docker.com/engine/install/ubuntu/), [the docker group](https://docs.docker.com/engine/install/linux-postinstall/), [Docker and ufw](https://docs.docker.com/engine/network/packet-filtering-firewalls/), [local logs](https://docs.docker.com/engine/logging/drivers/local/), [live restore](https://docs.docker.com/engine/daemon/live-restore/). The swap and fail2ban steps come from general knowledge, not from a page read that day.
