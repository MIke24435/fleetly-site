# Fleetly website

Static site for fleetlybots.com — three pages, no build step.

- `index.html` → https://fleetlybots.com (waitlist)
- `beta/index.html` → https://beta.fleetlybots.com (beta signup)
- `setup/index.html` → https://setup.fleetlybots.com (AI setup page)
- `labs/index.html` → FleetlyLabs paper page. The main site Worker serves it at `/labs/`. `labs/wrangler.jsonc` is set up so the same files can be served at the fleetlylabs.com root once a Labs Worker is connected and the domain is attached.

Hosted on Cloudflare Workers (Static Assets), deployed from this repo.
