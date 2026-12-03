![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-learn.svg)

# 🤖 Using AI Agents

Tools such as Claude Code, Cursor and Codex can do a lot of this build for you. The repo's
[`AGENTS.md`](https://github.com/stingrayzboy/homeserver/blob/main/AGENTS.md) tells them how to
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
