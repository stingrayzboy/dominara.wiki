![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/dominara/images/banner-services.svg)

# 🌍 Remote Access with Tailscale

> [!NOTE]
> **Verified on the real server (8 December 2026):** Tailscale is running and enabled on the server, with my Mac and my phone on the same account. No router ports
> are forwarded for these services. **Not set up:** `tailscale serve` (HTTPS); the status shows "No serve config".

## 🤔 Why

Tailscale builds a private network between your own devices. You reach `http://homeserver:8096` from anywhere as if you were at home, without exposing anything to
the internet.

## 🛠️ Setup

1. Make a free account at tailscale.com and install the app on your phone and laptop.
2. On the server: `dominara add remote`. It installs Tailscale and prints a sign-in link **and a QR code**: scan it with your phone and approve.
3. Use the machine's Tailscale name or `100.x` address in place of the LAN address; `dominara status` shows both.

> [!NOTE]
> **Verified on a real machine (December 2026):** install and phone sign-in through the guided setup worked. **Not yet verified:** signing out again with `dominara remove remote`, and deleting the machine from the Tailscale admin page afterwards (do the second by hand in the admin console).

## ✅ Good habits

- **Do not forward router ports** for Jellyfin, Immich or Nextcloud. Tailscale makes it unnecessary.
- For HTTPS on these apps, see Tailscale's documentation for `tailscale serve`. I have not set it up.
- Check `tailscale status` to see which devices are connected.
- Cockpit (the web console on port 9091) is also reachable over the Tailscale address; see [Extras](Extras) for the safe way to use it.

## 🧳 When you travel

Away from home, with the box at home, Tailscale is how your phone reaches your library. If you take the **box itself** with you, the [Kodi TV box](Kodi-TV-Box)
plays the library locally with no network at all; Tailscale is only needed to reach the box from other devices.

Related: [Immich](Immich) and [Nextcloud](Nextcloud) both work over the Tailscale address.

## remote commands

**Version check:** These commands are part of [the module CLI update](https://github.com/stingrayzboy/dominara/pull/107). Run `dominara exec` to see what your installed version supports.

```bash
dominara exec remote --help
dominara exec remote check
dominara exec remote ip
```

`dominara exec remote status` checks the daemon; `check` checks Tailscale's connection
state. `ip` shows local addresses and `devices` lists peers. `connect` and
`disconnect` use the installed client. Disconnect at a physical Linux console
with a matching local logind session. SSH, browser terminals and unverified
sessions are refused. Disconnecting keeps the account but makes services
bound to Tailscale unavailable.

**Command reference.** Add one entry below after `dominara exec remote`. Replace uppercase placeholders with your values. Square brackets mark optional arguments; a vertical bar separates choices.

| Command | What it does |
| --- | --- |
| `ip` | Show this host's Tailscale addresses. |
| `devices` | List Tailscale peers. |
| `check` | Check daemon and connection readiness. |
| `connect [--dry-run]` | Reconnect with saved settings. |
| `disconnect [--dry-run]` | Disconnect only from a local Linux console; keep the account. |
| `status` | Inspect systemd state. |
| `logs [--lines N] [--since TIME] [--errors] [--follow]` | Read recent logs. Quote times such as "1 hour ago". Press Ctrl+C to stop following. |

[All service manuals](Features#service-command-manuals) · [Server commands](Managing-Your-Server)
