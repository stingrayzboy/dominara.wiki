![What was tested](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-results.svg)

# 🚢 Real-Server Deploy Log (3 December 2026)

> [!NOTE]
> **Historic page.** This is a dated record from 3 to 8 December 2026, before the guided `dominara` setup and the rename from "Home Server". Commands and names are kept as they were; for today's way of doing things see [Managing your server](Managing-Your-Server).

> [!NOTE]
> **In one line:** it went through with about 25 s of Jellyfin downtime and no data touched, and I made four mistakes on the way, listed below with how each was caught.


> [!NOTE]
> What happened when the changes from the [clean-install test](Clean-Install-Test-Report) and the [network audit](Network-Audit)
> went onto my real server, in order, including the mistakes. Everything here was run on the real machine unless it says "VM".

## 🧐 Before touching anything

- **Data check.** Immich holds 159 assets from a trial import (no albums), Nextcloud holds the default welcome files. My real archive
  (`Shared`, 79 GB, and `homevideos`, 22 GB) is a copy of originals kept on another computer. So **no snapshot was needed**, and the
  blast radius of the deploy was only the configuration of Jellyfin and Grafana (about 0.5 GB).
- **Dry run.** `deploy.sh` and `drift.sh` against the real server showed 13 files to change, and two things the deploy would otherwise
  break: Jellyfin's GPU device, `keep-groups` and public address lived in the old unit, and Grafana's password was in the old unit.
- **Preflight.** 11 containers running, nobody connected to Jellyfin, 210 GB free.

## 🛠️ What was done

| Step | What | Result |
| :-: | --- | --- |
| 1 | Created the Jellyfin drop-in from the old unit's own lines (GPU, `keep-groups`, address) | Generator accepted all 13 units: GPU once, `keep-groups` once, both ports published |
| 2 | Created `grafana.env` (mode 600) from the old unit's password, server-side, never printed | Login worked with the migrated value |
| 3 | Stopped Jellyfin and Grafana and copied their config (511 MB) to `~/homeserver/predeploy-<time>` | File counts matched exactly (1191 and 547) |
| 4 | `deploy.sh --apply`: back up the units, pre-pull images, restart changed units in one command | All 11 restarted in 32 s, 52 s wall time |
| 5 | Repointed Grafana's data source to `http://host.containers.internal:9090`, keeping its uid | OK. 2 dashboards still listed, all 3 targets up |
| 6 | Verified everything | See below |

## ⏱️ Measured outages (polled from another computer about every 0.5 s)

![How long each service was down during the real deploy](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/outages.svg)


| Service | Estimated downtime |
| --- | --- |
| Jellyfin | about 25 s (includes the deliberate stop for the safety copy) |
| Grafana | about 23 s (same reason) |
| Immich | about 7 s |
| Nextcloud | about 2 s |
| Prometheus | under 1 s |

## ✅ What was verified afterwards

- 11 of 11 containers healthy, no failed units, the root-level SMART exporter active.
- Jellyfin, Immich, Nextcloud, Grafana and Prometheus all answer from another computer.
- Jellyfin and Grafana no longer use the host network; Prometheus and node-exporter still do, by design.
- **GPU:** `renderD128` is inside the Jellyfin container, `vainfo` lists the Intel iHD driver, and a real **hardware H.264 encode** ran at about 21x real time.
  A transcode started from a Jellyfin client was **not** tested.
- **Discovery:** a direct UDP 7359 request returns the server (`homeserver`).
- **Data:** file counts before and after were identical: `Shared` 4,336, `homevideos` 5, Immich library 159.
- **SMART:** Prometheus reports the real `smartctl` target as up. The VM could not test that.
- **Drift:** `drift.sh` reports no difference between the server and git.

## 🙈 What went wrong, and what I got wrong

1. **A password was printed.** The drift diff showed the Grafana password line from the old unit. It stayed in the session log. `drift.sh` now masks secret values
   (and I tested it, see 5).
