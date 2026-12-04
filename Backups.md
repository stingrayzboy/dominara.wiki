![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-operate.svg)

# 🛟 Backups

> [!WARNING]
> **Status: the backup is built and tested on a VM; it is not running on my real server yet.** It needs me at the keyboard (sudo, and a typed
> confirmation before the USB drive is erased). Until then everything on my server lives on one SSD.

## 🚀 The setup, in one command

With the USB drive plugged in, on the server:

```bash
scripts/setup-backup.sh
```

It shows the drive and what is on it, **erases it only after you type `ERASE sdb`**, makes one ext4 partition mounted at `/mnt/backup` by UUID (with `nofail`, so a missing drive never blocks boot),
installs restic, makes the encryption password (typed, or generated and shown once; lose it and the backup cannot be read), starts the encrypted repository and installs these:

| Script | When | What |
| --- | --- | --- |
| `backup/backup.sh` | nightly 03:30 | Dumps both databases and checks them, `restic backup` under `podman unshare`, keeps 7 daily / 4 weekly / 12 monthly, writes metrics. **Refuses to run if the right drive is not mounted**. A restic warning counts as a failed backup |
| `backup/verify.sh` | Sundays 05:30 | `restic check` (a random tenth; everything on the first Sunday of a month), restores the database dumps, restores 20 random files and compares them byte for byte with the live copies |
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

## 💎 What is irreplaceable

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

![The 3-2-1 backup rule](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/backup-321.svg)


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
