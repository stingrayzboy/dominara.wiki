![What was tested](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-results.svg)

# 🗺️ Roadmap

![Roadmap progress](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/roadmap-progress.svg)


What is missing, honestly, in rough order of importance.

| | Item | Why |
| :-: | --- | --- |
| [ ] | **A backup of anything that matters** | Nothing irreplaceable is on the server today (`Shared` and `homevideos` are copies of originals kept on another computer, and Immich and Nextcloud hold only trial data). That changes the day I start using them for real. The procedure is tested on a VM: see [Backups](Backups). |
| [ ] | **Fresh-agent clean-install test (in progress)** | A second clean VM install, followed literally by an agent that has only the README and `AGENTS.md`, to prove the published instructions work from scratch. Results will be added to the [report](Clean-Install-Test-Report). |
| [ ] | **Test the AMD and NVIDIA paths** | The [Hardware Acceleration](Hardware-Acceleration) guide covers them from upstream documentation, but I have no such GPU on a Linux machine. Only Intel is verified. |
| [ ] | **Change the SSH password** | It is the same as Grafana's and appeared in session logs. |
| [ ] | **Alerts** (ntfy or Telegram) | SMART and container data is collected, and Prometheus now reports the real SMART exporter as up, but nothing tells me when something fails. |
| [ ] | **Decide about `EnableIPv6` in Jellyfin** | `localhost:8096` on the server itself fails; setting `EnableIPv6` to true fixes it (tested on a VM). Not changed on my server. See the [Network Audit](Network-Audit). |
| [ ] | **Test a real transcode from a Jellyfin client** | The GPU works inside the container (a hardware H.264 encode ran), but no client has asked for a transcode. |
| [ ] | **Test Jellyfin's weekly auto-update and its rollback** | The label is in the unit; the timer is not enabled and nothing has ever run it. |
| [ ] | **Test the real features** | I have not used Immich or Nextcloud for anything beyond the trial data, or played a video in Jellyfin as part of these tests. |
| [ ] | **UPS** with a clean shutdown | The VM survived a hard reset with no lost commits, but a virtual disk is not my consumer SSD. |
| [ ] | **Delete the 511 MB safety copy** | `~/homeserver/predeploy-<time>`, once I'm happy with the deploy. |
| [ ] | **Stop the test VM when idle** | Its Jellyfin answers LAN discovery, so apps may list two servers. |
| [ ] | **Second disk**, data apart from the OS | Also makes a local backup easy. |
| [ ] | **SSH keys only** | Passwords are still accepted. |
| [ ] | **Pin the SMART exporter** | It runs on `:latest`. |
| [ ] | **Grafana dashboards as files** | They live in a database, not in git. |
| [ ] | **HTTPS** through Tailscale | The apps are plain HTTP on the LAN. |
| [ ] | **Nextcloud background jobs** via cron | Still on the default. |
| [x] | **Half-disk installer layout documented** | The installer left half the disk unallocated on two fresh installs. The installer fix, the tested `lvextend` fallback and a `sudo vgs` check are in the README, `AGENTS.md` and [Installing Ubuntu Server](Installing-Ubuntu-Server). |
| [x] | **Hardware acceleration guide** | Intel, AMD, NVIDIA, ARM and no-GPU options, per-vendor drop-ins and an easily-missed list. See [Hardware Acceleration](Hardware-Acceleration). |
| [x] | **A check after every README step** | Each step ends with what you should see, taken from outputs I observed. |
| [x] | **Apply the tested units to my real server** | Done 3 December 2026: healthchecks, `RestartSec`, pins, drop-in, new networks. See the [deploy log](Real-Server-Deploy-Log). |
| [x] | **Host-network audit and fixes** | Grafana and Jellyfin left the host network; Prometheus and node-exporter stay, with a reason in each unit. See the [Network Audit](Network-Audit). |
| [x] | **Rebuild from a clean install** | Done on a VM: seven problems found and fixed. See the [report](Clean-Install-Test-Report). |
| [x] | **Crash and power-loss recovery** | Hard reset mid-write: no acknowledged commit lost, automatic recovery, 11 of 11 healthy in 166 s (on a VM). |
| [x] | **Rollback rehearsed** | 33 s back, 32 s forward. |
| [x] | **A drift check that works** | `drift.sh` reports differences, masks secrets and exits non-zero (after I fixed it twice). |
| [x] | Services running: Jellyfin, Immich, Nextcloud, Samba | Verified up on the real server on 3 December. |
| [x] | Repo with units, scripts, runbook and agent guide | Public on GitHub. |
