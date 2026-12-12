![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-services.svg)

# 📸 Immich

> [!NOTE]
> **Verified on the real server (8 December 2026):** running `v3.4.2`, all four containers healthy, about 5 GB in the library, and a **nightly database
> dump** is being written (four consecutive nights seen, about 19 MB each). **Not verified by me:** a full phone backup end to end, and a restore
> from the dumps. Docs: https://docs.immich.app/

## 👋 What it is

A self-hosted photo and video library with automatic phone backup, search and face grouping.

## 🧱 Parts

| Container | Job |
| --- | --- |
| `immich-server` | The app and API, port 2283 |
| `immich-machine-learning` | Search and face recognition. The hungriest part on an 8 GB machine |
| `immich-database` | Postgres with the vector extensions Immich needs |
| `immich-redis` | Valkey, a cache |

`immich-server` pulls in its database and cache, but **not** `immich-machine-learning`: start that one by name, or Immich runs with no smart search or face
recognition and shows no error. (After a reboot all units start by themselves.) They share the `immich` network. Photos live in `~/homeserver/data/photos`
(`library`, `encoded-video`, `thumbs`, `upload`, `backups`), the database in `~/homeserver/appdata/immich/postgres`.

## 🔐 Secrets

`immich-server.env` and `immich-postgres.env` must agree on the database name, user and password. Templates are in `env/` in the repo; real files are never
committed. `scripts/setup-secrets.sh` creates them (it never overwrites). For `POSTGRES_INITDB_ARGS` check Immich's current docs.

## 🚀 First run

1. Open `http://<server-ip>:2283` and create the admin account.
2. Install the Immich app on your phone, enter the server address (the Tailscale address works away from home), and turn on backup for the albums you want.

## 🛟 Backups matter most here

Immich writes a nightly database dump into `data/photos/backups`. That folder is on the **same disk** as the photos, so it is **not** a backup: if the disk dies, the
photos and the dumps go together. The photos are the one thing here that cannot be downloaded again. See [Backups](Backups) for the tooling, and why it is
currently not running on my server.

## 🧠 Heat and memory

The machine-learning container is the heavy one. It is limited by a timeout rather than a CPU cap; heavy bursts (a big first import) can raise the CPU temperature,
so do the first big import in a cool room. Details: [Monitoring](Monitoring) and the cooling notes in [Hardware Acceleration](Hardware-Acceleration).

## ⬆️ Upgrading

Pinned to an exact version on purpose: Immich migrates its database on upgrade. Read the release notes, take a backup, change the tag, then
[update](Updating-and-Rollback). A database that has migrated forward cannot go back.

## 🧩 Add or remove it

```bash
dominara add photos       # installs Immich and nothing else you did not choose
dominara remove photos    # takes it away; your data is kept unless you say otherwise
```

Its database is reached with `dominara db immich shell` (or `dump`, `reset-password`); the passwords are generated, you never type them. See [Managing your server](Managing-Your-Server).
