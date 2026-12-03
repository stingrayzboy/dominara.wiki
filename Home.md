![Home Server](https://raw.githubusercontent.com/stingrayzboy/homeserver/main/docs/banner.svg)

# Home server wiki

Keep your **movies, photos and files on hardware you own**, and reach them from any device. This
wiki goes deeper than the [README](https://github.com/stingrayzboy/homeserver#readme): why each
choice was made, how each service works, and what to do when something breaks.

> **Honest status (3 December 2026).** The services run on my server today, and I have now followed this guide
> **from a clean install on a VM**: it found and fixed seven problems ([report](Clean-Install-Test-Report)). There is
> **no backup running yet** on my own server. The fixed units now run on my real server too ([deploy log](Real-Server-Deploy-Log)). Pages say what I verified and what I did not.

![How it fits together](https://raw.githubusercontent.com/stingrayzboy/homeserver/main/docs/architecture.svg)

## Start here

| If you want to... | Read |
| --- | --- |
| Pick the hardware | [Hardware and Buying Guide](Hardware-and-Buying-Guide) |
| Get hardware video transcoding working (Intel, AMD, NVIDIA, none) | [Hardware Acceleration](Hardware-Acceleration) |
| Install the operating system | [Installing Ubuntu Server](Installing-Ubuntu-Server) |
| Prepare the machine | [Base Setup](Base-Setup) |
| Understand why Podman and Quadlet, not Docker Compose | [Why Podman and Quadlet](Why-Podman-and-Quadlet) |
| Understand how the services are run | [Podman and Quadlet](Podman-and-Quadlet) |
| See which containers use the host network, and why | [Network Audit](Network-Audit) |
| See what happened on my real server | [Real-Server Deploy Log](Real-Server-Deploy-Log) |
| Know Docker and want the Podman equivalents | [Docker to Podman Commands](Docker-to-Podman-Commands) |
| Set up a service | [Jellyfin](Jellyfin) · [Immich](Immich) · [Nextcloud](Nextcloud) · [Samba Shares](Samba-Shares) |
| Watch the server's health | [Monitoring](Monitoring) |
| Reach it away from home | [Remote Access with Tailscale](Remote-Access-with-Tailscale) |
| Not lose your data | [Backups](Backups) |
| Update safely | [Updating and Rollback](Updating-and-Rollback) |
| Fix a problem | [Troubleshooting](Troubleshooting) · [FAQ](FAQ) |
| See what the clean-install test found | [Clean-Install Test Report](Clean-Install-Test-Report) |
| Let an AI agent help | [Using AI Agents](Using-AI-Agents) |
| See what is missing | [Roadmap](Roadmap) |

New words? See the [Glossary](Glossary).
