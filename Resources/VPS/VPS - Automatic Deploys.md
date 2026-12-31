---
type: resource
created: 2026-12-29
tags: [vps, hosting, deployment, github-actions, how-to]
---
# VPS - Automatic Deploys

A push to `main` puts the new version online, and a broken version is replaced by the previous one. Part of [[VPS]]. The app must already run by hand: [[VPS - Deploy an App]].

```mermaid
flowchart LR
  P["Push to main"] --> T["Tests"] --> I["Image in ghcr.io,<br/>named after the commit"] --> S["SSH to the VPS:<br/>the commit's SHA"] --> D["deploy-app"]
  D -->|healthy| OK["Online, run is green"]
  D -->|not healthy| RB["Previous version again,<br/>run is red"]
```

GitHub needs a key to the server, and that key could be stolen. So it is made nearly useless: it opens no terminal, and the only thing it can do is start a version of **one** app.

## 1. Create the account `deploy`

Once for the whole server.

```bash
sudo adduser --disabled-password --gecos "" deploy
```

```bash
sudo install -d -m 700 -o deploy -g deploy /home/deploy/.ssh
```

Let it run the deployment script as root, and nothing else:

```bash
echo 'deploy ALL=(root) NOPASSWD: /usr/local/sbin/deploy-app' | sudo tee /etc/sudoers.d/deploy && sudo chmod 440 /etc/sudoers.d/deploy
```

**Check:** the answer is `parsed OK`.

```bash
sudo visudo -cf /etc/sudoers.d/deploy
```

## 2. Create a key for the app

One key per repository. A leaked key then reaches one app only. The example is the URL Shortener's API, `go-api`, in the folder `urlshortener/api`. Its website, `go`, in `urlshortener/web`, gets a key of its own the same way.

**Mac**. No passphrase this time, because GitHub cannot type one.

```bash
ssh-keygen -t ed25519 -N "" -f ~/.ssh/deploy_go-api -C "github-go-api"
```

```bash
cat ~/.ssh/deploy_go-api.pub
```

**Server**: open the list of keys.

```bash
sudo nano /home/deploy/.ssh/authorized_keys
```

Add **one line**: the text below, a space, then the public key.

```text
restrict,command="sudo /usr/local/sbin/deploy-app urlshortener/api \"$SSH_ORIGINAL_COMMAND\"" ssh-ed25519 AAAA… github-go-api
```

```bash
sudo chown deploy:deploy /home/deploy/.ssh/authorized_keys && sudo chmod 600 /home/deploy/.ssh/authorized_keys
```

`command=` runs the script whatever the caller asks for, and what the caller asked for becomes the version. The script refuses anything that is not a commit SHA. `restrict` turns off the terminal and the tunnels.

**Check**, from the Mac: the first command is refused with *the version must be a full commit SHA*, and the second starts the version again.

```bash
ssh -i ~/.ssh/deploy_go-api -o IdentitiesOnly=yes deploy@SERVER_IP "cat /etc/passwd"
```

```bash
ssh -i ~/.ssh/deploy_go-api -o IdentitiesOnly=yes deploy@SERVER_IP FULL_COMMIT_SHA
```

## 3. Give the key to GitHub

The server's own identity goes in too, so that GitHub cannot be sent to a false server.

**Mac**

```bash
ssh-keyscan -t ed25519 SERVER_IP 2>/dev/null | grep -v '^#'
```

It prints one line, which starts with the address: `SERVER_IP ssh-ed25519 AAAA…`. The secret is this whole line, address included. Without the `grep`, a line that starts with `#` can come first: it is only a comment.

**Server**: compare. Both fingerprints must be the same.

```bash
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
```

**Mac**

```bash
ssh-keyscan -t ed25519 SERVER_IP 2>/dev/null | ssh-keygen -lf -
```

In the app's repository: **Settings → Secrets and variables → Actions → New repository secret**.

| Secret            | Value                                                                      |
| ----------------- | -------------------------------------------------------------------------- |
| `VPS_HOST`        | The server's IP address, exactly as in the line above. Not a domain name    |
| `VPS_KNOWN_HOSTS` | The whole line that starts with the address. Not the fingerprint            |
| `VPS_DEPLOY_KEY`  | The whole content of `~/.ssh/deploy_go-api`, with its first and last lines |

Each repository has its own `VPS_DEPLOY_KEY`. The key decides which app the server starts, so with the wrong one the server looks for an image that does not exist. The other two secrets are the same in both.

| Repository | Key file on the Mac | What it starts |
| --- | --- | --- |
| `UrlShortener-api` | `~/.ssh/deploy_go-api` | `urlshortener/api` |
| `UrlShortener-web` | `~/.ssh/deploy_go` | `urlshortener/web` |

To copy a private key without opening it: `pbcopy < ~/.ssh/deploy_go-api`.

