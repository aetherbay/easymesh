# Phase 4 — Internal Portal & Observability (Optional)

Once Phases 1–3 are verified, you can add a clean home dashboard at `http://mymesh.arpa` (e.g., **Sun-Panel** or **Homepage**) that gives you:

- One-click cards for every internal app (`*.mymesh.arpa`) and daily bookmark
- Live mesh device online status (querying EasyTier peers + WireGuard latest handshakes)
- Aggregated proxy provider traffic quota & expiry bars (parsed from `Subscription-Userinfo`)

Bind the portal container to `127.0.0.1:3002` on your cloud relay and expose it exclusively through Caddy on `10.88.0.1` / `10.88.2.1`.
