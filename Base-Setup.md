![Build it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-build.svg)

# 🔧 Base Setup

> [!NOTE]
> **How long:** about 2½ minutes of `apt` on a fast connection (measured: 75 s to upgrade, 70 s to install). Nothing here needs to be done in one sitting.


> [!NOTE]
> **Verified on my server (8 December 2026):** `unattended-upgrades` enabled, linger on, Tailscale connected, Samba and Cockpit running. **Not configured:** a firewall
> (stock Ubuntu Server leaves it off; I could not read its state without sudo today), and password logins for SSH are still allowed (my SSH config has no
> `PasswordAuthentication` line, so the default, yes, applies).

## 🧱 First: check that all your storage is available

After the clone and before `scripts/bootstrap.sh`, run `scripts/preflight.sh`. It is read-only and must end with **"Storage is fully available"**: all of the disk is in use (not half, as the installer's default leaves it), nothing is mounted read-only, every drive in `/etc/fstab` is mounted, and at least 20 GB is free. `bootstrap.sh` runs it itself as the first step and stops if it fails, so a half-empty disk or a missing drive cannot surface weeks later as a full disk. Details and the fix for each line: [Installing Ubuntu Server](Installing-Ubuntu-Server#-the-mandatory-storage-check-scriptspreflightsh).

## 📦 What step 2 installs, and why

The commands are in the [README, step 2](https://github.com/stingrayzboy/homeserver#2-install-packages-and-get-this-repo-on-the-server) (one copy-paste block). Security updates (`unattended-upgrades`) are already on in a default Ubuntu Server install.

| Package | Used for |
| --- | --- |
| `podman` | Runs the containers |
| `curl`, `pciutils` | Downloads and health checks; listing the graphics card (`lspci`) so the setup can tell whether you have an Intel GPU |
| `unattended-upgrades` | Applies Ubuntu security updates by itself |
| `git` | Fetches this repo |
| `samba`, `smbclient` | Network shares, and a tool to test them |
| `smartmontools` | Disk health tests |
| `rsync` | Copying files and deploys |
| `ffmpeg`, `vainfo` | Video tools, and a way to list what your GPU can encode and decode |
| `intel-media-va-driver` | Intel integrated graphics for hardware transcoding (AMD: `mesa-va-drivers`; NVIDIA: see [Hardware Acceleration](Hardware-Acceleration); no GPU or a VM: skip) |

`sudo loginctl enable-linger $USER` lets rootless containers keep running after you log out and start at boot. Check it: `loginctl show-user $USER | grep Linger` says `Linger=yes`.

## 🔑 3. SSH keys

From your own computer: `ssh-copy-id <user>@<server-ip>`. Optionally turn off passwords by creating
`/etc/ssh/sshd_config.d/10-keys-only.conf` containing `PasswordAuthentication no`, then
`sudo systemctl restart ssh`. Test a second login before closing your first session.

## 🌍 4. Remote access

Install Tailscale and run `sudo tailscale up`. See [Remote Access with Tailscale](Remote-Access-with-Tailscale).

## 📥 5. Folders and owners

`scripts/bootstrap.sh` creates them and gives Prometheus (65534), Grafana (472) and Loki (10001) their folders. Do it by hand and Prometheus crashes at start (`Unable to create mmap-ed active query log`): found by the [clean-install test](Clean-Install-Test-Report).

Next: [Podman and Quadlet](Podman-and-Quadlet).