2. **The discovery check was answered by the wrong machine.** A LAN broadcast reaches every Jellyfin; my test VM replied first. Re-tested by sending to the server's own address.
3. **`localhost:8096` stopped working on the server itself** (the LAN address and `127.0.0.1` work). `localhost` tries IPv6 first, pasta forwards it, and Jellyfin
   (IPv6 off) resets it. **My first fix, pinning the port to `0.0.0.0:`, did nothing:** Podman 5.7 still listens on IPv6. I claimed it would work without testing,
   then had to redeploy twice (30 to 40 s of extra Jellyfin downtime each) to put the correct, honest unit back. The tested workaround is `EnableIPv6=true` in
   Jellyfin's network settings; **I did not change that on your server.**
4. **Grafana's health check stayed red for a few seconds** after the data source update (cached settings), then went green on its own.
5. **`drift.sh` briefly said "no drift" when there was drift**, after my change to mask secrets. A planted difference on the VM exposed it; fixed and re-tested
   (reports the difference, masks the value, exits non-zero).

## ⏪ Rollback, if it is ever needed

The units are backed up at `~/.config/containers/systemd.bak-<time>` (the first one made today is the original state). On the VM, restoring took 33 s:

```bash
rsync -a --delete --exclude='*.d' ~/.config/containers/systemd.bak-<time>/ ~/.config/containers/systemd/
systemctl --user daemon-reload && systemctl --user restart <the units>
```

Note that an old Grafana unit expects the host network, so the data source would need pointing back to `localhost:9090` too.
The 511 MB copy of Jellyfin's and Grafana's config in `~/homeserver/predeploy-<time>` was deleted later the same day (see below).

## 🔁 Later the same day: three small deploys

After the second clean-install run, three more changes went to the real server with `deploy.sh --apply` (each saves the old units first):

| Change | Effect | Result |
| --- | --- | --- |
| Machine-learning start timeout 300 s to 900 s | Only that unit restarted (about 1 s) | Healthy |
| Jellyfin address drop-in now `http://192.168.1.111:8096` | Jellyfin restarted. LAN discovery returned the address with the port | Healthy |
| node-exporter mounts a `textfile` folder, plus a 15-second GPU-metrics timer installed first | node-exporter, Prometheus and Grafana restarted together because of `Requires=` (a few seconds of monitoring only) | Healthy. Under a hardware encode the GPU read 99.7% busy |

I deleted the 511 MB `predeploy-<time>` copy. A plain `rm` failed on container-owned files, so it needed `podman unshare rm -rf`. A key-based SSH login
replaced password logins for this work. The SMART exporter's `RestartSec=5` is a root-level change that needs sudo, so it was left for the owner to apply; a later drift check found it in place.

## 🔁 4 December: Grafana from files

| What changed | What restarted | Checked |
| --- | --- | --- |
| `grafana.container` mounts `~/homelab/monitoring/grafana-provisioning`; the two data sources and the Performance and Logs dashboards now load from files | Grafana only (about 45 s to healthy) | Both data sources and both dashboards report `provisioned`; a query through Grafana reaches Prometheus and Loki; Performance and Node Exporter Full screenshots draw live data; drift check clean except the SMART unit |

Before it, I copied `grafana.db` aside (`grafana.db.bak-20261204`) as the way back. This server's hand-made sources were named `prometheus` and `loki`, so the provisioning file also deletes those lowercase names. I first recreated exactly that state on the test VM and confirmed Grafana started. The hand-imported Node Exporter Full dashboard uses a data-source variable, so recreating the data sources did not break it.
The SMART exporter's image pin is a root-level change, so it was staged in the home folder for the owner to install with sudo.

## 🖱️ Tried and removed: a desktop in the browser (Webtop)

