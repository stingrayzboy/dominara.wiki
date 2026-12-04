![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-operate.svg)

# 🩺 Troubleshooting

Start with these, in order:

```bash
podman ps -a --format '{{.Names}}\t{{.Status}}'
journalctl --user -u <name> -n 100 --no-pager
podman logs --tail 100 <name>
```

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| 🔁 Nothing starts after a reboot | Linger is off | `sudo loginctl enable-linger <user>`; check `loginctl show-user <user> \| grep Linger` |
| 📸 Immich or Nextcloud can't reach its database | Passwords differ between the two env files | Make them match, then restart the app |
| ☁️ Nextcloud shows "untrusted domain" | Address missing from `NEXTCLOUD_TRUSTED_DOMAINS` | Nextcloud reads its address list only on first install: `podman exec -u www-data nextcloud php occ config:system:set trusted_domains 3 --value=<address>` (next free number; list with `config:system:get trusted_domains`) |
| 🎬 Jellyfin container won't start | `/dev/dri/renderD128` doesn't exist | `ls /dev/dri`; remove the `AddDevice=` line if you have no Intel GPU |
| 🧩 A container is `unhealthy` | The app is slow to start or crashed | Read its logs; check `HealthStartPeriod` |
| 🧩 `systemctl --user` says "failed to connect to bus" | You used `sudo`, or a plain `su` | Log in as the user over SSH |
| 🧩 A Quadlet change has no effect | You forgot the reload | `systemctl --user daemon-reload`, then restart the unit |
| 🎬 Jellyfin won't start right after you added a GPU drop-in | The device isn't there (`ls /dev/dri` has no `renderD128`), or both GPU files were copied | Remove `20-gpu.conf`, or fix the driver; see [Hardware Acceleration](Hardware-Acceleration) |
| 🎬 GPU configured but the CPU is busy during playback | Hardware transcoding is off in Jellyfin, or the transcode log says `libx264` | Dashboard, Playback, Transcoding; prove it with the encode test |
| 📈 Prometheus crashes: `Unable to create mmap-ed active query log` | Its data folder belongs to "container root", but it runs as user 65534 | `podman unshare chown -R 65534:65534 ~/homelab/monitoring/prometheus/data` (Grafana: `472:0`) |
| 🧩 A unit stays `failed` after crashing a few times: `Start request repeated too quickly` | `Restart=always` with no `RestartSec`: it hit the start limit | Add `RestartSec=5`, then `systemctl --user reset-failed <unit>` |
| 🧩 A container is `unhealthy` but works, and the check says `Unterminated quoted string` | Nested quotes in `HealthCmd` mangled by Quadlet | Use a command with no quoting, or a script from the image |
| 📸 Immich has no smart search or face recognition | `immich-machine-learning` was never started | `systemctl --user start immich-machine-learning` |
| 🎬 Jellyfin won't start: `--group-add keep-groups ... not allowed with any other --group-add` | The line is in both the unit and a drop-in. Drop-ins add to list settings | Keep it in only one place |
| 📁 restic warns `at least one source file could not be read`, or `du` shows 4 KB for a folder you know is full | Files owned by containers are unreadable to your user | Run under `podman unshare` |
| 📁 Samba refuses your password | No Samba password set | `sudo smbpasswd -a <user>` (it is separate from your login) |
| 🌍 Can't reach the server away from home | Tailscale is down on one side | `tailscale status` on both |
| 📈 Disk full | Prometheus data, Immich thumbnails or media | `du -xh --max-depth=2 ~ \| sort -rh \| head` |

If you are asking an AI agent for help, tell it to read [Using AI Agents](Using-AI-Agents) first.
