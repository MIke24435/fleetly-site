# Fleetly website

Static site for fleetlybots.com — three pages, no build step.

- `index.html` → https://fleetlybots.com (waitlist)
- `beta/index.html` → https://beta.fleetlybots.com (beta signup)
- `setup/index.html` → https://setup.fleetlybots.com (AI setup page)
- `labs/index.html` → https://fleetlylabs.com (FleetlyLabs landing). Paper F-2026-004 is at `/papers/f-2026-004/`. The Labs Worker serves this folder at the fleetlylabs.com root. The main site Worker does not publish `/labs/`.

Hosted on Cloudflare Workers (Static Assets), deployed from this repo.
