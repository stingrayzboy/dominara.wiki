![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-operate.svg)

# 🩺 Troubleshooting

Start with these, in order:

```bash
podman ps -a --format '{{.Names}}\t{{.Status}}'
journalctl --user -u <name> -n 100 --no-pager
podman logs --tail 100 <name>
```

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `bootstrap.sh` stops at "0/6 Storage" with ✘ lines | `scripts/preflight.sh` found storage that is not fully available | Each ✘ line prints its fix. Most common: `sudo lvextend -r -l +100%FREE /dev/ubuntu-vg/ubuntu-lv`. Run `scripts/preflight.sh` again until it says "Storage is fully available". Details: [Installing Ubuntu Server](Installing-Ubuntu-Server#-the-mandatory-storage-check-scriptspreflightsh) |
| Preflight says a drive "is in /etc/fstab but NOT mounted" | The drive is unplugged, unpowered or failing (drive letters also swap) | Check cable and power, `lsblk -f`, then `sudo mount <folder>`. Never carry on: the services would write into an empty folder on the system disk |
| Preflight says "mounted READ-ONLY" | The kernel remounted a disk with errors read-only | `dmesg \| tail -30`, then reboot or repair the disk |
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
| 🐌 Everything lags, Jellyfin buffers, Grafana is slow, `ping` shows lost packets | A bad Ethernet cable or port: the link negotiated 100 Mb/s instead of 1000 and dropped packets | `cat /sys/class/net/eno1/speed` (should say 1000) and `ping -c 100 <server-ip>` from another machine. Replug or replace the cable; mine went from 100 Mb/s with about 19% loss to 1000 Mb/s with none |
| 🔥 The CPU runs very hot while someone watches a film | A **hardware transcode** heats the chip without showing in CPU%. One Xbox transcode took mine to 94 to 100 °C | Make the client direct-play (or lower its bitrate), and turn on Intel low-power encoding (HuC). See [Hardware Acceleration](Hardware-Acceleration) |
| 🔥 A brief 90 °C a minute after power-on | The start-up burst: 13 containers starting at once with turbo on | Normal here (it settles to about 69 °C in two minutes). Only a number that stays high matters |
| 🕑 Boot takes 2 minutes longer when there is no network cable | `systemd-networkd-wait-online` waits for a network that is not there | The [boot-wait fix in Extras](Extras) |
| 🖥️ Cockpit's Updates page says "Cannot refresh cache whilst offline" | Cockpit asks NetworkManager, which does not manage the wired port on Ubuntu Server | The fake-connection fix in [Extras](Extras) (cosmetic; updates still work) |

## 🧭 The guided setup and the `dominara` command

| Symptom | Cause | What to do |
| --- | --- | --- |
| Setup stops at the storage screen, saying space is missing | The installer left about half the disk unused | Say yes when it offers the one documented `lvextend` command, or run `scripts/preflight.sh` to see what it found |
| `dominara: command not found` right after installing | The shell started before the command was put on your PATH | The setup restarts your shell for you at the end; otherwise open a new session, or run `~/homeserver-config/scripts/dominara` |
| A removal ends with a **LEFT** line | Something could not be undone (for example a user account with a running process) | The line says why and prints a "By hand:" command; run it, then `dominara status` |
| "A restart is needed" at the end | Ubuntu has installed an update that needs a reboot | `sudo reboot` when it suits you; `dominara repair` afterwards starts anything that is installed but not running |
| You need the database of Immich or Nextcloud | Their passwords are generated; you never typed them | `dominara db immich shell` (or `nextcloud`), `dump`, or `reset-password` |
| A service is installed but not running | It did not start after a reboot or a failed step | `dominara repair`, then `dominara status` |
| Not sure what is left to do | | `dominara next` (also saved in `~/SERVER-NEXT-STEPS.txt`) |

## 📺 Kodi TV box

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| 😵 The screen goes **dim and flickers** right after starting Kodi | The X server started while a console was the active screen, was handed the graphics card "paused", fell back to a generic driver and crashed in a loop | Fixed in `run-kodi` (it switches to screen 7 first). If you see it, `git pull` and re-run `scripts/setup-kodi.sh`; stop the loop with `sudo systemctl stop kodi-appliance` |
| ⚫ The monitor says **no signal** after you plug it in | The monitor went to standby when it lost the signal | Press the monitor's own power button. The box is already sending the picture |
| ⚫ Nothing on the screen and `systemctl status kodi-appliance` says active | No screen was detected, so Kodi is waiting (this is normal when headless) | Plug a screen in. `journalctl -t run-kodi` shows "no screen connected; waiting for one" |
| 🔇 Kodi plays but **no sound** | Kodi starts on a device that is not the HDMI output | Settings, System, Audio: pick the monitor's **HDMI** output, channels **2.0** for a stereo screen |
| 🔈 Sound is **very quiet**, dialogue missing | 5.1 was chosen for a stereo-only screen: the centre channel (dialogue) goes nowhere | Set channels to 2.0. Small monitor speakers can still be quiet over HDMI; check on a TV and avoid large amplification |
| 🔑 You cannot get a terminal and there is no other device | Kodi is full screen | Plug in a keyboard and press **Ctrl+Alt+T** for a login prompt; **Ctrl+Alt+F7** (or `sudo chvt 7`) returns to Kodi |
| 🆕 A new film does not show up in Kodi | Kodi has its own copy of the library, synced from Jellyfin | Restart Kodi (`sudo systemctl restart kodi-appliance`) to re-sync |
| 🧩 Kodi does not appear **but Jellyfin works** | The service failed ten times in five minutes and gave up | `systemctl status kodi-appliance`, then `sudo systemctl reset-failed kodi-appliance && sudo systemctl start kodi-appliance` |

More on each, with timings: [Kodi TV box](Kodi-TV-Box).

If you are asking an AI agent for help, tell it to read [Using AI Agents](Using-AI-Agents) first.