Once the run on GitHub is green, delete the private key from the Mac: `rm ~/.ssh/deploy_go-api`. If it is ever needed again, make a new one.

## 4. Add the deployment to the workflow

> [!note] The URL Shortener already has this
> The job `deploy` is in the `ci.yml` of both repositories, with everything this step says ([[URL-110]], [[URL-114]]). Each only needs its three secrets of step 3.

At the end of `.github/workflows/deploy.yml`, under `jobs:`

```yaml
  deploy:
    name: Deploy to the VPS
    needs: image
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    steps:
      - name: Start the new version
        env:
          VPS_HOST: ${{ secrets.VPS_HOST }}
          VPS_KNOWN_HOSTS: ${{ secrets.VPS_KNOWN_HOSTS }}
          VPS_DEPLOY_KEY: ${{ secrets.VPS_DEPLOY_KEY }}
        run: |
          install -d -m 700 ~/.ssh
          printf '%s\n' "$VPS_KNOWN_HOSTS" > ~/.ssh/known_hosts
          (umask 077 && printf '%s\n' "$VPS_DEPLOY_KEY" > ~/.ssh/deploy)
          ssh -i ~/.ssh/deploy -o IdentitiesOnly=yes "deploy@$VPS_HOST" "$GITHUB_SHA"
```

If the repository already has a workflow that runs the tests, put the jobs `image` and `deploy` in it, with `needs:` naming the job of the tests and `if: github.ref == 'refs/heads/main'` on both. Otherwise a version can go online while its tests fail. Two settings of `ci.yml` need care: the job `image` needs `packages: write`, and `cancel-in-progress` must not cut a deployment.

## 5. Prove that it protects you

Do this once per app, before you need it.

- [ ] Push a small visible change to `main`: it is online, and the run is green
- [ ] Push a version that is broken on purpose, for example with a health address that answers `500`: the run is red, and the site still works with the previous version
- [ ] On the server, `sudo docker compose ps` in the app's folder shows the previous version

> [!note] A deployment has a short gap
> Docker stops the old container before it starts the new one. Visitors see "not available" for a few seconds, and longer if the new version is broken: up to two minutes, the time the script waits.

## A new app later

Steps 2 to 4 again, with the new name. To take an app's access away, delete its line in `/home/deploy/.ssh/authorized_keys`.

## Why GitHub calls the server

A senior engineer suggested another way: GitHub builds the image and sends it to Docker Hub, and the VPS pulls it and runs it, so GitHub never contacts the server. **Decided on 2026-12-29: keep SSH and GitHub's registry.**

Both ways build on GitHub, and in both the server pulls the image from a registry. They differ on who starts the update:

| | GitHub calls the server (chosen) | The server looks for new images |
| --- | --- | --- |
| Key to the server on GitHub | Yes, but it can only start an existing version of one app | None |
| SSH from the internet | Must stay open: GitHub's addresses change, and GitHub advises against allowing its ranges | Can be closed to everyone but me |
| Does GitHub know if it worked? | Yes: the run is red when the new version fails, as [[URL-110]] requires | No: the run is green once the image is uploaded. It needs a separate alert |
| Several servers | GitHub must call each one | Each one updates itself |
| To install on the server | The script `deploy-app` | The same script, and something that watches the registry |

In both, someone who takes over the GitHub repository can put their code on the server. Two-factor authentication on GitHub protects against that, not the choice made here.

**Why not Docker Hub:** its free plan has one private repository, and the URL Shortener alone needs two. GitHub's registry is free for now, and GitHub promises at least a month's notice before a change.

**Change to the other way when** SSH is closed to the internet, or when there is a second server. Then take care of four things:

- Start `deploy-app` from a systemd timer. Don't use Watchtower: it was archived in December 2025, and its authors advised against it in production.
- Remember the last version that was tried. Otherwise a broken version is tried again every minute, and a rollback done by hand is undone.
- Keep naming the images after the commit. A name that moves, such as `main`, only tells the server that there is something new.
- Send an alert when a version fails, because GitHub will not show it.

**Next:** [[VPS - Backups]].

## Sources

For the comparison, read on 2026-12-29: [Docker Hub's limits](https://docs.docker.com/docker-hub/usage/) · [price of GitHub's registry](https://docs.github.com/en/billing/concepts/product-billing/github-packages) · [addresses of GitHub's runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) · [Watchtower](https://github.com/containrrr/watchtower).

Read on 2026-12-29: [`restrict` and `command=`](https://manpages.ubuntu.com/manpages/noble/en/man8/sshd.8.html) in the manual of sshd · [publishing images from GitHub Actions](https://docs.github.com/en/actions/tutorials/publish-packages/publish-docker-images). The versions of the actions were compared with their tags on GitHub the same day.
