![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-services.svg)

# ☁️ Nextcloud

> [!NOTE]
> **Verified on the real server (8 December 2026):** running `35.0.3.2`, installed, not in maintenance mode, one user, all three containers healthy.
> **No files are stored in it yet** (the data folder is empty), so sync from a client device and background jobs are **not verified**. Docs: https://docs.nextcloud.com/

## 👋 What it is

File sync and sharing, like a private Dropbox, with calendars, contacts and apps.

## 🧱 Parts

| Container | Job |
| --- | --- |
| `nextcloud` | The app (Apache image `35.0.3-apache`), host port 8081 |
| `nextcloud-database` | Postgres 16 |
| `nextcloud-redis` | Valkey, caching and file locking |

Files live in `~/homeserver/data/nextcloud`, the app in `~/homeserver/appdata/nextcloud/html` (about 850 MB with its apps).

## 🪤 Settings that trip people up

- **Trusted domains.** Set `NEXTCLOUD_TRUSTED_DOMAINS` to the address you browse to (the LAN address, and the Tailscale name if you use it) or you get an
  "untrusted domain" page.
- **Passwords must match** between `nextcloud-server.env` and `nextcloud-postgres.env`.
- **Background jobs.** Nextcloud's default runs them when someone visits. Its docs recommend cron for a real install. I have not set that up.
- **Upgrades go one major version at a time.** The tag is pinned (`35.0.3-apache`); bump it on purpose after a backup.
- **HTTP only.** On a trusted LAN that is acceptable. For remote use put HTTPS in front (see [Remote Access with Tailscale](Remote-Access-with-Tailscale)).

Next: [Backups](Backups).

## 🧩 Add or remove it

```bash
dominara add files       # installs Nextcloud and nothing else you did not choose
dominara remove files    # takes it away; your data is kept unless you say otherwise
```

Its database is reached with `dominara db nextcloud shell` (or `dump`, `reset-password`); the passwords are generated, you never type them. See [Managing your server](Managing-Your-Server).
