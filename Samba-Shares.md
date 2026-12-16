![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-services.svg)

# 📁 Samba Shares

> [!NOTE]
> **Verified on the real server (8 December 2026):** five shares listed, restricted to one user, SMB1 off. The `dominara add nas` module is tested on clean VMs.
> Config example: `host/smb.conf.example` in the repo.

## 🎁 What it gives you

Folders you can open from a Mac, Windows PC or Linux machine as if they were local. This is how films and files get onto the box.

| Share | Folder | Size on my server |
| --- | --- | --- |
| Movies, TV, Music, Home Videos | under `~/homeserver/media/` | about 44 GB of movies and 97 GB of TV |
| Shared | `~/homeserver/shared` | about 101 GB |

## 🔒 How it is locked down

- `valid users = <you>` on every share, so there is no guest access.
- Samba's own defaults apply: SMB2 or newer, NTLMv2 logins only. The example file loosens nothing.
- Files are created `0664`, folders `0775`.
- Samba listens on every network interface (ports 139 and 445), like most of this server. That is fine on a home LAN; see the [Network Audit](Network-Audit) before you put the box on a network you do not trust.

## 🛠️ Setup

```bash
dominara add nas      # installs Samba only, creates the share folders, asks for a Samba password
dominara status       # shows the address to connect to
```

The Samba password is separate from your login password. Nothing else is installed with it (no `smbclient`, no disk-health tools; the old manual steps in `host/smb.conf.example` are what the module applies for you). To take it away: `dominara remove nas` (your files stay).

## 🔌 Connect

- **Mac:** Finder, Go, Connect to Server, `smb://<server-ip>`
- **Windows:** File Explorer address bar, `\\<server-ip>`
- **Linux:** `smb://<server-ip>` in your file manager, or `mount -t cifs`

Folders used by Jellyfin are the same ones the shares expose, so copying a film in appears in [Jellyfin](Jellyfin) after a library scan (and in the
[Kodi TV box](Kodi-TV-Box) after Kodi syncs).

## nas commands

**Version check:** These commands are part of [the module CLI update](https://github.com/stingrayzboy/dominara/pull/107). Run `dominara exec` to see what your installed version supports.

```bash
dominara exec nas --help
dominara exec nas shares
dominara exec nas permissions
```

`dominara exec nas check` validates Samba configuration and service state. `shares`,
`connections`, `users`, `permissions` and `storage` inspect share paths,
clients, Samba accounts and local folders. `password` changes your existing
Samba password in a terminal. Choose a permanent whole-disk path from
`disks` for `smart /dev/disk/by-id/ID` when SMART tools are installed.
Service changes affect `smbd` only and can interrupt transfers.

**Command reference.** Add one entry below after `dominara exec nas`. Replace uppercase placeholders with your values. Square brackets mark optional arguments; a vertical bar separates choices.

| Command | What it does |
| --- | --- |
| `shares` | Show Samba share paths. |
| `connections` | Show active share connections. |
| `users` | List Samba accounts. |
| `check` | Validate the configuration and check smbd. |
| `permissions` | Show shared folder owners and modes. |
| `storage` | Measure shared folders. |
| `disks` | List devices with permanent IDs. |
| `smart /dev/disk/by-id/ID` | Read SMART health for a whole disk from disks. |
| `password` | change your own Samba password interactively |
| `status` | Inspect systemd state. |
| `logs [--lines N] [--since TIME] [--errors] [--follow]` | Read recent logs. Quote times such as "1 hour ago". Press Ctrl+C to stop following. |
| `start \| stop \| restart [--dry-run]` | Preview affected services with --dry-run. Applying requires typed confirmation and can interrupt users. |

[All service manuals](Features#service-command-manuals) · [Server commands](Managing-Your-Server)
