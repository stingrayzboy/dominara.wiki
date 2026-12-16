![Run it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-ai.svg)

# 🧠 Local AI: AI Server and AI Client

> [!NOTE]
> **Status (15 December 2026):** the two AI modules are built and the repository tests pass. Local inference was verified once on the gaming rig (Ryzen 7 5800X, RTX 3060 Ti). **Not yet verified:** a full Open WebUI conversation and an OpenCode session at the same time, CPU-only inference, and memory use with two large contexts. The model API has **no login**, so read [Keep it safe](#-keep-it-safe) before you turn it on.

Two modules turn the server into a private AI machine, and neither runs unless you choose it:

| Module | What it runs | Address |
| --- | --- | --- |
| **`ai-server`** | [Ollama](https://ollama.com), pinned by digest, serving an OpenAI-compatible API | `http://<server>:11434` |
| **`ai-client`** | [Open WebUI](https://openwebui.com), the chat page | `http://<server>:8080` |

- **`ai-server`** hosts the models. This is the module that wants memory, and optionally an NVIDIA card. It is on an internal Podman network with **no outbound access**: once the model is installed, inference needs no internet.
- **`ai-client`** is the browser interface. It reaches the server through `AI_SERVER_URL`, so it can run on the same machine or on another one (a thin client with a strong inference host elsewhere).
- **OpenCode** (and any other OpenAI-compatible client) connects straight to the server from another device. It stays on your workstation and keeps your repository there; only the prompts go to the server.

## 🧮 Is this computer a good place for AI?

```bash
dominara probe --ai
```

It reads the machine's memory, free video memory, disk and case and says whether AI makes sense here, with a reason and, when it can be upgraded, what to buy first. It is **advice, never a block**: a weak machine gets a warning and you can still install.

- Only **NVIDIA** counts as speeding AI up today: it is the one maker verified here. Other graphics are reported but treated as processor-only, which is much slower.
- The sizes are **planning estimates** for 4-bit models (about 3B parameters 2.5 GB, 8B 6 GB, 14B 10.5 GB, plus working memory for the context), not measurements. Longer context, two requests at once and runtime overhead need more. Real fit and speed need a real run.
- Tested hardware for AI: the AMD Ryzen + NVIDIA RTX machine, once. AMD graphics, Intel Arc and ARM are untested.

## 🚀 Set it up

```bash
dominara add ai-server
dominara exec ai-server list --offline         # the local catalog; nothing is contacted
dominara exec ai-server install qwen3-4b-q4km  # shows source, licence, size and checksum, then downloads and imports
dominara exec ai-server check                  # one real completion, without printing the prompt

dominara add ai-client                         # Open WebUI, on port 8080
```

- The model download is reviewed and checksum-checked. The runtime itself never downloads anything; the file is fetched on the host and imported.
- Open `http://<server>:8080`: the **first account you create is the administrator**, and the page is already pointed at this machine's AI server.
- NVIDIA owners can give the runtime access to the card with `dominara exec ai-server gpu enable`. It explains what it will grant, asks first, and only writes the CDI drop-in after a yes.
- `dominara exec <module> <command>` runs a module's own scripts ([all service manuals](Features#service-command-manuals)). `dominara apply` applies changed settings with `bootstrap.sh`.

## ⚙️ Settings

Change a value in `~/.config/homeserver/<file>.conf`, then run `dominara apply` and restart the service it names.

| Setting | Default | What it does |
| --- | --- | --- |
| `EXPOSE_AI_SERVER` | `lan` | Who can reach the model API: `lan`, `localhost` or `tailscale` |
| `EXPOSE_AI_CLIENT` | `lan` | Who can reach the chat page |
| `PORT_AI_CLIENT` | `8080` | The chat page's port |
| `AI_SERVER_URL` | `http://host.containers.internal:11434` | Which AI server the chat page uses |
| `SVC_AI_RUNTIME_MEMORY_MAX`, `SVC_AI_RUNTIME_CPUS` | empty | Optional cap for the model server; empty means no limit |
| `SVC_AI_CLIENT_MEMORY_MAX` | `2g` | The chat page's memory limit |

The model server's context and concurrency are in `quadlet/ai-runtime.container`: a **32,768-token context**, **two parallel requests** (Open WebUI and OpenCode at once), a quantized KV cache, and **no memory or CPU limit** on purpose. Lower `OLLAMA_CONTEXT_LENGTH` or `OLLAMA_NUM_PARALLEL` there if the machine starts swapping, then run `dominara apply`.

## 🔁 Change the model

- **In Open WebUI:** the model selector in the top bar lists what the server has. Admin settings can also add another Ollama or OpenAI-compatible connection. It cannot download a model while the runtime has no internet access.
- **On the server:** `dominara exec ai-server list` shows the reviewed catalog and live listings; `dominara exec ai-server install <id>` downloads, checks and imports one.
- **What is installed:** `podman exec ai-runtime ollama list`. See the [AI server manual](#ai-server-commands) to preview removal and choose whether to keep the download.
- **Outside the catalog (manual):** put the `.gguf` in `~/homeserver/appdata/ai/models/`, write a `Modelfile` there whose only line is `FROM /root/.ollama/<file>.gguf`, then `podman exec ai-runtime ollama create <name> -f /root/.ollama/Modelfile`. The catalog is the reviewed path; this one asks you to judge the file yourself.
- A bigger model or a longer context needs more memory. If it does not fit, lower the context or the parallel slots, or use a smaller model.

## 💻 Use OpenCode from another device

In OpenCode's provider settings, use:

- **Base URL:** `http://<server>:11434/v1`
- **API key:** any non-empty string (the server does not check one)
- **Model:** `qwen3-4b-q4km`

The repository, tools and edits stay on your device. `EXPOSE_AI_SERVER=lan` (the default) is what lets it connect; use `tailscale` when away from home.

Or download the ready-made config from the AI server:

```bash
curl -fsSL http://<server>:11435/opencode.json -o opencode.json
opencode
```

The endpoint builds the model URL from the address you reached it on, so it works over the LAN or Tailscale, and the file holds no secret.

## 🖥️ Use a server on another machine

The chat page does not have to share a machine with the models:

1. On the server, keep `EXPOSE_AI_SERVER=lan` (or `tailscale`).
2. On the client, set `AI_SERVER_URL=http://<server-address>:11434` in `services.conf`.
3. Run `dominara apply`.

## 🔒 Keep it safe

- The model API on **11434 has no password**: anything that can reach it can use the models or delete them. There is no per-client login in this version.
- Keep it on your home LAN or Tailscale, and **never forward the port through your router**.
- The API is **plain HTTP**, not encrypted. A device on the same network could read prompts in transit. Use the Tailscale address for remote access: Tailscale encrypts the tunnel.
- The config endpoint on **11435** has no login either, but it serves no secret (just the model address).
- Open WebUI (port 8080) has its own login. Its conversations live in `~/homeserver/appdata/ai-client` and are kept when you remove the module unless you delete the data.

## 🚧 What is not included yet

- A Homelab Copilot with tools, and MCP access to the server (#58 to #63). The AI cannot inspect or change the server by itself.
- Separate Copilot and Personal AI identities, sessions and data. Today there is one API and one chat page.
- Per-client quotas, model policies, request rate limits, and TLS for the API.
- A validated Open WebUI + OpenCode session on real hardware.

The design decisions, hardware advice and honest measurements are in [`docs/AI_PLATFORM.md`](https://github.com/stingrayzboy/dominara/blob/main/docs/AI_PLATFORM.md).

## ai-server commands

**Version check:** These commands are part of [the module CLI update](https://github.com/stingrayzboy/dominara/pull/107). Run `dominara exec` to see what your installed version supports.

```bash
dominara exec ai-server --help
dominara exec ai-server list --offline
dominara exec ai-server remove qwen3-4b-q4km --dry-run
```

Use `dominara exec ai-server catalog` for offline choices, `list` for live listings,
`install MODEL` to import and activate, and `use MODEL` to switch. `show MODEL`
reports the installed tag, downloaded file, loaded state and active selection.
`verify MODEL` checks a recorded GGUF. `storage` measures local files. `ps`,
`load MODEL`, `unload MODEL`, `run MODEL`, `benchmark MODEL`, `check [MODEL]`
and `gpu stats` distinguish memory residency, interactive use, a timed sample,
an inference check and NVIDIA usage. GPU access remains opt-in.

Preview `dominara exec ai-server remove MODEL --dry-run` before removing a model.
Check the installed, downloaded, active and loaded states. Offline cleanup
reports runtime state as unknown. A mounted model store or a linked source
blocks deletion. Use an exact local ID (`:latest` is implicit). Unload first. Switch active
models first or specify `--clear-active` to leave no selected model. Confirm
with the displayed ID. Ollama manages its shared layers. The command also
removes the matching verified catalog or newly recorded live GGUF unless
`--keep-download` is set. `--download-only` works with the runtime offline.
Older live files without records are preserved; no conversations are removed.

**Command reference.** Add one entry below after `dominara exec ai-server`. Replace uppercase placeholders with your values. Square brackets mark optional arguments; a vertical bar separates choices.

| Command | What it does |
| --- | --- |
| `list [QUERY] [--offline]` | List local and live models; offline contacts nothing. |
| `install [MODEL]` | Review, download, verify, import and activate a model. |
| `use MODEL` | Switch to an installed model. |
| `check [MODEL]` | Test inference without printing the prompt. |
| `gpu enable\|disable\|status\|stats` | Inspect or change NVIDIA access. |
| `show MODEL` | Inspect download and runtime state. |
| `verify MODEL` | Check the recorded GGUF checksum. |
| `storage` | Measure local files in the container user namespace. |
| `ps` | List loaded models. |
| `load MODEL` | Warm an installed model. |
| `unload MODEL` | Free model memory without deleting files. |
| `run MODEL` | Open an interactive chat. |
| `benchmark MODEL` | Time one fixed prompt. |
| `catalog` | List the reviewed catalog without network requests. |
| `remove MODEL [--keep-download \| --download-only] [--clear-active] [--dry-run]` | Preview first. Confirm the exact model ID to delete. |
| `status` | Inspect systemd state. |
| `logs [--lines N] [--since TIME] [--errors] [--follow]` | Read recent logs. Quote times such as "1 hour ago". Press Ctrl+C to stop following. |
| `start \| stop \| restart [--dry-run]` | Preview affected services with --dry-run. Applying requires typed confirmation and can interrupt users. |

[All service manuals](Features#service-command-manuals) · [Server commands](Managing-Your-Server)

## ai-client commands

**Version check:** These commands are part of [the module CLI update](https://github.com/stingrayzboy/dominara/pull/107). Run `dominara exec` to see what your installed version supports.

```bash
dominara exec ai-client --help
dominara exec ai-client check
dominara exec ai-client models
```

`dominara exec ai-client check` tests Open WebUI readiness (including its database)
and then the container's configured
Ollama endpoint from inside the container. `backend` shows its environment
setting, `models` lists that backend's models and `storage` measures chat
data. These probe the configured server, not per-user permissions or any
extra connections added in the web UI.

**Command reference.** Add one entry below after `dominara exec ai-client`. Replace uppercase placeholders with your values. Square brackets mark optional arguments; a vertical bar separates choices.

| Command | What it does |
| --- | --- |
| `check` | test both the web interface and its connection to Ollama |
| `backend` | show the running container's configured Ollama address |
| `models` | list models available from inside the chat container |
| `storage` | measure the persistent chat data |
| `status` | Inspect systemd state. |
| `logs [--lines N] [--since TIME] [--errors] [--follow]` | Read recent logs. Quote times such as "1 hour ago". Press Ctrl+C to stop following. |
| `start \| stop \| restart [--dry-run]` | Preview affected services with --dry-run. Applying requires typed confirmation and can interrupt users. |

[All service manuals](Features#service-command-manuals) · [Server commands](Managing-Your-Server)