I tried a full Linux desktop (XFCE) in a container, reachable in the browser with mouse and keyboard, and **removed it the same day: I had no use for it.** What I learned:
- It is a **separate, sandboxed account** (`abc`, the image's built-in user), not my server login, so it could only see the two folders I mounted, and my real shell was an `ssh` away in its own terminal. That is the opposite of what "a desktop for my server" suggests, and it cannot be renamed: 14 of the image's start-up scripts name `abc`.
- By default it sizes itself to the browser at full pixel count (**2944x1600** on a Retina Mac): tiny text and a lot for the server to encode on its CPU, on a machine that has tripped its thermal protection twice. Fixing that meant a fixed 1600x900 screen, set with `SELKIES_*` variables.
- **Cockpit already covers what I actually need** from a browser: graphs, logs, services, storage health, updates, a terminal and my containers.

**Three bugs it exposed in my own tooling, all fixed and worth keeping:**
1. `deploy.sh` used one variable name (`units`) for the staging folder and for the restart list. The second use emptied the first, the image lookup failed, and the script stopped after copying the unit but before pulling the image or starting the service.
2. A unit whose mounted host folder does not exist will not start (`statfs ...: no such file or directory`). `deploy.sh` now creates every host folder a changed unit mounts.
3. `Environment=TITLE=Home Server` was split at the space into two settings. Podman's unit generator showed it in a read-only dry run before anything was deployed. Values with spaces need quotes.

The reusable part stayed: optional services can live in `optional/` and deploy only if named in a local `optional/enabled` file. There are none today.

## 🔁 4 December: cooling, with Intel's low-power encoder

A single Xbox transcode (HEVC 10-bit to H.264) took the chip to 94 to 100 °C at only about 40% CPU, because a hardware transcode heats the graphics part without showing in CPU %. Loading Intel's HuC firmware (`i915.enable_guc=2`, one reboot) and using `-low_power 1` brought the same stream to about 86 °C. I chose not to cap the CPU. See [Hardware Acceleration](Hardware-Acceleration). Mistake worth keeping: I first called it a cooling fault from a hunch, before the temperature history showed the transcode.

## 🔁 4 to 8 December: the network, Cockpit and a Kodi TV box on the real server

| When | What | Result |
| --- | --- | --- |
| 4 December | Server slow, Jellyfin buffering, `ping` showed 19% loss | The Ethernet link had negotiated 100 Mb/s. A new cable gave 1000 Mb/s and no loss |
| 4 December | Cockpit: "Cannot refresh cache whilst offline" | A fake NetworkManager connection and one config line fixed it (in [Extras](Extras)) |
| 8 December | Installed the Kodi TV box (`scripts/setup-kodi.sh --no-autostart`) | Kodi 21.3, a `kodi` user and one service; all 13 containers stayed healthy and Jellyfin was untouched |
| 8 December | First start | **Failed**: the screen dimmed and flickered. The X server had started "paused" (a console was the active screen), fell back to a generic driver and crashed, and the service restarted it in a loop (8 restarts). My first theory, the old Intel driver, was wrong; the X log said otherwise. Fixed by switching to screen 7 before starting X |
| 8 December | Connected Kodi to Jellyfin, played a film | Hardware decoding confirmed (`ff-h264-vaapi`), subtitles work, HDMI audio works once the monitor's output is chosen; 66 to 69 °C over 8 minutes |
| 8 December | Screen unplugged and plugged in; autostart reboot; headless reboot | The service waited quietly with no screen and had Kodi up 1 to 4 s after one appeared; Kodi came up by itself about 20 s after boot |
| 8 December | Reboot with the Ethernet cable out | **2 minutes** to Kodi (and to Jellyfin and the containers), because boot waits for "network online". Capped at 15 s: Kodi's service at 22 s. My first version of the cap replaced the wait command and would have slowed normal boots; I caught it by reading the effective command |

Details and the evidence for each row: [Kodi TV box](Kodi-TV-Box) and `docs/KODI_HARDWARE_CHECKS.md` in the repository.

## 📌 Still open

- No backup is running. The irreplaceable files are copies of originals elsewhere, apart from the 5 GB of photos in Immich. See [Backups](Backups).
- Jellyfin's weekly auto-update is configured but its timer is **not enabled** and the rollback is untested.
- A real transcode from a client **has** now run (the Xbox, 4 December), but no real power cut has been tried on the physical SSD.
- The SSH password for this server is the same as Grafana's and appeared in session logs: change it (key login works, so passwords can be turned off). Still open when last checked on 4 December; I have not re-checked since.
- The test VM's Jellyfin also answers LAN discovery, so Jellyfin apps (and Kodi's server list) may list two servers while the VM runs.
- Not yet tried on the Kodi box: 4K, HEVC and HDR, the sound level on a TV, a real USB remote, and HDMI-CEC.

See the [Roadmap](Roadmap).
