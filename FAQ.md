# FAQ

**Why Podman and not Docker?**
Podman runs without root and without a central daemon, and Quadlet gives systemd-native units that start in order, restart, and roll back a bad update. Docker works too, but the files here are Quadlet files, so you would rewrite them as a Compose file. The full reasoning, with the trade-offs, is on [Why Podman and Quadlet](Why-Podman-and-Quadlet).

**Can I use a Raspberry Pi or another ARM board?**
Not tested. Images and the Intel transcoding setup differ, and Immich's machine learning wants more memory.

**Is it safe to expose these to the internet?**
Don't. Use [Tailscale](Remote-Access-with-Tailscale). I have not hardened these for public exposure.

**Why only one SSD?**
It is what I started with, and it is the biggest weakness. See [Backups](Backups) and the [Roadmap](Roadmap).

**Will it run on another Linux?**
Probably, if it has a recent Podman with Quadlet support. I have only run Ubuntu 26.04.1 LTS.

**How much does it cost to run?**
I haven't measured power draw or worked out a figure, so I won't guess.

**Can an AI agent set it up for me?**
It can help a lot, with supervision. See [Using AI Agents](Using-AI-Agents).

**Something here is wrong.**
Open an issue on the repository. Pages say what I verified, and I would rather correct a page than leave it.
