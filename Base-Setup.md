# Base Setup

> **Verified on my server:** `unattended-upgrades` enabled, 0 updates pending, linger on, Tailscale
> connected. **Not configured:** a firewall (I did not check or set one up), and password logins for
> SSH are still allowed.

## 1. Update and install

```bash
sudo apt update && sudo apt full-upgrade -y
sudo apt install -y unattended-upgrades podman samba smbclient smartmontools rsync ffmpeg \
  intel-media-va-driver intel-gpu-tools
sudo dpkg-reconfigure -plow unattended-upgrades
```

| Package | Used for |
| --- | --- |
| `podman` | Runs the containers |
| `samba`, `smbclient` | Network shares, and a tool to test them |
| `smartmontools` | Disk health tests |
| `rsync` | Copying files and backups |
| `ffmpeg`, `intel-media-va-driver`, `intel-gpu-tools` | Video transcoding on an Intel GPU (skip if you have none) |

## 2. Let user services run at boot

```bash
sudo loginctl enable-linger <user>
loginctl show-user <user> | grep Linger     # should say Linger=yes
```

Without linger, rootless containers stop when you log out and do not start at boot.

## 3. SSH keys

From your own computer: `ssh-copy-id <user>@<server-ip>`. Optionally turn off passwords by creating
`/etc/ssh/sshd_config.d/10-keys-only.conf` containing `PasswordAuthentication no`, then
`sudo systemctl restart ssh`. Test a second login before closing your first session.

## 4. Remote access

Install Tailscale and run `sudo tailscale up`. See [Remote Access with Tailscale](Remote-Access-with-Tailscale).

## 5. Folders

```bash
mkdir -p ~/homeserver/{data/photos,data/nextcloud,media/{movies,tv,music,homevideos},shared} \
         ~/homeserver/appdata/{immich/postgres,immich/model-cache,nextcloud/postgres,nextcloud/html,grafana} \
         ~/homeserver/jellyfin/{config,cache} \
         ~/homelab/monitoring/{grafana,prometheus/data}
```

Next: [Podman and Quadlet](Podman-and-Quadlet).
