<p align="center"><img src="https://raw.githubusercontent.com/stingrayzboy/dominara/main/docs/banner.svg" alt="Dominara. Your domain. Your rules. Self-hosted, self-governed, self-reliant." width="100%"></p>

# 🧭 What is Dominara?

**Dominara turns a spare computer at home into your own private server**: your movies, photos, files and backups, on a machine you own instead of in somebody else's cloud. You run **one command, `dominara`**, answer a few plain questions, and it sets everything up. Later, the same command adds things, fixes things, and **cleanly takes things off again**.

The name comes from *domain*: a space that is yours, and that you govern. This page explains the idea, what it will and will not do, and answers the questions people ask first. For the commands, see [Managing your server](Managing-Your-Server).

![The Dominara guided setup in a terminal: the logo, a look at this computer, and a list of things your server can do](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/wizard-screen.png)
*The guided setup: it looks at your computer, then asks what you want. Nothing is installed until you say so.*

## 🏠 The idea, in three words

| | What it means |
| --- | --- |
| **SELF-HOSTED** | Everything runs **on hardware in your home**. A used mini PC is plenty. Your photos and files are not on anyone else's servers, so nobody can change the price, the terms, or look through them. |
| **SELF-GOVERNED** | **You decide, and Dominara obeys.** You choose the parts you want (modules). Dominara does *only what those modules need* and **nothing you did not ask for**: no extra programs, no hidden updates, no surprises. It shows you the plan first and does nothing until you say yes. |
| **SELF-RELIANT** | You are **never locked in**. It is open source, built on ordinary tools (Ubuntu, Podman, systemd, plain text files you can read), and every step is written down. If Dominara vanished tomorrow your server would keep running, because it is just Linux and containers. And it can take away everything it installed. |

## 🧩 The parts you can pick

Each is a **module**, added or removed on its own. Nothing else comes along.

| You want... | Module | Software | What you get |
| --- | --- | --- | --- |
| Your own Netflix | `media` | [Jellyfin](Jellyfin) | Stream movies, shows and music to phones, TVs and browsers |
| Your own Google Photos | `photos` | [Immich](Immich) | Your phone backs its photos up to *your* server as you take them |
| Your own Google Drive | `files` | [Nextcloud](Nextcloud) | Files, calendar and contacts that sync across your devices |
| To see how it is doing | `monitoring` | [Grafana and Prometheus](Monitoring) | Charts of heat, disk and memory, and a log viewer |
| Your TV as a media box | `settop` | [Kodi](Kodi-TV-Box) | Plug the computer into a TV; works with a USB remote |
| Folders on your network | `nas` | [Samba](Samba-Shares) | Windows and Mac see the server as a drive |
| A web page to manage it | `console` | Cockpit | Updates, disks and a terminal in your browser |
| To reach it away from home | `remote` | [Tailscale](Remote-Access-with-Tailscale) | A private link to your own devices; nothing opened on your router |
| Safety copies | `backup` | restic ([Backups](Backups)) | Nightly, encrypted, restore-tested backups to a USB drive |
| Your own private AI | `ai-server` | [Ollama](Local-AI) | Runs local models on your server; your other devices use them over your network |
| A chat page for it | `ai-client` | [Open WebUI](Local-AI) | A ChatGPT-style page in your browser, pointed at your AI server |

## 🔄 How it works

1. **It looks at your computer** (memory, disk, graphics, network) and tells you, in plain words, what that means. If something must be fixed first (for example the disk is only half used) it says so and offers the fix *before* installing anything.
2. **You tick what you want.** Nothing is ticked that you did not choose.
3. **You see the plan**: what will be installed, where it will live, how much memory it needs, which steps need your administrator password, and which packages will be added. **Nothing happens until you say yes.**
4. **It installs**, then shows **Your turn**: the few things only you can do (create an administrator in the browser, install the phone app), with a tick that turns green when it sees you have done them.
5. **Later**: `dominara add` to add something, `dominara remove` to take something off (your data stays), `dominara repair`, `dominara status`.

## 🤝 What Dominara promises

- **Only what you choose.** Convenient extras (a QR-code tool, Jellyfin updating itself weekly) are *offered*, with the safe answer as the default, never done quietly.
- **The plan first.** `--dry-run` shows the plan and changes nothing.
- **Your data is kept** unless you ask for it to go, type the module's name to confirm, and (if you like) copy it somewhere first.
- **No secrets on show.** Database passwords are generated and never shown or typed; the passwords you choose live only in private files on your server.
- **Open and honest.** Open source only, images from open registries, and a plain list of [what has and has not been tested](Roadmap).

## ❓ Questions people ask

**Do I need to know Linux?** No. You need to be comfortable copying a few commands into a terminal once, to install Ubuntu Server from a USB stick, and to follow on-screen questions. Everything after that is `dominara`.

**What does it cost?** The software is free and open source. You pay for the computer and the electricity (a small PC like this uses far less than a desktop). Remote access uses a free Tailscale account for personal use (check their terms); it is optional.

**Is my data sent anywhere?** No. It stays on your computer. The only things that go over the internet are downloads (Ubuntu packages and the software's container images) and, only if you choose remote access, the connection to your own Tailscale account.

**What if I only want Jellyfin?** Tick only Jellyfin. You get Jellyfin and its folders, and nothing more. Photos, files, databases and the rest are not installed, and nothing is left waiting in the background.

**Can it run AI?** Yes, if you tick it: `ai-server` runs local models and `ai-client` gives you a chat page in the browser. It is opt-in, and the model API has no login of its own, so keep it on your own network. See [Local AI](Local-AI).

**Can I change my mind?** Yes. `dominara add` adds a module later; `dominara remove` takes one off. By default your data is kept, so adding it back picks everything up again.

**What does "cleanly remove" mean?** It shows every step first, then stops and removes the containers, their images and networks, and the packages *Dominara itself* installed (never one that was already on your computer). It never follows a link or touches a mounted drive. If something cannot be removed it says exactly what, why, and the command to do it by hand.

**Does it update itself?** Dominara itself does not, and neither do the programs it installs, unless you say so: their versions are pinned on purpose. (Ubuntu applies its own security updates; that is Ubuntu, not Dominara.) You update Dominara itself by running the install command again (it keeps your settings and data). Jellyfin can optionally update itself every Sunday; the wizard asks, and the answer is no unless you choose yes.

**What if I stop using Dominara?** Your server keeps working: the services are ordinary systemd units and containers, and your data is in plain folders (`~/homeserver`). You can use them by hand, or run `dominara remove` to take everything off.

**Is it safe to put on the internet?** Dominara never does that. It opens nothing on your router, and you should not either (never forward ports to it). The way to reach your server from outside is Tailscale, a private link between your own devices.

**Where do I start?** [The README](https://github.com/stingrayzboy/dominara#readme) has the one-line install. Then [Managing your server](Managing-Your-Server) lists every command.

## 🌱 Help it grow

It is community-run, and it gets better with every machine it meets. A ⭐ on the [repository](https://github.com/stingrayzboy/dominara) helps others find it. Bugs, hardware reports, clearer wording and new modules are welcome: see [CONTRIBUTING](https://github.com/stingrayzboy/dominara/blob/main/CONTRIBUTING.md).
