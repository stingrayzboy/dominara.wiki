![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-learn.svg)

# 🧭 Design decisions: why it is built this way

Every non-obvious choice in Dominara has a reason written down somewhere in [`docs/`](https://github.com/stingrayzboy/dominara/tree/main/docs). This page is the short version: what was chosen, what it replaced, and why. Follow a link for the long argument.

## 🐳 Containers and the operating system

### Podman, not Docker

**Chosen:** Podman, rootless. **Instead of:** Docker with its root daemon. **Because** a container escape should be one user's problem, not root's, and there is no single daemon whose restart stops every service. The command line is nearly identical, and the images are the same. Deep dive: [Why Podman and Quadlet](Why-Podman-and-Quadlet).

### Quadlet, not Compose

**Chosen:** one Quadlet `.container` file per service. **Instead of:** one Compose YAML file for the stack. **Because** systemd is already on the machine and already supervises services: it starts units in order after a power cut, restarts failures, keeps logs in the same journal as the OS, and gates on health. Compose is better for a quick portable stack; a server that must recover alone is where systemd units earn their keep.

### Rootless, with systemd as the supervisor

No always-on root daemon. `systemctl --user` manages the units, and **linger** keeps them running at boot without a login. `podman inspect` showing `RestartPolicy: no` is expected: systemd does the restarting.

### One unit per service, one module per unit

Small files in git mean small, reviewable diffs, and a unit belongs to exactly one module so removal is unambiguous. A module may `REQUIRES=` another (the TV box needs media), but ownership never overlaps.

## ⚙️ Settings

### Flat `KEY=value`, parsed and never sourced

**Chosen:** plain text settings read by Bash itself. **Instead of:** YAML, TOML or JSON. **Because** reading those from Bash needs a parser installed on every server and on the Mac that runs the deploy script, and `source`-ing a config file would let a line in it run code. A strict pattern plus file and line on every error is safer and needs nothing installed.

### Generated drop-ins with a marker

A setting reaches a unit through a small file in `<unit>.container.d/` that starts with a marker line. **Instead of:** templating the whole unit. **Because** the engine can tell its own files from the person's (`10-local.conf`, `20-gpu.conf`), only differences from git are written, and a default install stays byte-identical to the repo.

### The wizard owns its own settings layer

The screens write `~/.config/homeserver/wizard/<group>.conf`, not the person's files. **Because** removing a module must not mean editing a file the person owns, and the person's own settings still win.

## 🧩 Modules and removal

### A module is a folder

`modules/<id>/module.conf` plus units, secrets and next steps. **Instead of:** a hard-coded list in the wizard. **Because** adding a service is adding a folder, and one description drives install, status and removal.

### Receipts bound what removal may touch

**Because** "clean removal" is only safe if it is bounded. The engine touches only paths a manifest or receipt names, refuses to remove a module another installed module needs, never follows a link or crosses a mount, and can finish an interrupted run by running it again.

### Keep data by default

Deleting needs the module's name typed; an optional checked copy comes first. **Because** the worst outcome is losing a family's photos, so the default must be the safe one.

## 🌐 What goes on the network

### Images from `quay.io`, then the project's `ghcr.io`, then `docker.io`

**Because** the project is community-run and open source only, and Docker Hub has drifted from that. A registry switch is only made for the same image (the same `linux/amd64` digest). Still on `docker.io` because nothing else publishes them: Grafana, Loki, Alloy, Nextcloud, PostgreSQL.

### Tailscale, never a router port

**Instead of:** forwarding ports. **Because** remote access should not expose the server to the internet, and Tailscale gives an encrypted link between the owner's devices with nothing opened on the router. The one caveat: whatever is exposed to the LAN is reachable by every device on it.

### The AI API is unauthenticated on the owner's LAN

**Chosen:** Ollama's API on port 11434, no token gateway. **Because** the owner is the only user of this server and needs OpenCode from another device; the network boundary is the trust boundary. Consequences are real: anything on the LAN can use or delete models, and HTTP is not encrypted. Never forward the port; use Tailscale away from home. See [Local AI](Local-AI) and [AI platform](https://github.com/stingrayzboy/dominara/blob/main/docs/AI_PLATFORM.md).

## 🛠️ Engineering

### Pure Bash for the terminal UI

**Instead of:** a Python or Node wizard. **Because** nothing has to be installed first, and it is the same language as the rest of the tooling. It degrades on purpose: no colour, ASCII borders, no emoji, number keys instead of arrows, `--plain` for screen readers.

### Tests on a throwaway Linux machine, with stand-ins

The suite runs with a sandbox home and fake `podman`, `sudo`, `systemctl` and `apt-get`. **Because** a test must never touch the real server, and a fake must model the real thing's quirks. Then each change is run for real on a VM, because almost every phase had a bug the pretend machine could not see.

### Apache-2.0

A permissive licence with an explicit patent grant and a clear contribution clause, so individuals and companies both feel safe using and contributing.
