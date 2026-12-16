# Cockpit web console

Cockpit lets you review disks, updates and login sessions in a browser. See
[Extras](Extras) for setup. Open `https://<server-ip>:9091` on your home
network and sign in with your server account. Port 9090 belongs to Prometheus.

## console commands

**Version check:** These commands are part of [the module CLI update](https://github.com/stingrayzboy/dominara/pull/107). Run `dominara exec` to see what your installed version supports.

```bash
dominara exec console --help
dominara exec console url
dominara exec console check
```

`dominara exec console url` lists candidate IPv4 URLs; choose the address on your home
network. `check` tests socket activation and an unauthenticated local Cockpit
ping. `sessions` lists Cockpit login sessions. Service actions control the
listening socket and do not sign users out.

**Command reference.** Add one entry below after `dominara exec console`. Replace uppercase placeholders with your values. Square brackets mark optional arguments; a vertical bar separates choices.

| Command | What it does |
| --- | --- |
| `url` | show the console address for each local IPv4 address |
| `check` | check socket activation and the local Cockpit ping endpoint |
| `sessions` | list active web console sessions |
| `status` | Inspect systemd state. |
| `logs [--lines N] [--since TIME] [--errors] [--follow]` | Read recent logs. Quote times such as "1 hour ago". Press Ctrl+C to stop following. |
| `start \| stop \| restart [--dry-run]` | Preview affected services with --dry-run. Applying requires typed confirmation and can interrupt users. |

[All service manuals](Features#service-command-manuals) · [Server commands](Managing-Your-Server)
