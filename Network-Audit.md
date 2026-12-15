![Understand it](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-learn.svg)

# 🔒 Network Audit: Which Containers Use the Host Network

> [!NOTE]
> **Historic page.** This is a dated record from 3 to 8 December 2026, before the guided `dominara` setup and the rename from "Home Server". Commands and names are kept as they were; for today's way of doing things see [Managing your server](Managing-Your-Server). The AI modules (ports 11434 and 8080) came later and are not in the tables here: see [Local AI](Local-AI).

> [!NOTE]
> **Verified (3 December 2026; the listener table at the end was re-read on 8 December):** the audit of my real server was read-only. The fixes were tested on a clean test VM running the same
> Ubuntu and Podman 5.7.0 ([report](Clean-Install-Test-Report)) and then **applied to my real server** ([deploy log](Real-Server-Deploy-Log)).

## ❓ The question

![Host network versus own network, per container](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/network-modes.svg)


`Network=host` puts a container directly on the machine's network: no isolation, and every port it opens is a host port. Some containers
need that. Most don't. This page records which is which, with the evidence.

## 🔍 The audit

| Container | Mode | Sockets it opened on the host | Verdict |
| --- | --- | --- | --- |
| node-exporter | host | `*:9100` | **Needed.** It exists to report the host's network, disk and CPU. In its own network it would report the container's. |
| Prometheus | host | `*:9090` | **Needed, for now.** It scrapes the SMART exporter on `127.0.0.1:9633`. |
| Grafana | host | `*:3000` | **Not needed.** One web port. |
| Jellyfin | host | `0.0.0.0:8096`, `udp 0.0.0.0:7359` | **Not needed.** See below. |
| Loki and Alloy | own `monitoring` network | Loki and Alloy answer only on `127.0.0.1` (for Prometheus's scrape); Grafana reaches Loki by name over the private network | **Fine.** Grafana moved onto that network too |
| The other seven | own networks | only their published ports | Already fine |

### 🎬 Jellyfin: what did the host network buy?

My real server's Jellyfin config says `EnableUPnP` is **false**, no DLNA plugin is installed, and the only host-level extra is
`AutoDiscovery` (UDP 7359), which lets Jellyfin apps on the LAN find the server without typing an address.

Moved to its own network with `PublishPort=8096:8096` and `PublishPort=7359:7359/udp`, on the test VM:

| Check | Result |
| --- | --- |
| Web UI and `/health` from another machine | 200 |
| Discovery, sent directly to the server | Correct JSON reply (address, id, name) |
| **Discovery, sent as a real LAN broadcast** | Correct reply: apps will still find it |
| Client address seen inside the container | The real LAN address (for example `192.168.1.50`, the address of the computer you browse from), so Jellyfin still tells local from remote clients correctly |
| Outage while it restarted | About 5 seconds |

Not exercised: DLNA (not used here), and hardware transcoding (a VM has no GPU, and the device mapping doesn't depend on the network mode).

### 📊 Grafana: the one thing that breaks

On the host network Grafana reaches Prometheus at `localhost:9090`. Off it, `localhost` is Grafana's own container, so the data source goes red
(`dial tcp 127.0.0.1:9090: connection refused`; I saw it). The fix is to use `http://host.containers.internal:9090`.

For an **existing** Grafana, update the data source in place so its identity (uid) is kept and dashboards carry on working:

```bash
curl -u admin:<password> http://localhost:3000/api/datasources            # note the uid
curl -u admin:<password> -H 'Content-Type: application/json' -X PUT \
  http://localhost:3000/api/datasources/uid/<uid> \
  -d '{"name":"prometheus","type":"prometheus","uid":"<uid>","url":"http://host.containers.internal:9090","access":"proxy","isDefault":true}'
```

Tested: uid unchanged, health OK, and a query through Grafana returned all three targets (`node`, `prometheus`, `smartctl`) as up. My real server has
two dashboards. They were not opened right after the change, but later the same day Grafana was viewed in a browser, and every panel of the new Performance dashboard showed live data through this data source.

### 🖥️ On the real server

Same result as the VM, plus things the VM couldn't show: the Intel GPU is still inside the Jellyfin container (`vainfo` lists the iHD driver and a hardware H.264
encode ran at about 21x real time), Prometheus reports the real SMART exporter as up, and both existing dashboards were still listed after the data source
was repointed (and later worked in a browser). Discovery was confirmed by sending to the server's own address; a LAN broadcast also reaches any other Jellyfin, such as the test VM.

### 🪤 One quirk: `localhost` on the server itself

With Jellyfin off the host network, `curl localhost:8096` **on the server** fails, while `127.0.0.1:8096` and the LAN address work. `localhost` resolves to IPv6
`::1` first. Podman 5.7's pasta publishes the port on IPv6 too and forwards it to Jellyfin, whose own `EnableIPv6` setting is false, so the connection is accepted and
then **reset**, and `curl` does not fall back to IPv4. (Before, Jellyfin on the host network listened on IPv4 only, so `::1` was refused cleanly and clients fell back.)
Devices on the network are unaffected.

- **Does not help:** pinning the port with `PublishPort=0.0.0.0:8096:8096`. Podman 5.7 still starts pasta with an unpinned `-t 8096-8096:8096-8096`. I tried it and it did nothing.
- **Works (tested on the VM):** set `EnableIPv6` to `true` in Jellyfin's network settings. `localhost` then answers 200 and LAN discovery still works.
- **Or:** use `127.0.0.1`. I have not changed Jellyfin's setting on my server.

### 📈 Prometheus: why it stays on the host network

From a container on its own network, `host.containers.internal` reaches host services listening on **all** interfaces (node-exporter on 9100 and
Prometheus on 9090 both answered) but **not** services bound to the host's loopback. The SMART exporter is bound to `127.0.0.1:9633` on purpose,
so a Prometheus on its own network gets `connection refused`.

The alternatives, none of which I took:

- Widen the exporter to all interfaces: puts SMART metrics on the LAN, which trades one exposure for another.
- Give Prometheus pasta's loopback mapping: works in principle, but I did not test it and it complicates the units.

Prometheus's host network is therefore **kept deliberately**, with a comment in the unit saying why.

## 🧰 How to audit your own

```bash
podman inspect --format '{{.Name}} {{.HostConfig.NetworkMode}}' $(podman ps -q)   # rootless containers
sudo podman ps --format '{{.Names}}'                                                # root-level ones, separately
grep -l '^Network=host' quadlet/*.container                                        # which units ask for it
ss -tulnp | grep -E ':(<port>)'                                                     # who actually holds a port
```

A rootless container on its own network shows its published ports held by `pasta` in `ss -tulnp`, not by the application.

## 📏 Rules this audit produced

- `Network=host` needs a written reason in the unit.
- A container on its own network reaches the host at `host.containers.internal`, never at `localhost`, and never at a loopback-only service.
- Moving a container off the host network breaks every setting that says `localhost`: check data sources, URLs and health checks. Test both `localhost` and `127.0.0.1` afterwards.

See also [Podman and Quadlet](Podman-and-Quadlet) and [Monitoring](Monitoring).

## 📡 What answers on the network today (8 December 2026)

Read from the real server (`ss`), apart from addresses that only exist on the loopback or Tailscale interfaces:

| Port | What | Reachable from |
| --- | --- | --- |
| 22 | SSH | the LAN (password logins still on) |
| 139, 445 | Samba | the LAN |
| 2283 | Immich | the LAN |
| 3000 | Grafana | the LAN |
| 8081 | Nextcloud | the LAN |
| 8096 and UDP 7359 | Jellyfin and its discovery broadcast | the LAN |
| 9090 | Prometheus | the LAN |
| 9091 | Cockpit (a root-capable console) | the LAN and Tailscale |
| 9100 | node-exporter | the LAN |
| UDP 41641 | Tailscale's own port | Tailscale peers |

There is **no firewall on a stock Ubuntu Server**, so a home router is the only thing keeping these private. That is fine at home. It is why you should not forward any of these ports on your router, and why a box taken onto a network you do not trust is exposed to everyone on it.

**The Kodi TV box adds no ports.** Its three network features (WS-Discovery, Zeroconf and the EventServer) are switched off; the earlier test VM showed Kodi opening UDP 3702 and a local control socket before they were. In **travel mode** (HDMI only, no Ethernet) nothing can reach the box at all, which is the safest way to run it. A firewall script for untrusted networks was written and then dropped from the project, because the box is meant to travel with no network attached.
