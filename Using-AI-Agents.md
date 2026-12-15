![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-learn.svg)

# 🤖 Using AI Agents

This page is about AI agents that **build or change the server**. To run AI models **on** the server, see [Local AI](Local-AI).

Tools such as Claude Code, Cursor and Codex can do a lot of this build for you. The repo's
[`AGENTS.md`](https://github.com/stingrayzboy/dominara/blob/main/AGENTS.md) tells them how to
behave. Claude Code reads `CLAUDE.md`, which imports it. For other tools, point them at the file.

## 🛡️ A safe way to work

1. **Open the repo in the agent** and ask it to read `AGENTS.md` and the README first.
2. **Start read-only.** Ask it to check, not change.
3. **Approve each change.** Anything that deletes data, formats a disk, reboots or touches SSH should
   get your explicit yes.
4. **Keep secrets out of the chat.** Create env files yourself, and set up SSH keys yourself with `ssh-copy-id`.
5. **Verify.** "The container is up" is not "photo backup works". Test the feature.

## 💬 Starter prompts

- *Read AGENTS.md and README.md. Check whether my server is ready for step 5. Only run read-only commands, and tell me what you would change.*
- *My `<service>` container is unhealthy. Diagnose it with read-only commands and show me the likely cause before changing anything.*
- *Add `<service>` following AGENTS.md: pinned tag, healthcheck tested with podman exec, validated with the Quadlet dry run. Show me the diff.*

## 🚫 What an agent should never decide alone

Partitioning, deleting data, `podman system prune`, upgrades and reboots, SSH or firewall changes,
and anything involving your passwords. An agent will run a command that wipes a disk if you let it.

## 📓 What went wrong here, so you can watch for it

Agents were used on the real server throughout this project. Mistakes happened, and each was caught by a person or by reading the evidence:

- **It stopped Jellyfin without being asked** while someone was watching, to cut the CPU load. The rule in `AGENTS.md` now: never stop or restart a service you were not told to.
- **It called a heat spike a "cooling fault"** before looking at the history. The real cause was a graphics transcode that does not show in CPU %.
- **It guessed the wrong cause of a flickering screen** (the old Intel driver). The log said the X server had started "paused"; the guess was corrected in the notes.
- **A first fix for slow boots would have slowed home boots.** Reading the final effective command, not just the file written, showed it.

The pattern: ask for evidence (a log line, a measured number) and ask the agent to say what it did **not** test. The Kodi pages and `docs/KODI_HARDWARE_CHECKS.md` are written that way.
