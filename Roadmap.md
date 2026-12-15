![What was tested](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-results.svg)

# 🗺️ Roadmap

![Roadmap progress](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/roadmap-progress.svg)

**Server items re-checked on 8 December 2026; the guided-setup items on 13 December 2026; the AI items on 15 December 2026.** What is missing, honestly, in rough order of importance, then what is finished. A row stays open until it
has been run; "built" is not "tested". Lines that depend on something only I can check (like changing a password) say when they were last confirmed.

## ⬜ Still open

| | Item | Why |
| :-: | --- | --- |
| [ ] | **AI: run Open WebUI and OpenCode at the same time** | Both AI modules are built and one inference ran on the gaming rig. A real Open WebUI conversation and an OpenCode session together, and the memory they use at a 32k context, have not been verified. See [Local AI](Local-AI). |
| [ ] | **AI: the Homelab Copilot's read-only tools** | MCP OBSERVE tools (#58), structured diagnostics (#59), operation-bound approvals (#60) and an audit record (#63) are the next AI platform steps. |
| [ ] | **Social preview image** | `docs/social-preview.png` exists; it has to be uploaded by hand in the repository's Settings, Social preview. |
| [ ] | **A new release** (for example v2.3) | The one-line installer installs the latest release; the fixes made after v2.2 reach new users only when one is published. |
| [ ] | **Tailscale sign-out** | Install and phone sign-in are verified on a real machine; `dominara remove remote` and deleting the machine in the admin console are not. |
| [ ] | **Reboot recovery of a wizard-built server** | Not yet tried on the real machine. |
| [ ] | **A first-time user trial** | Someone who has never used a terminal follows only the README. |
| [ ] | **Open design questions** | Whether Cockpit needs all three plugins, whether `--no-install-recommends` is safe (untested), and rewording the remaining on-screen "Home Server" prose. |
| [ ] | **Fix the cooling, then try the backup again** | The first backup shut the server down twice (a hardware thermal cut, 4 red flashes), so I removed it from my server. I chose not to cap the CPU. The transcode heat is now handled (next row), but the box still peaks near **90 °C for a few seconds at every boot** (13 containers starting at once, turbo on) and I have not yet cleaned the vents or checked the fan and thermal paste. The tooling stays in the repo. See [Backups](Backups). |
| [ ] | **Check the CPU's cooling (now the top item)** | One GPU transcode took it to 94 to 100 °C while the CPU was only about 40% busy; idle is 52 to 57 °C and heavy CPU work stayed in the 60s. Turning on Intel low-power encoding (HuC) brought the same stream to about 86 °C, and playing through Kodi (decode only) stays at 66 to 69 °C. Dust and thermal paste are still worth checking. See [Hardware Acceleration](Hardware-Acceleration). |
| [ ] | **Run the backup on my real server** | The 1 TB USB drive is attached; the setup needs me at the keyboard. Expect about **270 GB** (the server holds 268 GB today) and a few hours for the first run. Why it matters: `Shared` and the movies and TV are copies of originals kept elsewhere, but **Immich's photos (about 5 GB) may not be**, and Nextcloud holds nothing yet. That changes the day I rely on them. The procedure is tested on a VM: see [Backups](Backups). |
| [ ] | **Test AMD graphics (and Intel Arc, ARM)** | NVIDIA and an AMD processor were verified on 13 December 2026 (see [Hardware Compatibility](Hardware-Compatibility)); there is no AMD graphics card to try. A real client transcode on any GPU is also still open. |
| [ ] | **Change the SSH password** | It is the same as Grafana's and appeared in session logs. Still open when last checked on 4 December; not re-checked since. |
| [ ] | **Alerts** (ntfy or Telegram) | SMART and container data is collected, and Prometheus now reports the real SMART exporter as up, but nothing tells me when something fails. |
| [ ] | **Decide about `EnableIPv6` in Jellyfin** | `localhost:8096` on the server itself fails; setting `EnableIPv6` to true fixes it (tested on a VM). Not changed on my server. See the [Network Audit](Network-Audit). |
| [ ] | **Test Jellyfin's weekly auto-update and its rollback** | The label is in the unit; the timer is not enabled and nothing has ever run it. |
| [ ] | **Test the real features** | Jellyfin has now played from an Xbox and from Kodi. I have **not verified** an Immich phone backup end to end, a restore from its nightly dumps, or Nextcloud sync (Nextcloud holds no files yet). |
| [ ] | **UPS** with a clean shutdown | The VM survived a hard reset with no lost commits, but a virtual disk is not my consumer SSD. |
| [ ] | **Stop the test VM when idle** | Its Jellyfin answers LAN discovery, so apps (and Kodi's server list) may list two servers while it runs. It was off on 8 December. |
| [ ] | **Container and endpoint monitoring** | The [Performance dashboard](Monitoring) lists it as not visible: no per-container CPU or memory, no check that Jellyfin, Immich and Nextcloud answer web requests. |
| [ ] | **Alerts for the new log counters** | Failed SSH logins, kernel trouble and restart loops are counted on the Logs dashboard, but nothing notifies you. |
| [ ] | **Traces (only if something can emit them)** | Nothing in this stack produces traces today. See [Monitoring](Monitoring). |
| [ ] | **The SMART exporter's once-a-minute warning** | `smartctl` exit status 4 on every read. Harmless so far, but noise in the Logs dashboard. |
| [ ] | **Watch two SSD counters** | On 8 December: **159 unexpected power losses** (148 on 4 December: it grew by 11, which includes the earlier thermal cuts and hard resets) and **33 cable (CRC) errors** (unchanged), with about 85% of the drive's life left. Only a number that keeps growing matters. |
| [ ] | **Second disk**, data apart from the OS | Also makes a local backup easy. |
| [ ] | **SSH keys only** | Passwords are still accepted (the server has two keys authorised and no `PasswordAuthentication` line, checked 8 December). |
| [ ] | **HTTPS** through Tailscale | The apps are plain HTTP on the LAN. |
| [ ] | **Nextcloud background jobs** via cron | Still on the default. |
| [ ] | **Kodi: test 4K, HEVC and HDR on a real TV** | The chip advertises HEVC Main10 and VP9 decode, but nothing but 1080p H.264 has been played. The 4K TV will also show whether the quiet sound was only this monitor's small speakers. See [Kodi TV box](Kodi-TV-Box). |
| [ ] | **Kodi: a real USB remote** | Only a virtual remote was tested. Once one is bought: `evtest` every button, adjust the keymap if a key is ignored, check air-mouse mode and that the receiver reconnects after a reboot with no pairing. |
| [ ] | **Kodi: does the TV's own remote work (HDMI-CEC)?** | It needs CEC on the cable path, which many DisplayPort-to-HDMI adapters lack. Test: `ls /dev/cec*` with the TV connected and its CEC feature on. A USB CEC adapter is the fallback. |
| [ ] | **Kodi: other devices streaming while Kodi plays** | Server plus TV together was run, but not a second stream at the same time. Kodi decodes on the graphics chip, so it should be fine; not measured. |
| [ ] | **Kodi: add its files to the drift check** | `drift.sh` does not cover the root-level Kodi service, launcher and sudoers rule. |
| [ ] | **Kodi: does HDMI audio survive a replug?** | The monitor's output had to be chosen once; whether Kodi keeps it across unplugging and replugging a screen has not been checked. |

## ✅ Done

| | Item | Why |
| :-: | --- | --- |
| [x] | **AI Server and AI Client modules** | `ai-server` serves Ollama on the LAN with a 32k context and two slots; `ai-client` adds Open WebUI; the model import is reviewed and checksum-checked, and NVIDIA access is opt-in. Local inference was verified once on the gaming rig. See [Local AI](Local-AI). |
| [x] | **SMART monitoring fixed on the real server** | The repo names the disk by its permanent `/dev/disk/by-id/` name, and that is what is installed. Checked 8 December: `smartd` active, the exporter reports the drive as passing at 43 to 46 °C, and Prometheus shows the SMART target up. |
| [x] | **A real transcode from a Jellyfin client** | The Xbox app asked for HEVC 10-bit to H.264 on 4 December: it ran on the Intel graphics (that is what heated the chip), and Intel's low-power encoding (HuC) brought it from 96 to 100 °C to about 86 °C. See [Hardware Acceleration](Hardware-Acceleration). |
| [x] | **A bad Ethernet cable found and fixed** | Server lag and Jellyfin buffering were a link negotiated at 100 Mb/s with about 19% packet loss; a new cable gave 1000 Mb/s and no loss. Now in [Troubleshooting](Troubleshooting) and the [Glossary](Glossary). |
| [x] | **Kodi TV box: server mode and travel mode** | Plug a TV or monitor into the real server and it comes up in Kodi, playing the Jellyfin library with hardware decoding; unplug it and it is the home server again; with HDMI only and no network it is a set-top box. Built and tested on a VM, then tested step by step on the real mini PC; merged on 8 December. See [Kodi TV box](Kodi-TV-Box). |
| [x] | **The boot's wait for a network capped at 15 s** | With no cable, boot waited 2 minutes (Jellyfin at 128 s, Kodi the same). Now 22 s, and a normal boot is unchanged. See [Extras](Extras) and the [deploy log](Real-Server-Deploy-Log). |
| [x] | **A fourth clean install, on 7 December** | A fresh VM followed the README unchanged: half-disk fixed with `lvextend`, 13 containers (11 healthy) from `scripts/bootstrap.sh`, five Samba shares, Cockpit and its offline-updates fix. See the [report](Clean-Install-Test-Report). |
| [x] | **`main` only changes through pull requests** | Branch protection is on (force-pushes and deletion blocked, enforced for admins). The Kodi work went in as three reviewed pull requests. |
| [x] | **Backup tooling: nightly, encrypted, restore-tested** | `scripts/setup-backup.sh`, `backup.sh`, `verify.sh` and `restore.sh`, with a dashboard section and a drift check. Built and tested on the VM; see [Backups](Backups). |
| [x] | **Full-server backup, rebuild and clone tooling** | Everything (media, `shared`, databases with roles, `/etc`) is backed up, and `restore-server.sh` rebuilt a VM from nothing but the backup and the password. See [Backups](Backups). |
| [x] | **SMART exporter pinned** | `v0.15.0` plus digest in git and installed on the real server and the VM (the version that was already running). Drift check clean on 4 December. |
| [x] | **Grafana data sources and dashboards as files** | Loaded from `monitoring/grafana/provisioning` on the real server and the VM; a rebuild needs no clicking. Only Node Exporter Full is still imported by hand. |
| [x] | **A web console for the server (Cockpit)** | Live graphs, logs, services, storage and SMART health, updates, a terminal and my Podman containers, on port 9091 (Prometheus has 9090). Installed with the port set first, open to my LAN and Tailscale only, signs out after 15 idle minutes. Running; the drift check watches its port. See [Monitoring](Monitoring). |
| [x] | **Clean install of everything from 4 December, on the VM** | Rebuilt from empty folders with `deploy.sh`: secrets created, 13 containers up, Grafana loaded from files, no drift. See the [report](Clean-Install-Test-Report). Found and fixed one Grafana start-up bug. |
| [x] | **Fresh-agent clean-install test** | An agent with only the README and `AGENTS.md` built a second fresh VM. Three criteria were partial and sixteen findings came out; all fixed. See the [report](Clean-Install-Test-Report). |
| [x] | **Intel GPU metrics** | A no-root script feeds node-exporter. Verified on the real server: about 0% busy at idle, 99.7% during a hardware encode. See [Monitoring](Monitoring). |
| [x] | **Secrets: asked for, or generated and shown once** | `scripts/setup-secrets.sh`, also offered by `deploy.sh --apply` when the password files are missing. Never overwrites, refuses half-finished sets, keeps passwords out of logs when no person is present. See [Podman and Quadlet](Podman-and-Quadlet). |
| [x] | **Logs: Loki, Alloy and a Logs dashboard** | Every container's output plus ssh, kernel and systemd, searchable for 30 days at about 160 MB of memory in total. Its first hour found three sources of noise or errors, all fixed. See [Monitoring](Monitoring). |
| [x] | **Healthcheck noise removed** | The node-exporter healthcheck (30,000 log lines an hour), duplicate filesystem series, and the Postgres `role "root"` FATAL every 30 s. |
| [x] | **CPU thermal-throttle counters** | Exported by the same script, with temperature colours matched to the chip's limits (high 94 °C, critical 100 °C) and three throttling panels. Confirmed under a 2-minute all-core load: 1,479 events counted. |
| [x] | **One unified Performance dashboard** | Task-Manager-style page with 51 panels, every query checked against live data. The GPU and SSD dashboards were retired; Node Exporter Full stays for deep dives. |
| [x] | **Second-run fixes deployed to my server** | Machine-learning timeout 900 s, Jellyfin address with `:8096`, node-exporter textfile mount. See the [deploy log](Real-Server-Deploy-Log). |
| [x] | **Delete the 511 MB safety copy** | Done 3 December, with `podman unshare rm` because container-owned files can't be removed by a normal user. |
| [x] | **Half-disk installer layout documented** | The installer left half the disk unallocated on two fresh installs. The installer fix, the tested `lvextend` fallback and a `sudo vgs` check are in the README, `AGENTS.md` and [Installing Ubuntu Server](Installing-Ubuntu-Server). |
| [x] | **Hardware acceleration guide** | Intel, AMD, NVIDIA, ARM and no-GPU options, per-vendor drop-ins and an easily-missed list. See [Hardware Acceleration](Hardware-Acceleration). |
| [x] | **A check after every README step** | Each step ends with what you should see, taken from outputs I observed. |
| [x] | **Apply the tested units to my real server** | Done 3 December 2026: healthchecks, `RestartSec`, pins, drop-in, new networks. See the [deploy log](Real-Server-Deploy-Log). |
| [x] | **Host-network audit and fixes** | Grafana and Jellyfin left the host network; Prometheus and node-exporter stay, with a reason in each unit. See the [Network Audit](Network-Audit). |
| [x] | **Rebuild from a clean install** | Done on a VM: seven problems found and fixed. See the [report](Clean-Install-Test-Report). |
| [x] | **Crash and power-loss recovery** | Hard reset mid-write: no acknowledged commit lost, automatic recovery, 11 of 11 healthy in 166 s (on a VM). |
| [x] | **Rollback rehearsed** | 33 s back, 32 s forward. |
| [x] | **A drift check that works** | `drift.sh` reports differences, masks secrets and exits non-zero (after I fixed it twice). |
| [x] | **Drift check covers more than the units** | Hand-copied files, running images and pending restarts, secret files, the root-level SMART unit and the Grafana dashboards. See [Updating and Rollback](Updating-and-Rollback). |
| [x] | Services running: Jellyfin, Immich, Nextcloud, Samba | Verified up on the real server on 3 December. |
| [x] | Repo with units, scripts, runbook and agent guide | Public on GitHub. |
