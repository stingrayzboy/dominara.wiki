![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-learn.svg)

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
<summary><b>Something here is wrong.</b></summary>

Open an issue on the repository. Pages say what I verified, and I would rather correct a page than leave it.

</details>
