![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-operate.svg)

# 🛟 Backups

> [!WARNING]
> **Status: no backup is running on my real server yet.** Everything lives on one SSD. If it fails, the photos, files and
> databases are gone. The procedure below **was run on a clean test VM, including a restore** ([report](Clean-Install-Test-Report)),
> but I have not set it up on my own server.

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

## 🧪 The procedure (run and restored on a test VM)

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

- A systemd timer that runs this nightly, and an alert when the last success is more than a day old.
- The second and third copies: an offsite one (Backblaze B2, or a machine on your Tailscale network).
- Run it for real on my server.

## 🏋️ Restore drills

A backup you have never restored is a guess.

- [x] Restore a folder of files to a temporary place and compare checksums (done on a test VM).
- [x] Restore the Immich database dump into a test container (done on a test VM).
- [ ] Do both again from my real server's backup.
- [ ] Note how long it took: ______

See the [Roadmap](Roadmap).
