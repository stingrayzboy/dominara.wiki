![Build it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-build.svg)

# 🔧 Base Setup

> [!NOTE]
> **How long:** about 2½ minutes of `apt` on a fast connection (measured: 75 s to upgrade, 70 s to install). Nothing here needs to be done in one sitting.


> [!NOTE]
> **Verified on my server:** `unattended-upgrades` enabled, 0 updates pending, linger on, Tailscale
> connected. **Not configured:** a firewall (I did not check or set one up), and password logins for
> SSH are still allowed.

## 📦 1. Update and install

Security updates (`unattended-upgrades`) are already on in a default Ubuntu Server install, so there is nothing to configure.

```bash
sudo apt update && sudo apt full-upgrade -y
sudo apt install -y unattended-upgrades podman samba smbclient smartmontools rsync ffmpeg vainfo
```

| Package | Used for |
| --- | --- |
| `podman` | Runs the containers |
| `samba`, `smbclient` | Network shares, and a tool to test them |
| `smartmontools` | Disk health tests |
| `rsync` | Copying files and backups |
| `ffmpeg`, `vainfo` | Video tools, and a way to list what your GPU can encode and decode |

## 🎞️ 1b. Graphics driver (only for hardware transcoding)

Pick the line for your machine. Not sure? `lspci -nn | grep -i -E 'vga|3d|display'`, then read [Hardware Acceleration](Hardware-Acceleration).

```bash
sudo apt install -y intel-media-va-driver intel-gpu-tools    # Intel integrated graphics (5th gen Core and newer): verified
sudo apt install -y mesa-va-drivers                          # AMD GPU or APU: untested here
# NVIDIA: driver + NVIDIA Container Toolkit + a CDI spec: see Hardware Acceleration (untested here)
# No GPU, or a virtual machine: install nothing.
```

## 🔁 2. Let user services run at boot

```bash
sudo loginctl enable-linger <user>
loginctl show-user <user> | grep Linger     # should say Linger=yes
```

Without linger, rootless containers stop when you log out and do not start at boot.

## 🔑 3. SSH keys

From your own computer: `ssh-copy-id <user>@<server-ip>`. Optionally turn off passwords by creating
`/etc/ssh/sshd_config.d/10-keys-only.conf` containing `PasswordAuthentication no`, then
`sudo systemctl restart ssh`. Test a second login before closing your first session.

## 🌍 4. Remote access

Install Tailscale and run `sudo tailscale up`. See [Remote Access with Tailscale](Remote-Access-with-Tailscale).

## 📥 5. Folders

```bash
mkdir -p ~/homeserver/{data/photos,data/nextcloud,media/{movies,tv,music,homevideos},shared} \
         ~/homeserver/appdata/{immich/postgres,immich/model-cache,nextcloud/postgres,nextcloud/html,grafana} \
         ~/homeserver/jellyfin/{config,cache} \
         ~/homelab/monitoring/{grafana,prometheus/data}

# Prometheus (user 65534) and Grafana (user 472) can't write to a folder you just created: it belongs
# to "container root". Without these two lines Prometheus crashes at start.
podman unshare chown -R 65534:65534 ~/homelab/monitoring/prometheus/data
podman unshare chown -R 472:0 ~/homelab/monitoring/grafana
```

Found by the [clean-install test](Clean-Install-Test-Report): my server only worked because this had been done by hand.

Next: [Podman and Quadlet](Podman-and-Quadlet).
