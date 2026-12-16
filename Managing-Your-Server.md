# 🛠️ Managing your server: the `dominara` command

Everything you do after the first setup is one command, `dominara`. (The product and the command are named in one file, `brand.conf`, so the name can change without a rewrite; the folders and units that already exist on machines keep their older names.)

> **Status (13 December 2026):** built and run end to end on clean test VMs and then on a real machine by its owner (setup, adding and removing modules, the phone sign-in for Tailscale). **Not yet verified:** signing Tailscale out again, a trial by someone who has never used a terminal. The one-line installer installs the latest published release. See [Roadmap](Roadmap).

![The Dominara guided setup in a terminal: the logo, a look at this computer, and a list of things your server can do](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/wizard-screen.png)
*The guided setup: it looks at your computer, then asks what you want. Nothing is installed until you say so.*

## The commands

| Command | What it does |
| --- | --- |
| `dominara` | the guided setup on a new server; **your server today** on one that is already set up |
| `dominara status` | what is installed and running, where it came from, the address of each service |
| `dominara next` | **what is left for you to do**, with ticks the server checks live; saved as `~/SERVER-NEXT-STEPS.txt`; a QR code for your phone if `qrencode` is installed |
| `dominara add [module]` | add something later (a list to tick when you name none) |
| `dominara remove [module]` | take something off; **data is kept unless you ask**; deleting needs the module's name typed |
| `dominara hardware` | **set up what this computer's hardware can do** for what you installed: the NVIDIA card for Jellyfin (driver, container toolkit, hardware video) and disk health in Grafana. The wizard offers it by itself; it always asks first, and says when a restart is needed. After the restart, the next `dominara` finishes the job (Jellyfin gets the card, the NVIDIA dashboards are used) |
| `dominara repair` | start what is installed but not running |
| `dominara apply` | apply your settings and module choice: folders, units, configs, passwords, then start (`--no-start`, `--no-secrets`, `--address IP`) |
| `dominara exec <module> <command>` | [Command manuals for all 11 services](Features#service-command-manuals) |
| `dominara db immich\|nextcloud shell\|dump\|reset-password` | the way into the databases |
| `dominara probe [--ai]` | what this computer is and what the server should do about it; `--ai` also says whether it suits AI and what to buy first |
| `dominara module ...` | the engine underneath, every option |

**Version check:** These commands are part of [the module CLI update](https://github.com/stingrayzboy/dominara/pull/107). Run `dominara exec` to see what your installed version supports. For `exec`, use only options shown in the command’s help. Screen flags do not skip typed confirmations.

Options on the screens: `--plain` (no colour or boxes: screen readers, slow links), `--dry-run` (the plan only), `--yes` (do not ask to confirm).

## The guided setup

It **looks at your computer** (memory, disk, graphics, network, ports) and says what that means in plain words; asks what you want the server to do; shows **the plan** (what, where, how much memory, and the administrator steps); and **does nothing until you say yes**. It stops, changing nothing, if something must be fixed first (not enough disk, a port already in use). Then it installs and ends with **Your turn**.

The hardware step is a probe and a set of rules, tested against saved copies of more than twenty machines. For example: under about 8 GB of memory the photo recognition is left out; Intel graphics are used for video; Intel's low-power encoder is offered where the processor supports it and it is off (it kept a real server about 8 degrees cooler); NVIDIA is explained and left out; Wi-Fi only gets a warning. Anything it cannot tell is shown as **unknown**, never guessed.

## Your turn

`dominara next` lists, per installed module, the few things only you can do in a browser or on a phone (create Jellyfin's administrator, sign in to Nextcloud, install the apps), with a tick that turns green when the server sees it done: Jellyfin's first-run wizard, Immich's administrator, Nextcloud installed, Grafana healthy, Cockpit answering, Tailscale running. Where the server cannot tell, the line says **"I cannot check this one: tick it yourself"**.

## Taking things off

`dominara remove photos` shows every step first. It stops and removes the containers, their unit files, images and old image layers (an image another module uses is kept) and networks; **keeps your data**; never follows a link or crosses a mounted drive; refuses to remove something another installed module needs; and removes **only packages this project installed** (a server built before receipts asks for `--remove-packages`). Deleting data needs `--delete-data` and the module's name typed, and can copy the data somewhere first (`--copy-to`). If it is interrupted, run it again and it finishes. **The backup drive, its repository and the encryption password file are never touched.** Every module can be removed this way, container or system.

## Remote access (Tailscale)

`dominara add remote` explains itself on a screen of its own and defaults to no. It adds Tailscale's own package source, installs it, and signs in **with your phone** (a link and a QR code): no key or password is ever typed or stored; public sharing (Funnel), exit nodes and subnet routing stay off. Removing it goes in a fixed order: refuse if you are connected through it right now, sign out then turn it off, hand services back to your home network (a setting in your own file is reported, never edited), remove the package, then **you delete the machine from your Tailscale admin page** (signing out does not remove its entry; the removal tells you the name).

## The databases

Immich's and Nextcloud's database passwords are generated and never shown. `dominara db <name> shell` opens a database prompt; `dump` writes a private copy (mode 600); `reset-password` changes the password everywhere it lives and proves it works. For Nextcloud that includes **its own copy in `config.php` and its own database login**: changing only the files breaks it (found the hard way on a real server). Never change a password by editing a file.

## Getting it

```bash
sudo apt update && sudo apt install -y git
git clone https://github.com/stingrayzboy/dominara.git ~/homeserver-config && cd ~/homeserver-config
scripts/install-command.sh && ~/.local/bin/dominara
```

A release installer (`wget -qO- .../install.sh | bash`) that checks its download against a checksum exists in the repo, and the one-line installer installs the latest published release.

Design, reasons and what was found by running each phase for real: [`docs/WIZARD_PLAN.md`](https://github.com/stingrayzboy/dominara/blob/main/docs/WIZARD_PLAN.md) and [`docs/PROJECT_CONTEXT.md`](https://github.com/stingrayzboy/dominara/blob/main/docs/PROJECT_CONTEXT.md). Want to help? [Contributing](https://github.com/stingrayzboy/dominara/blob/main/CONTRIBUTING.md), and a ⭐ on the repo helps others find it.
