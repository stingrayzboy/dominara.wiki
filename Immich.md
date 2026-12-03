![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-services.svg)

# 📸 Immich

> [!NOTE]
> **Verified:** running (`v3.4.2`), a nightly database dump exists. **Not verified:** a full phone
> backup end to end. Docs: https://docs.immich.app/

## 👋 What it is

A self-hosted photo and video library with automatic phone backup, search and face grouping.

## 🧱 Parts

| Container | Job |
| --- | --- |
| `immich-server` | The app and API, port 2283 |
| `immich-machine-learning` | Search and face recognition. The hungriest part on an 8 GB machine. |
| `immich-database` | Postgres with the vector extensions Immich needs |
| `immich-redis` | Valkey, a cache |

`immich-server` pulls in its database and cache, but **not** `immich-machine-learning`: start that one by name, or Immich
runs with no smart search or face recognition and shows no error. (After a reboot all units start by themselves.) They share the `immich` network. Photos live in `~/homeserver/data/photos`, the database in
`~/homeserver/appdata/immich/postgres`.

## 🔐 Secrets

`immich-server.env` and `immich-postgres.env` must agree on the database name, user and password.
Templates are in `env/` in the repo. For `POSTGRES_INITDB_ARGS` check Immich's current docs.

## 🚀 First run

1. Open `http://<server-ip>:2283` and create the admin account.
2. Install the Immich app on your phone, enter the server address (the Tailscale address works away
   from home), and turn on backup for the albums you want.

## 🛟 Backups matter most here

Immich writes a nightly database dump into `data/photos/backups`. That folder is on the **same disk**
as the photos, so it is not a backup. See [Backups](Backups).

## ⬆️ Upgrading

Pinned to an exact version on purpose: Immich migrates its database on upgrade. Read the release
notes, take a backup, change the tag, then [update](Updating-and-Rollback). A database that has
migrated forward cannot go back.
