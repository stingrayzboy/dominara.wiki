![The services](https://raw.githubusercontent.com/wiki/stingrayzboy/homeserver/images/banner-services.svg)

# 🌍 Remote Access with Tailscale

> [!NOTE]
> **Verified on the real server (8 December 2026):** Tailscale is running and enabled on the server, with my Mac and my phone on the same account. No router ports
> are forwarded for these services. **Not set up:** `tailscale serve` (HTTPS); the status shows "No serve config".

## 🤔 Why

Tailscale builds a private network between your own devices. You reach `http://homeserver:8096` from anywhere as if you were at home, without exposing anything to
the internet.

## 🛠️ Setup

1. Make a free account at tailscale.com.
2. On the server, install it from tailscale.com/download/linux, then `sudo tailscale up` and sign in.
3. Install the Tailscale app on each phone and laptop and sign in to the same account.
4. Use the machine's Tailscale name or `100.x` address in place of the LAN address.

## ✅ Good habits

- **Do not forward router ports** for Jellyfin, Immich or Nextcloud. Tailscale makes it unnecessary.
- For HTTPS on these apps, see Tailscale's documentation for `tailscale serve`. I have not set it up.
- Check `tailscale status` to see which devices are connected.
- Cockpit (the web console on port 9091) is also reachable over the Tailscale address; see [Extras](Extras) for the safe way to use it.

## 🧳 When you travel

Away from home, with the box at home, Tailscale is how your phone reaches your library. If you take the **box itself** with you, the [Kodi TV box](Kodi-TV-Box)
plays the library locally with no network at all; Tailscale is only needed to reach the box from other devices.

Related: [Immich](Immich) and [Nextcloud](Nextcloud) both work over the Tailscale address.
