![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-learn.svg)

# 🏗️ Architecture: how Dominara is put together

> [!NOTE]
> **Status (15 December 2026):** this describes the code in the repository today. If this page and the code disagree, the code wins; fix this page.

Dominara is a guided setup and one command that turn a plain Ubuntu server into a set of self-managed services. It is **not** a daemon or a platform that runs your apps: the apps are ordinary rootless Podman containers described by Quadlet files, and systemd supervises them. Dominara is the layer that decides what to install, describes it, checks it and can remove it again.

## 🥞 The layers

```text
scripts/dominara            the one command: status, add, remove, repair,
                            next, hardware, exec, apply, db, probe, module
  lib/wizard.sh             the screens: ask and show, never act
scripts/module.sh           the engine: select, install, repair, remove,
                            status, adopt, receipts
  lib/modules.sh            read manifests; what is installed
  lib/lifecycle.sh          removal (the riskiest code)
scripts/bootstrap.sh        apply: folders, owners, configs, units,
                            secrets, start, check
  lib/config.sh             read settings (never source them)
  lib/render.sh             settings -> generated drop-ins
quadlet/*.container         the units systemd runs through Podman
modules/<id>/               one folder per capability
```

Two habits hold the design together:

- **The screens never act.** Every button goes through the tested engine, so the risky code exists once and the screens stay thin.
- **Engine first, screens later.** Removal was built and tested before anything pretty depended on it.

## 🧩 Modules: what the server can do

A module is a folder `modules/<id>/` with a manifest (`module.conf`) and a `next-steps.txt`. The manifest says what it owns: units, folders, secrets, ports, **data paths** (kept when removed), **config paths** (always removed), shared data, how to detect it on a hand-built server, and for system modules the installer, packages, root-owned files, accounts and what must never be deleted.

`scripts/module.sh select` chooses modules, `install`/`repair` add them, `remove` takes them off, `status` shows reality. A unit belongs to exactly one module; `REQUIRES=` pulls another module in (the TV box needs media). `bootstrap.sh` installs only the chosen modules' units.

## 🧾 Receipts: how the engine knows what is its own

Installing a module records a **receipt** in `~/.config/homeserver/receipts/<id>.receipt`: the units, drop-ins, images, networks, folders, secret files, timers and packages. Removal (and only removal) uses it as a boundary: it never touches a file a manifest or receipt does not name. An *inferred* receipt (from a server built by hand) cannot prove which packages were ours, so removal asks before touching them. An interrupted removal leaves `removing/<id>.state`; running it again finishes. A module taken off with its settings kept leaves `removed/<id>`, so it does not look installed.

## ⚙️ Settings: data, never code

Every number the scripts use is a setting. `config/<group>.example.conf` is both the defaults and the schema; files are **parsed against a strict pattern, never sourced or evaluated**. Layers, later winning:

```text
defaults  <  wizard  <  this machine  <  this checkout  <  the environment
```

`scripts/render-units.sh` turns a setting that differs from git into a small **marked drop-in** next to the unit or timer. That is how a port, an exposure, a memory limit or a schedule reaches a unit without templating the whole file. `dominara apply` runs `bootstrap.sh`, which writes them and starts what changed. Details: [Settings](Settings).

## 🐳 Units: Quadlet over systemd over Podman

Each service is a `quadlet/<name>.container` file (plus `*.network` files). systemd's Podman generator turns it into a user service; systemd starts, orders, restarts, logs and health-gates it. There is no root daemon and no container manager of its own. `dominara` uses `systemctl --user`; rootless services need **linger** to start at boot. Why this instead of Docker Compose: [Design decisions](Design-Decisions) and [Why Podman and Quadlet](Why-Podman-and-Quadlet).

## 💾 Where the data lives

| Path | What | Kept on removal? |
| --- | --- | --- |
| `~/homeserver/media`, `data`, `appdata` | Your media, photos, files, databases, passwords, AI models | Yes, unless you delete it |
| `~/homelab/monitoring` | Prometheus, Grafana, Loki data and config copies | Data yes; config copies no |
| `~/homeserver/appdata/backup` | The backup encryption password | **Always** |
| `~/.config/containers/systemd` | Unit files and generated drop-ins | Removed with the module |
| `~/.config/homeserver` | Settings, receipts, markers, logs | Machine-wide, kept |

## 🔒 The security model

- **Rootless containers**, no Docker socket, no root daemon. The one root-level unit is the SMART exporter, because reading disk health needs the raw device.
- **Secrets stay private**: env files are mode 600, git-ignored, never printed or put on a command line. The repo holds only `*.env.example` with `CHANGE_ME`.
- **No router ports.** Remote access is Tailscale, a private encrypted link between your devices.
- **Removal is bounded** by manifests and receipts, never follows a link or crosses a mount, and keeps data by default.
- **The AI API has no login of its own** on the owner's LAN: the network boundary is the trust boundary, so never forward port 11434. See [Local AI](Local-AI).

## 🗂️ The repository in one screen

| Path | What |
| --- | --- |
| `scripts/dominara`, `lib/wizard.sh`, `scripts/wizard.sh` | the command and its screens |
| `scripts/module.sh`, `lib/modules.sh`, `lib/lifecycle.sh` | the module engine and removal |
| `scripts/bootstrap.sh`, `lib/config.sh`, `lib/render.sh`, `scripts/render-units.sh` | applying settings and starting services |
| `quadlet/`, `modules/`, `optional/` | units, module manifests, optional services |
| `scripts/ai-*.sh`, `modules/ai-server`, `modules/ai-client` | local AI |
| `monitoring/`, `host/`, `systemd-user/`, `backup/` | dashboards, host examples, timers, backup scripts |
| `install.sh`, `scripts/make-release.sh`, `VERSION` | the installer and releases |
| `docs/`, `tests/` | design documents and the test suite |

Read next: [Design decisions](Design-Decisions), [Podman and Quadlet](Podman-and-Quadlet), [Settings](Settings), [Managing your server](Managing-Your-Server).
