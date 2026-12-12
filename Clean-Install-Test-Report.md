![What was tested](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-results.svg)

# 🧪 Clean-Install Test Report

> [!NOTE]
> **Historic page.** This is a dated record from 3 to 7 December 2026, before the guided `dominara` setup and the rename from "Home Server". Commands and names are kept as they were; for today's way of doing things see [Managing your server](Managing-Your-Server).

> [!NOTE]
> **In one line:** following the guide from a blank install found **seven real problems** that testing on my own server never would have. All are fixed.


> [!NOTE]
> **What this is:** the guide, followed step by step from a fresh Ubuntu Server install on a VM, with notes on
> everything that broke. Run on 3 December 2026. **What it is not:** a test on my real server, and not a test of
> anything a VM can't show (see the end).

## 🛠️ Setup

| | |
| --- | --- |
| Host | A Windows gaming PC running Hyper-V (AMD Ryzen 7 5800X, 16 GB RAM) |
| VM | Generation 2, 8 vCPUs, 7.3 GB RAM (fixed), 60 GB disk, External virtual switch (a LAN address) |
| Guest OS | Ubuntu Server 26.04.1 LTS, kernel 7.0.0-44, **Podman 5.7.0, systemd 259**: the same versions as my server |
| Driver | A second computer on the same network, over SSH. It followed the README and [`AGENTS.md`](https://github.com/stingrayzboy/dominara/blob/main/AGENTS.md) as a new user would |
| Data | Generated test data only: 40 random "photos", one Nextcloud file, a test database table. **None of my real data was used** |

## 🐛 Seven problems it found (all fixed)

| # | Problem | How it showed | Fix |
| :-: | --- | --- | --- |
| 1 | Prometheus and Grafana data folders were owned by "container root", not the users their images run as (65534 and 472) | Prometheus crashed: `panic: Unable to create mmap-ed active query log`. Grafana depends on it, so it failed too. My server worked only because someone had run `podman unshare chown` by hand | A `podman unshare chown` step in [Base Setup](Base-Setup) |
| 2 | The README's start command left out `immich-machine-learning` | 10 containers ran, not 11. Immich worked but had no smart search or face recognition, and no error | Added to the command |
| 3 | The ML healthcheck's nested quotes were mangled by Quadlet | `Unterminated quoted string`: unhealthy forever, though the app worked. **`podman exec` of the same command passed**, and so did the Quadlet dry run | Use the image's own `python3 /usr/src/healthcheck.py` |
| 4 | No `RestartSec=` | A crash loop hit systemd's start limit within seconds: `Start request repeated too quickly`, and the unit stayed dead | `RestartSec=5` on every unit |
| 5 | Jellyfin's GPU device and public address were in the tracked unit | The VM has no `renderD128`, so Jellyfin couldn't start there, and `deploy.sh` would overwrite any local fix | A drop-in example, and `deploy.sh` ignores `*.d` folders |
| 6 | restic run as a normal user can't read Nextcloud's data | One warning, then a snapshot **without** the Nextcloud files | Run restic under `podman unshare` ([Backups](Backups)) |
| 7 | The LVM tip was wrong for a fresh install, and a `dpkg-reconfigure` line needs a terminal and does nothing | The installer gave the root volume 30 GB of 60 GB | Corrected |

A mistake of mine surfaced along the way: while preparing the VM I left `GroupAdd=keep-groups` in both the base unit and the
drop-in. Podman refuses `--group-add keep-groups` twice, and Jellyfin crash-looped. **Drop-ins add to list settings** rather
than replacing them. The GPU lines now live only in the example.

## 📊 Results

![First start timeline](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/startup-timeline.svg)

![How fast the system recovers](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/recovery.svg)


**Start-up and recovery**

| Event | Result |
| --- | --- |
| `apt full-upgrade` (53 packages) | 75 s |
| Install the guide's packages | 70 s |
| Pull about 7 GB of images and start everything | All healthy within about 3 minutes (Prometheus and Grafana needed fix 1) |
| Clean reboot, nothing started by hand | SSH in 41 s. 10 of 11 healthy at 52 s. The 11th was bug 3 |
| **Hard reset during database writes** | 11 of 11 healthy in 166 s |

**Outages while restarting, measured from another machine** (polled twice a second; empty databases)

| Restart | Went down |
| --- | --- |
| `immich-database`, `immich-redis`, `immich-server` | Immich about 5 s |
| `nextcloud-database`, `nextcloud-redis`, `nextcloud` | Nextcloud about 2 s |
| `jellyfin` | Jellyfin about 3 s. The command takes about 31 s because it waits for "healthy" |
| `immich-machine-learning` | Nothing |
| `node-exporter` only | Prometheus about 1 s and Grafana about 2 s: they `Require=` it |
| `immich-database` only | Immich server stopped too: it `Requires=` the database |

**Power loss.** A writer inserted rows one at a time and recorded each *acknowledged* commit on disk. I hard-reset the VM
(`echo b > /proc/sysrq-trigger`: no sync, no clean shutdown). Postgres logged `database system was not properly shut down;
automatic recovery in progress` and was ready in under a second. Of **204 acknowledged commits, none were lost** (205 rows, the
last one in flight) and there were **no gaps**.

**Rollback.** Restoring the units that `deploy.sh` had backed up took 33 s. Deploying forward again took 32 s.

**Backups.** With restic under `podman unshare`: 107 of 107 files matched their checksums, owners preserved (`33:33`),
`restic check` clean. A pg_dump of the Immich database restored into a scratch container using the same Immich image gave
**86 of 86 tables and 205 of 205 rows**.

## 🙈 What a VM cannot show

- **Hardware transcoding.** There is no Intel GPU. The no-GPU path works.
- **Real SMART data.** `smartd` refuses to run on virtual machines, and the exporter reports nothing for a virtual disk.
- **Real power loss.** The virtual disk's write cache is not my consumer SSD's. A real power cut is not proven safe by this.
- **Features.** I did not create an Immich or Nextcloud account, upload anything, or play a video. "Answers HTTP 200 and reports
  healthy" is not "works".
- **Scale.** Empty databases and tiny libraries. Real restart times grow with data.

## ✏️ A correction about my real server

Before this test I told you the real server's Nextcloud data folder was "empty (4 KB)". **That was wrong.** `du` couldn't open
the folder (it is owned by a mapped ID) and printed 4 KB. Measured through `podman unshare`, it is **67 MB in 116 files**,
including a user folder, and `appdata` is 3.2 GB, not 2.8 GB. The same permission problem is why restic skipped it in problem 6.

## 🔁 Second run: a fresh agent, only the README and AGENTS.md

I repeated the test on a **new VM** with an agent that had never seen the project and was given only the repo. Verdicts, from its report:

| # | Criterion | Verdict |
| :-: | --- | :-: |
| 1 | Reach a healthy stack from the docs alone | ⚠️ Partial: first start took 13 min on a slow link, the ML container hit its 300 s start timeout, and some `sed` edits were undocumented |
| 2, 3 | Services answer, data survives a restart | ✅ Pass |
| 4 | Reboot and hard-reset recovery | ✅ Pass (one doc gap) |
| 5 | Secrets handling and drift check | ⚠️ Partial: the drift mask was narrower than documented, and rollback wording was wrong |
| 6, 8, 9 | Hardware path, no-GPU path, wording checks | ✅ Pass |
| 7 | Backup and restore | ⚠️ Partial: missing passphrase step and no in-place restore |

It logged 16 findings. All were fixed in the repo (`6a2fb5f`): ML timeout 900 s, exporter `RestartSec=5`, Jellyfin published URL now
`http://IP:8096` (without the port, LAN discovery returns an address with no port), a wider secret mask, a copy-paste block for the env files,
the Samba and SMART `sed` steps, the restic passphrase step, and tested in-place restores of a file and of the Immich database
(47 s to healthy, no errors).

## 🔁 Third run: everything from December 4, rebuilt from empty folders

On the test VM I moved the old state aside (reversible), recreated the empty folders from the README, copied the configs and ran `scripts/deploy.sh --apply` from the Mac. Run by me, not by a fresh agent, so it checks the new pieces rather than whether the README stands alone.

| Check | Result |
| --- | :-: |
| `deploy.sh` found no env files, created all five (mode 600, no `CHANGE_ME`) without printing a password | ✅ |
| 13 containers started; 11 healthy, plus `loki` and `alloy` (no healthcheck by design); all healthy about 100 s in | ✅ |
| Prometheus targets: node, prometheus, loki, alloy, smartctl all up | ✅ |
| Grafana data sources `Prometheus` and `Loki` and both dashboards (49 and 19 panels) loaded from files, `provisioned=true`, no clicking | ✅ |
| Logs reach Loki (8,908 lines in 10 minutes) | ✅ |
| `scripts/drift.sh`: no drift (after the VM's root-level SMART unit was replaced by the pinned one) | ✅ |

**One real bug found and fixed first:** a data source made by hand with the same name as a provisioned one made Grafana exit at start-up ("data source not found"). It would have hit my real server. The provisioning file now deletes same-named sources first; the second attempt on the VM took over both data sources and both dashboards cleanly.

## ➡️ What happens next

The same changes then went to the real server: see the [Real-Server Deploy Log](Real-Server-Deploy-Log). See also the [Roadmap](Roadmap).

## 🔁 Fourth run: 7 December, a fresh VM again, plus the Kodi TV box

A new Ubuntu 26.04.1 VM (64 GB disk) followed the README exactly as written, with nothing changed.

> **Since this run:** the disk check in step 1 is no longer left to the reader. `scripts/bootstrap.sh` runs `scripts/preflight.sh` first and stops on a half-empty disk, an unmounted drive, a read-only disk or too little free space. A fifth fresh VM (192.168.1.119) again had 30.47 GB of 60.95 GB unassigned, and the check caught it.

| Step | Result |
| --- | --- |
| Step 1, disk | The installer again left half the disk unused (30 of 61 GB). The README's `lvextend -r -l +100%FREE` line grew it to 60 GB with the system running |
| Step 2, packages and clone | Worked |
| Step 3, `scripts/bootstrap.sh` | Finished with **13 containers running, 11 healthy** (loki and alloy have no health check); Jellyfin, Immich, Nextcloud, Grafana and Prometheus all answered |
| Step 5, Samba | The five shares were listed |
| Cockpit block (Extras) | Answered on 9091; the "Cannot refresh cache whilst offline" fix turned PackageKit from offline to online on a blank machine |

Then the Kodi TV box was built and tested on that VM (virtual remote, keyboard and mouse), and on the real server the next day: see the [deploy log](Real-Server-Deploy-Log) and [Kodi TV box](Kodi-TV-Box). What a VM could not show, and the real server then did: the X server starting "paused" and falling back to a driver that dims the screen, hardware decoding (`ff-h264-vaapi`), HDMI audio, and the 2-minute boot wait with no network cable.
