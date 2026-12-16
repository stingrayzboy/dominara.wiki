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

## files commands

**Version check:** These commands are part of [the module CLI update](https://github.com/stingrayzboy/dominara/pull/107). Run `dominara exec` to see what your installed version supports.

```bash
dominara exec files --help
dominara exec files cron status
dominara exec files scan alice --dry-run
```

`dominara exec files check` runs Nextcloud's own status check. `users`, `apps`,
`storage`, `cron status` and `maintenance status` inspect the installation.
`scan USER` indexes one account; `scan` indexes all accounts. `maintenance
enable` prevents normal access until `maintenance disable`. `repair` runs
Nextcloud's application repair rather than reinstalling a module.

**Command reference.** Add one entry below after `dominara exec files`. Replace uppercase placeholders with your values. Square brackets mark optional arguments; a vertical bar separates choices.

| Command | What it does |
| --- | --- |
| `check` | Run Nextcloud's status check. |
| `users` | List Nextcloud accounts. |
| `apps` | List installed apps. |
| `storage` | Measure files and application data. |
| `cron status` | Show background job mode and last run time. |
| `maintenance status\|enable\|disable [--dry-run]` | Maintenance mode blocks normal access. |
| `scan [USER] [--dry-run]` | Index one user's files, or all files when omitted. |
| `repair [--dry-run]` | Run Nextcloud maintenance:repair. |
| `status` | Inspect systemd state. |
| `logs [--lines N] [--since TIME] [--errors] [--follow]` | Read recent logs. Quote times such as "1 hour ago". Press Ctrl+C to stop following. |
| `start \| stop \| restart [--dry-run]` | Preview affected services with --dry-run. Applying requires typed confirmation and can interrupt users. |

[All service manuals](Features#service-command-manuals) · [Server commands](Managing-Your-Server)
