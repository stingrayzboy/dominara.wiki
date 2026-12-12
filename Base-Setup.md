![Build it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-build.svg)

# 🔧 Base Setup

> [!NOTE]
> **Since the guided setup (December 2026) you do not do these steps by hand.** `dominara` installs what the modules you choose need, and nothing else; this page explains what happens and why, so you can check it or do it manually. The package table is the old manual list; the setup now installs **only the packages of the modules you selected** (the review screen lists them before anything is changed).

## 🧱 First: all of your storage must be available

Ubuntu's installer leaves about half of the disk unused by default. The guided setup runs `scripts/preflight.sh` **before it installs anything** (the storage gate) and, if space is missing, offers the one documented command (`sudo lvextend -r -l +100%FREE /dev/...`) and runs it only after you say yes. See [Installing Ubuntu Server](Installing-Ubuntu-Server).

## 📦 What gets installed, and by which module

Every module lists its own packages in `modules/<name>/module.conf`. Nothing is installed because "it is handy".

| Module | System packages it adds |
| --- | --- |
| everything with containers | `podman` (plus `curl`, `git`, `unattended-upgrades` for the base) |
| `media` (Jellyfin) | none (a container); for hardware transcoding see [Hardware Acceleration](Hardware-Acceleration) |
| `nas` (Samba) | `samba` |
| `console` (Cockpit) | `cockpit`, `cockpit-podman`, `cockpit-storaged`, `cockpit-packagekit` |
| `remote` (Tailscale) | `tailscale` (from Tailscale's own repository) |
| `settop` (Kodi) | `kodi`, `xorg`, `xinit`, `alsa-utils`, `intel-media-va-driver`, `xserver-xorg-video-dummy` |
| `backup` | `restic` |
| `monitoring`, `photos`, `files` | none (containers only) |

Removing a module takes away the packages **only it** brought (a package another module also needs stays), and keeps your data unless you say otherwise.

`sudo loginctl enable-linger $USER` (done by the setup) lets rootless containers run after you log out and start at boot. Check: `loginctl show-user $USER | grep Linger` says `Linger=yes`.

## 🔑 SSH keys

From your own computer: `ssh-copy-id <user>@<server-ip>`. Optionally turn off passwords with `/etc/ssh/sshd_config.d/10-keys-only.conf` containing `PasswordAuthentication no`, then `sudo systemctl restart ssh`. Test a second login before closing the first. The setup never changes your SSH settings.

## 🌍 Remote access

Add the `remote` module (`dominara add remote`); it installs Tailscale and shows a QR code to sign in from your phone. See [Remote Access with Tailscale](Remote-Access-with-Tailscale).

## 📥 Folders and owners

The setup creates the data folders and gives Prometheus (65534), Grafana (472) and Loki (10001) their folders. Do it by hand and Prometheus crashes at start (`Unable to create mmap-ed active query log`): found by the [clean-install test](Clean-Install-Test-Report).

Next: [Podman and Quadlet](Podman-and-Quadlet).
