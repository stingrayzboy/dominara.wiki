![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-services.svg)

# 🧩 Features and services: everything Dominara can run

Dominara is a set of **modules**. Each one is installed, repaired and removed on its own, and you can run any combination: nothing is installed that you did not tick. Later, `dominara add <module>` adds one and `dominara remove <module>` takes it off (your data is kept unless you ask to delete it).

## Service command manuals

**Version check:** These commands are part of [the module CLI update](https://github.com/stingrayzboy/dominara/pull/107). Run `dominara exec` to see what your installed version supports.

Run `dominara exec MODULE --help` for the command list or `dominara exec MODULE VERB --help` for an example. Help also works before installation. Each manual below includes commands for that service, prerequisites and examples.

| Module | Software | What you get | Details | CLI manual |
| --- | --- | --- | --- | --- |
| `media` | Jellyfin | Stream your movies, shows and music to phones, TVs and browsers | [Jellyfin](Jellyfin) | [Commands](Jellyfin#media-commands) |
| `photos` | Immich (+ PostgreSQL, Valkey, machine learning) | Your phone backs its photos up to *your* server | [Immich](Immich) | [Commands](Immich#photos-commands) |
| `files` | Nextcloud (+ PostgreSQL, Valkey) | Files, calendar and contacts that sync across devices | [Nextcloud](Nextcloud) | [Commands](Nextcloud#files-commands) |
| `monitoring` | Prometheus, Grafana, Loki, Alloy, node-exporter | Charts of heat, disk and memory, and a log viewer | [Monitoring](Monitoring) | [Commands](Monitoring#monitoring-commands) |
| `settop` | Kodi | Plug the computer into a TV and use it as a media box | [Kodi TV box](Kodi-TV-Box) | [Commands](Kodi-TV-Box#settop-commands) |
| `nas` | Samba | Windows and Mac see the server as a drive | [Samba shares](Samba-Shares) | [Commands](Samba-Shares#nas-commands) |
| `console` | Cockpit | Updates, disks and a terminal, in your browser | [Cockpit](Cockpit) | [Commands](Cockpit#console-commands) |
| `remote` | Tailscale | A private link to your own devices, nothing opened on your router | [Remote access](Remote-Access-with-Tailscale) | [Commands](Remote-Access-with-Tailscale#remote-commands) |
| `backup` | restic | Nightly, encrypted, restore-tested backups to a USB drive | [Backups](Backups) | [Commands](Backups#backup-commands) |
| `ai-server` | Ollama | Runs local AI models; other devices use them over your network | [Local AI](Local-AI) | [Commands](Local-AI#ai-server-commands) |
| `ai-client` | Open WebUI | A ChatGPT-style chat page, pointed at your AI server | [Local AI](Local-AI) | [Commands](Local-AI#ai-client-commands) |

## 🧱 What a module is

- **A folder with a manifest** (`modules/<id>/module.conf`): what it owns (units, folders, secrets, ports), where its data lives, and how to remove it cleanly.
- **Two kinds.** A *container* module runs Podman services (Jellyfin, Immich, ...). A *system* module installs Ubuntu packages and system files (Samba, Cockpit, Kodi, Tailscale, the backup timers).
- **A next-steps list** (`next-steps.txt`): what only you can do in a browser or on a phone, with live ticks where the server can check.
- **Its own data rules.** Removing a module keeps your data by default; deleting it needs a typed confirmation. The engine removes only what the manifest or a receipt names.

## 🚫 What Dominara is not

- **Not a way to publish websites to the world.** It never opens a port on your router; remote access is Tailscale.
- **Not a backup strategy on its own.** One copy on a USB drive in the same room is not enough: the backup module is the start, not the whole answer.
- **Not a cloud AI.** The AI runtime has no outbound access and there is no hosted fallback.
- **Not a turnkey replacement for knowing your machine.** It asks before it changes something and shows the plan first.

## 👀 How it feels to use

1. The guided setup looks at the machine and asks what you want.
2. It shows the plan: what, where, how much memory, which steps need your administrator password.
3. It installs only that, then shows **Your turn** (create the Jellyfin admin, install the phone app, ...).
4. Later, `dominara status`, `add`, `remove`, `repair`, `next`, `exec`, `apply` and `db` manage it. See [Managing your server](Managing-Your-Server).

Curious how the pieces fit together? [Architecture](Architecture). Want the reasoning behind the tools? [Design decisions](Design-Decisions).
