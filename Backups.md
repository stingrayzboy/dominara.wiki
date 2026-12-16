![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-operate.svg)

# 🛟 Backups

> [!IMPORTANT]
> **Status on my own server (last checked 8 December 2026): not running** (removed on 4 December). The first backup shut the machine down twice (see the incident below). Everything on this page was tested on a VM, including a full rebuild, and stays here. I will try again once the cooling is fixed and the CPU cap is applied.

> [!NOTE]
> **The backup is optional.** Nothing else in the project depends on it: the server installs, runs, updates and passes the drift check without one, and the dashboard's Backup panels just say "Not set up". It is recommended, because one SSD holding everything is a real risk once your photos matter.

> [!WARNING]
> **Status on my own server: the backup is built and tested on a VM; it is not running on my real server yet.** It needs me at the keyboard (sudo, and a typed
> confirmation before the USB drive is erased). Until then everything on my server lives on one SSD.

## 🧱 What is backed up now: the whole server

About **200 GB** on my server (22% of the 1 TB USB drive): everything under `~/homeserver` (photos, Nextcloud files and app, **movies 47 GB, TV 46 GB, music, home videos 22 GB, `shared` 79 GB**, Jellyfin settings, env files) and `~/homelab` (monitoring configs, Grafana, Prometheus and Loki history, the backup scripts), both databases **with their users**, the unit files and SSH keys that are not in git, and a nightly **root-level snapshot** of `/etc` (Samba and its password database, SMART, SSH, network), the Tailscale identity and lists of packages, disks and network.

Left out on purpose: the live Postgres folders (the dumps replace them), caches that rebuild themselves (Jellyfin's cache, Immich's model cache) and container images (pinned by digest, pulled again).

## 🏗️ Rebuild a dead SSD, or make a copy: `restore-server.sh`

On a fresh Ubuntu install with the same user name and the backup drive attached, with the backup password from your password manager saved as `~/homeserver/appdata/backup/restic-password`:

```bash
restore-server.sh --mode disaster            # the plan: changes nothing
restore-server.sh --mode disaster --apply    # asks you to type REBUILD
```

| Mode | Use it for | Restores machine identity? |
| --- | --- | --- |
| `disaster` | Replacing the SSD in **this** machine | Yes: SSH host keys, hostname, Tailscale identity |
| `clone` | An **additional** server | **No**: it must get its own name, Tailscale device and address, or it would collide with the original |

