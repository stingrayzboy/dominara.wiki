![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-learn.svg)

> [!TIP]
> Click a question to open its answer.

# ❓ FAQ

<details>
<summary><b>Why Podman and not Docker?</b></summary>

Podman runs without root and without a central daemon, and Quadlet gives systemd-native units that start in order, restart, and roll back a bad update. Docker works too, but the files here are Quadlet files, so you would rewrite them as a Compose file. The full reasoning, with the trade-offs, is on [Why Podman and Quadlet](Why-Podman-and-Quadlet).

</details>

<details>
<summary><b>Can I use a Raspberry Pi or another ARM board?</b></summary>

Not tested. Images and the Intel transcoding setup differ, and Immich's machine learning wants more memory.

</details>

<details>
<summary><b>Is it safe to expose these to the internet?</b></summary>

Don't. Use [Tailscale](Remote-Access-with-Tailscale). I have not hardened these for public exposure.

</details>

<details>
<summary><b>Why only one SSD?</b></summary>

It is what I started with, and it is the biggest weakness. See [Backups](Backups) and the [Roadmap](Roadmap).

</details>

<details>
<summary><b>Will it run on another Linux?</b></summary>

Probably, if it has a recent Podman with Quadlet support. I have only run Ubuntu 26.04.1 LTS.

</details>

<details>
<summary><b>How much does it cost to run?</b></summary>

I haven't measured power draw or worked out a figure, so I won't guess.

</details>

<details>
<summary><b>Can an AI agent set it up for me?</b></summary>

It can help a lot, with supervision. See [Using AI Agents](Using-AI-Agents).

</details>

<details>
<summary><b>Can it run AI?</b></summary>

Yes, if you choose it. `ai-server` runs local models with Ollama, and `ai-client` gives you an Open WebUI chat page; OpenCode and other OpenAI-compatible apps can connect from your own devices. It is opt-in, needs a reasonably capable machine, and the model API has **no login of its own**, so keep it on your LAN or Tailscale. `dominara probe --ai` tells you whether this computer suits it. See [Local AI](Local-AI).

</details>

<details>
<summary><b>Does the AI send my prompts to the cloud?</b></summary>

No. The AI runtime has no outbound network access and there is no cloud fallback: if the model is missing or busy you get an error. The only internet use is the model download you explicitly approve. The API is plain HTTP on your network, so treat the LAN as trusted (or connect through Tailscale).

</details>

<details>
<summary><b>Can I take it travelling and plug it into a TV?</b></summary>

Yes: that is the Kodi TV box mode. With only HDMI plugged in it boots straight into Kodi and plays your Jellyfin library with no network at all (about 30 seconds after the operating system starts, so roughly 45 seconds from pressing the power button, as the firmware takes about 16 of them). The same box is a normal server when it is on your network. See [Kodi TV box](Kodi-TV-Box) for what was measured and what is untested (4K, HDR, a real USB remote).

</details>

<details>
<summary><b>Will my TV's own remote control it?</b></summary>

Possibly, through HDMI-CEC, but not guaranteed: many DisplayPort-to-HDMI adapters do not carry CEC, and some hotel TVs switch it off. It has not been tested on this box yet. The reliable options are a USB keyboard, or a 2.4 GHz USB remote with a small receiver.

</details>

<details>
<summary><b>I have no second computer. How do I fix it?</b></summary>

Plug in a keyboard. With Kodi on screen, **Ctrl+Alt+T** gives a login prompt on a text console, and **Ctrl+Alt+F7** returns to Kodi. Without Kodi, a keyboard on the console login does the same.

</details>

<details>
<summary><b>Does Kodi change how the server works?</b></summary>

No. Jellyfin and the other containers are untouched. Kodi adds one service, about 340 MB of memory while playing, and opens no network ports. With no screen plugged in it just waits. `scripts/setup-kodi.sh --undo` removes it.

</details>

<details>
<summary><b>Something here is wrong.</b></summary>

Open an issue on the repository. Pages say what I verified, and I would rather correct a page than leave it.

</details>
