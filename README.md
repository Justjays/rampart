# Rampart

A free personal finance app that plans your money paycheck by paycheck. It runs in the browser and keeps your data on your own device.

## What's here

| Folder | What it is | Where it goes |
| --- | --- | --- |
| `site/` | The app: one self-contained `index.html`, plus its offline worker, icons and hosting headers | Cloudflare Pages project `rampart` (production branch `Rampart`) |
| `relay/` | The optional sync relay. It only ever stores locked (encrypted) copies | Cloudflare Workers, `rampart-relay` |
| `tools/build.py` | Refreshes the app's security stamp after edits | Run locally before committing |

## How updates go live

Pushing to `main` deploys automatically through GitHub Actions:

- A change under `site/` publishes the app (`.github/workflows/deploy-site.yml`).
- A change under `relay/` publishes the relay (`.github/workflows/deploy-relay.yml`).

Both use two repository secrets: `CLOUDFLARE_API_TOKEN` (permissions: Cloudflare Pages Write, Workers Scripts Write, Account Settings Read) and `CLOUDFLARE_ACCOUNT_ID`. Either workflow can also be run by hand from the Actions tab.

**After editing `site/index.html`, always run `python3 tools/build.py`.** The page only runs a script whose hash matches its security policy. The site workflow checks this and refuses to deploy a stale stamp.