Neither mode touches `/etc/fstab`, the network config or the user database (the new install's own are right for the new disk; the old ones are copied to `~/restore-host-reference`). It refuses to run over a server that already has data.

### 🌐 Scaling out: what a clone is, and is not

A clone is an **independent copy**. Two copies do not share photos, accounts, watch history or databases, so a load balancer in front of them would show different people different data.
To scale out for real, the *state* has to leave the box first: the Postgres databases on a shared database server, photos and files on shared storage, Immich and Nextcloud configured for several app servers, and **Jellyfin kept as one instance** (it keeps its library and watch state locally). Stateless helpers such as `immich-machine-learning` can already run on another machine.
`--mode clone` is then the way to stamp out those app machines with the right software and settings. Today it is a **test copy** or a **warm spare**.

### 🧪 The disaster drill (VM, fake USB drive)

I recorded a checksum, owner and mode for all **28,848 files** and put a marker row in both databases. Then I stopped everything and moved the entire server state aside (the dead SSD), and rebuilt it **from the backup and the password alone**.

| Check | Result |
| --- | --- |
| Containers after the rebuild | All 13 healthy |
| Files | 28,848 of 28,848 present; every photo, video, Nextcloud file and env file byte-identical; the 28,802 Nextcloud files kept owner `33:33` |
| What differed | 9 files, all rewritten by the apps once they ran again: six `.immich` marker files, two Jellyfin task-state files, one Jellyfin log |
| Databases | Both marker rows back; 86 and 140 tables; Nextcloud's `oc_admin` role present |
| `scripts/drift.sh` on the rebuilt server | No drift |
| `--mode clone` | No SSH host keys, hostname or Tailscale files restored; Samba, SMART and units restored |
| Wrong password, no mode, a server that already has data | Each refused with a clear message |
| Time | About 1 minute for 1.1 GB of data. On the real server expect an hour or more from the 5400 rpm drive |

**Four bugs only a full rebuild could find**, all fixed:
1. Restic exits with an error because it cannot set the owner of `/home` itself (it belongs to the real root). The script now accepts exactly that error and stops on any other.
2. The first version restored all of `etc/systemd/system`, which would have dragged the old install's snapd, cloud-init and firewall links onto a fresh one. It now restores only what you configured.
3. **Nextcloud's database dump could not be loaded** into a fresh database server: its tables belong to a role Nextcloud made itself (`oc_admin`), and a normal dump leaves roles out. The backup now dumps the roles too and the restore loads them first.
4. Jellyfin and Immich's machine-learning container would not start: their units mount cache folders the backup skips. The rebuild now creates every folder a unit mounts.

## 🧯 The first backup shut my server down, twice (4 December)

I started the first backup on my real server. About 40 seconds in, the whole machine stopped answering (ping, SSH, everything). I power-cycled it, tried again in a cooler room with every safeguard on, and it stopped again after about 90 seconds. After the second one the power light **flashed red 4 times**.

**My first conclusion was wrong.** After the first stop I wrote that heat was ruled out, because Prometheus showed 81 °C at the last sample. That was a mistake: my sensor is read by the operating system about every 15 seconds, and the cut that happened is made by the machine's own hardware protection, which can act within seconds between two readings.

| Evidence | What it says |
| --- | --- |
| Both logs simply end, mid-routine, with no error | A hardware power cut, not a software crash. The Linux kernel never got to write anything |
| The power light flashed red **4 times**, and HP's table says 4 red flashes is the **Thermal** category (4.2 = processor over temperature, 4.3 = ambient over temperature) | The firmware recorded an over-temperature shutdown |
| The CPU's limits: 35 W sustained, but **92 W for short bursts** (the firmware's default) | A mini PC cools about 35 W. A 92 W burst heats a core by tens of degrees in seconds |
| The history Prometheus kept: **100 °C** (the chip's critical limit) on 2 December and 96 to 99 °C on 3 December, during a video-transcode test and a language-model test | The cooling had no headroom long before the backup |
| Both stops came right as restic switched all cores on | A burst is exactly what it does |
| A hot room in the first attempt, a cooler one in the second | Made no difference, so ambient heat is not the cause: the cooling is marginal |

**What I tried that was not the cause:** the automatic package upgrade running at the same moment (the first time), the USB drive's driver and its power (a drive-driver drop-out turned out to be me replugging it), and the USB drive's bus power. All three were reasonable suspects and none is supported by the evidence.

**What I changed:**
- The backup is **parked** until the cooling is fixed.
- A CPU cap service exists (no turbo, 30 W sustained, 45 W bursts: `host/system/homeserver-cpu-cap.service`), but **I chose not to apply it on my server**: I would rather keep the speed and fix the cooling. That means a big burst of work can trip the thermal protection again, so heavy jobs stay small until the cooling is sorted.
- The backup scripts keep their own safeguards: they wait for package upgrades, use at most two cores and 3 GB, clear a stale lock and pause restic at 88 °C.
- **Update (4 December, later):** the server later hit 94 to 100 °C from a single Jellyfin GPU transcode at only about 40% CPU, and Intel low-power encoding cut that to about 86 °C ([Hardware Acceleration](Hardware-Acceleration)). So the machine copes with ordinary load; spikes come from short, intense jobs. Run the first backup in a cool room with nothing else running.
- Still to do by hand: clean the vents and check the fan and thermal paste on the heatsink. A mini PC this age often has dried paste and a clogged heatsink.

**A second discovery from the same event: drive letters are not stable.** After the reboot the SSD was `sdb` and the USB drive `sda`. `smartd` and the SMART exporter were pinned to `sda`, so `smartd` failed and the exporter read the wrong disk: the SSD had **no SMART monitoring** until fixed. Configuration now uses the drive's permanent name under `/dev/disk/by-id/`, and `scripts/drift.sh` flags a letter and a failed `smartd`.

**What testing the safeguards taught me:** a check I wrote ("wait while an upgrade is running") would have waited forever on every Ubuntu machine, because a helper called `unattended-upgr` always runs. A test caught it before it shipped.

## 🚀 The setup, in one command

With the USB drive plugged in, on the server:

```bash
dominara add backup      # the same as scripts/setup-backup.sh, started from the one command
```

It shows the drive and what is on it, **erases it only after you type `ERASE sdb`**, makes one ext4 partition mounted at `/mnt/backup` by UUID (with `nofail`, so a missing drive never blocks boot),
installs restic, makes the encryption password (typed, or generated and shown once; lose it and the backup cannot be read), starts the encrypted repository and installs these:

| Script | When | What |
| --- | --- | --- |
| `backup/backup.sh` | nightly 03:30 | Dumps both databases and checks them, `restic backup` under `podman unshare`, keeps 7 daily / 4 weekly / 12 monthly, writes metrics. **Refuses to run if the right drive is not mounted**. A restic warning counts as a failed backup |
| `backup/verify.sh` | Sundays 05:30 | `restic check` (a random tenth; everything on the first Sunday of a month), restores the database dumps, restores 20 random files and compares them byte for byte with the live copies |
| `backup/host-snapshot.sh` | nightly 03:15, as root | `/etc`, Samba passwords, Tailscale identity and package lists into `~/backup-host` (mode 700). Installed root-owned in `/usr/local/sbin` |
| `backup/restore.sh` | when needed | `list`, `ls`, `get` into a new folder (never over live data), `db immich` or `db nextcloud` (`--load` replaces the live database after a typed confirmation) |

The Performance dashboard has a Backup section, and `scripts/drift.sh` fails if a timer stopped, the drive is missing, the last good backup is over 36 hours old or the last restore test failed.

### 🧪 What the test on the VM showed

I used a loop-device file as a fake USB drive (6 GB) and test data that included Nextcloud files owned by uid 33.

| Test | Result |
| --- | --- |
| First backup, then a second with nothing changed | 10 s and 6 s |
| Restore a Nextcloud folder with `restore.sh get` | Identical bytes, owner `33:33` kept |
| Weekly verify | 20 of 20 random files matched, both database dumps restored and complete |
| Replace the Immich database from the dump (a table added after the snapshot) | Back to the snapshot (86 tables to 85), Immich healthy in 46 s |
| **Drive unplugged** | Backup refused, metric set to failed, nothing written to the SSD |
| **A live file changed behind the backup's back** (same size and date) | Verify reported 1 different file and failed |
| **A stored pack damaged** | `restic check` named the damaged blobs and verify failed; after putting it back verify passed |
| **Timer stopped, drive missing, backup 55 h old** | `drift.sh` flagged all three |
| Typing anything but the confirmation, or naming the system disk | Nothing was changed |

Two things the tests caught in my own scripts: `restic ls` is not recursive unless you ask, so the first version of the weekly check compared 1 file instead of 20, and a 10% random read can miss a damaged pack, hence the full read once a month.

## 💎 What is irreplaceable (and what the backup now covers)

> The backup is no longer limited to the irreplaceable files. It covers **the whole server**, so a dead SSD means a rebuild, not a rebuild-and-hope. The table below says what matters most; the next section says what is actually backed up.


This is the list for a server you really use. **On my own server today** `Shared` (79 GB) and `homevideos` (21 GB) are copies of originals kept on another computer,
and Immich and Nextcloud hold only trial data, so nothing here is irreplaceable *yet*. The day that changes, set up the backup first.

| What | Where | Back up? |
| --- | --- | --- |
| Photos | `~/homeserver/data/photos` | **Yes** |
| Nextcloud files | `~/homeserver/data/nextcloud` (67 MB on my server) | **Yes** |
| Databases | `~/homeserver/appdata/{immich,nextcloud}/postgres` | **Yes**, as dumps |
| Secrets | `~/homeserver/appdata/**/*.env` | **Yes**, in a password manager |
| Home videos | `~/homeserver/media/homevideos` | **Yes** |
| Movies, TV, music | `~/homeserver/media` | Only if you can't re-get them |
| Grafana | `~/homelab/monitoring/grafana` | Nice to have |

## 3️⃣ The 3-2-1 rule

![The 3-2-1 backup rule](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/backup-321.svg)


Three copies of your data, on two kinds of storage, with one copy offsite.

1. The live copy on the server.
2. A nightly copy to an **external USB drive**.
3. A copy **offsite**: Backblaze B2, or another machine on your Tailscale network.

## 🔧 What the scripts do by hand (for understanding)

```bash
sudo apt install restic
export RESTIC_REPOSITORY=/mnt/backup/restic RESTIC_PASSWORD_FILE=~/.restic-pw
openssl rand -base64 24 > ~/.restic-pw; chmod 600 ~/.restic-pw   # keep a copy elsewhere: lose it and the backup is unreadable
restic init                                                                       # once

mkdir -p ~/backup-dumps                                                           # 1. dump the databases first
podman exec immich-database pg_dump -U immich -d immich | gzip > ~/backup-dumps/immich.sql.gz
podman exec nextcloud-database pg_dump -U nextcloud -d nextcloud | gzip > ~/backup-dumps/nextcloud.sql.gz

podman unshare restic backup --exclude '**/appdata/*/postgres' \
  ~/homeserver/data ~/homeserver/appdata ~/backup-dumps                           # 2. back up, under podman unshare

restic forget --keep-daily 7 --keep-weekly 4 --keep-monthly 12 --prune            # 3. keep a sensible history
restic check
```

### ⚠️ Run restic under `podman unshare`

Files that Nextcloud and the databases own show up on the host under IDs your own user can't read. Run as a normal
user, restic prints one warning (`at least one source file could not be read`) and **leaves them out of the snapshot**.
I watched it skip the whole Nextcloud data folder. `podman unshare restic ...` runs as the container's root and sees everything.
Treat that warning as a failed backup, not a success.

The same permission problem fooled my own size check: `du` printed 4 KB for the Nextcloud folder (it couldn't open it).
Measured with `podman unshare du -sh`, it is 67 MB.

### 🚫 Never copy a running Postgres folder

That is why the databases are dumped first and the live `postgres` folders are excluded. Immich also writes its own nightly
dump into `data/photos/backups`, but that is on the same disk, so it is not a backup by itself.

### 📊 What the restore test showed

| Check | Result |
| --- | --- |
| Restore the latest snapshot to a scratch folder with `podman unshare restic restore` | 107 of 107 test files matched their checksums |
| File ownership | Preserved (`33:33` for Nextcloud files) |
| `restic check` | No errors |
| Load `immich.sql.gz` into a scratch Postgres container using **the same Immich image** | 86 of 86 tables and 205 of 205 test rows. A plain `postgres` image won't do: Immich needs its vector extensions |
| A second backup with nothing changed | Seconds, and the repository grew by almost nothing |

### ♻️ Restoring in place (tested on a VM)

```bash
# one file: same checksum, original owner (33:33)
podman unshare restic restore latest --target / --include ~/homeserver/data/<path-to-the-file>

# the Immich database: 85 tables, no errors, Immich healthy in 47 s
systemctl --user stop immich-server.service
podman exec immich-database psql -U <user> -d postgres -c "DROP DATABASE <db> WITH (FORCE)" -c "CREATE DATABASE <db> OWNER <user>"
gunzip -c ~/backup-dumps/immich.sql.gz | podman exec -i immich-database psql -U <user> -d <db> -q
systemctl --user start immich-server.service
```

### 📝 Still to do

- Run the setup on my real server, then the first backup (slow on a 5400 rpm USB drive).
- Alerts: the dashboard shows an old backup, but nothing notifies me yet.
- The second and third copies: an offsite one (Backblaze B2, or a machine on my Tailscale network). The USB drive is one copy in the same room.
- SMART monitoring for the USB drive itself.

## 🏋️ Restore drills

A backup you have never restored is a guess.

- [x] Restore a folder of files to a temporary place and compare checksums (done on a test VM).
- [x] Restore the Immich database dump into a test container (done on a test VM).
- [x] Both done again by `verify.sh` on the VM, automatically every week once it is set up.
- [ ] Do both again from my real server's backup.
- [ ] Note how long it took: ______

See the [Roadmap](Roadmap).

## 📏 How big the first backup would be now

My first estimate was about 200 GB. The server holds **268 GB** today (141 GB of movies and TV, 101 GB in the shared folder, 5 GB of photos, 8.7 GB of images), so expect roughly 270 GB and a longer first run on the 1 TB USB drive. The data grows fast, and **nothing irreplaceable is only on this server** (the movies and the shared folder are copies of originals elsewhere); Immich's photos (about 5 GB) **may** be the one set that is not: I have not re-checked whether they are trial data or real, so treat them as irreplaceable until you know.

## backup commands

**Version check:** These commands are part of [the module CLI update](https://github.com/stingrayzboy/dominara/pull/107). Run `dominara exec` to see what your installed version supports.

```bash
dominara exec backup --help
dominara exec backup status
dominara exec backup restore latest ~/recovered --dry-run
```

`dominara exec backup status` reports the marked drive, most recent backup outcome,
the latest restore attempt, the last successful restore test and timers.
The verifier retains that success timestamp across subsequent failures.
The freshness thresholds assume a nightly
backup and weekly verification (two and eight days of grace respectively).
Missing metrics mean unverified. `run` and `verify` queue jobs; see `history`
for results and `schedule` for timers. `snapshots`, `browse latest [PATH]`
and `restore latest EMPTY_FOLDER [PATH ...]` use the existing restore tool.
Choose a scratch folder outside live data and the backup drive. This restores
files only and never loads a database.

**Command reference.** Add one entry below after `dominara exec backup`. Replace uppercase placeholders with your values. Square brackets mark optional arguments; a vertical bar separates choices.

| Command | What it does |
| --- | --- |
| `status` | Show drive, backup and restore evidence. |
| `schedule` | List backup and verification timers. |
| `history` | Read recent backup and verification logs. |
| `snapshots` | List saved snapshots. |
| `browse SNAPSHOT [PATH]` | List files in latest or a hexadecimal snapshot ID. |
| `run [--dry-run]` | Queue a backup. |
| `verify [--dry-run]` | Queue a restore test. |
| `restore SNAPSHOT EMPTY_FOLDER [PATH ...] [--dry-run]` | Restore files, never load a database. |
| `logs [--lines N] [--since TIME] [--errors] [--follow]` | Read recent logs. Quote times such as "1 hour ago". Press Ctrl+C to stop following. |

[All service manuals](Features#service-command-manuals) · [Server commands](Managing-Your-Server)
