![What was tested](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-results.svg)

# 🗺️ Roadmap

![Roadmap progress](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/roadmap-progress.svg)


What is missing, honestly, in rough order of importance.

| | Item | Why |
| :-: | --- | --- |
| [x] | **Backup tooling: nightly, encrypted, restore-tested** | `scripts/setup-backup.sh`, `backup.sh`, `verify.sh` and `restore.sh`, with a dashboard section and a drift check. Built and tested on the VM; see [Backups](Backups). |
| [x] | **Full-server backup, rebuild and clone tooling** | Everything (media, `shared`, databases with roles, `/etc`) is backed up, and `restore-server.sh` rebuilt a VM from nothing but the backup and the password. See [Backups](Backups). |
| [ ] | **Fix SMART monitoring on the real server (needs sudo)** | The SSD became `sdb` after the reboot, so `smartd` failed and the exporter read the wrong disk. The repo now names disks by `/dev/disk/by-id/`; the corrected files are staged on the server, waiting for one sudo command from me. |
| [ ] | **Fix the cooling, then try the backup again** | The first backup shut the server down twice (a hardware thermal cut, 4 red flashes), so I removed it from my server for now. I chose not to cap the CPU; next is cleaning the vents and checking the fan and thermal paste. The tooling stays in the repo. See [Backups](Backups). |
| [ ] | **Run the backup on my real server** | The 1 TB USB drive is attached; the setup needs me at the keyboard. Expect about 200 GB and an hour or two for the first run. Why it matters: Nothing irreplaceable is on the server today (`Shared` and `homevideos` are copies of originals kept on another computer, and Immich and Nextcloud hold only trial data). That changes the day I start using them for real. The procedure is tested on a VM: see [Backups](Backups). |
| [ ] | **Test the AMD and NVIDIA paths** | The [Hardware Acceleration](Hardware-Acceleration) guide covers them from upstream documentation, but I have no such GPU on a Linux machine. Only Intel is verified. |
| [ ] | **Change the SSH password** | It is the same as Grafana's and appeared in session logs. |
| [ ] | **Alerts** (ntfy or Telegram) | SMART and container data is collected, and Prometheus now reports the real SMART exporter as up, but nothing tells me when something fails. |
| [ ] | **Decide about `EnableIPv6` in Jellyfin** | `localhost:8096` on the server itself fails; setting `EnableIPv6` to true fixes it (tested on a VM). Not changed on my server. See the [Network Audit](Network-Audit). |
| [ ] | **Test a real transcode from a Jellyfin client** | The GPU works inside the container (a hardware H.264 encode ran), but no client has asked for a transcode. |
| [ ] | **Test Jellyfin's weekly auto-update and its rollback** | The label is in the unit; the timer is not enabled and nothing has ever run it. |
| [ ] | **Test the real features** | I have not used Immich or Nextcloud for anything beyond the trial data, or played a video in Jellyfin as part of these tests. |
| [ ] | **UPS** with a clean shutdown | The VM survived a hard reset with no lost commits, but a virtual disk is not my consumer SSD. |
| [ ] | **Stop the test VM when idle** | Its Jellyfin answers LAN discovery, so apps may list two servers. |
| [ ] | **Container and endpoint monitoring** | The [Performance dashboard](Monitoring) lists it as not visible: no per-container CPU or memory, no check that Jellyfin, Immich and Nextcloud answer web requests. |
| [ ] | **Alerts for the new log counters** | Failed SSH logins, kernel trouble and restart loops are counted on the Logs dashboard, but nothing notifies you. |
| [ ] | **Traces (only if something can emit them)** | Nothing in this stack produces traces today. See [Monitoring](Monitoring). |
| [ ] | **The SMART exporter's once-a-minute warning** | `smartctl` exit status 4 on every read. Harmless so far, but noise in the Logs dashboard. |
| [ ] | **Check the CPU's cooling (now the top item)** | It reaches about 95 °C under moderate load. Dust, thermal paste or a BIOS fan setting are the suspects; cause unknown. The new throttling panels show whether it ever costs speed. |
| [ ] | **Watch two SSD counters** | 148 unexpected power losses and 33 cable (CRC) errors, both lifetime counts. Only a number that grows matters. |
| [x] | **SMART exporter pinned** | `v0.15.0` plus digest in git and installed on the real server and the VM (the version that was already running). Drift check clean on 4 December. |
| [x] | **Grafana data sources and dashboards as files** | Loaded from `monitoring/grafana/provisioning` on the real server and the VM; a rebuild needs no clicking. Only Node Exporter Full is still imported by hand. |
| [ ] | **Second disk**, data apart from the OS | Also makes a local backup easy. |
| [ ] | **SSH keys only** | Passwords are still accepted. |
| [ ] | **HTTPS** through Tailscale | The apps are plain HTTP on the LAN. |
| [ ] | **Nextcloud background jobs** via cron | Still on the default. |
| [x] | **A web console for the server (Cockpit)** | Live graphs, logs, services, storage and SMART health, updates, a terminal and my Podman containers, on port 9091 (Prometheus has 9090). Installed with the port set first, open to my LAN and Tailscale only, signs out after 15 idle minutes. Running; the drift check watches its port. See [Monitoring](Monitoring). |
| [x] | **A desktop in the browser (Webtop)** | An XFCE desktop in a rootless container on port 3010, optional and off by default, behind a password, capped at 2 cores and 2 GB, fixed at 1600x900. Running on my server. See [Monitoring](Monitoring). |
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
