# Contributing

Thanks for wanting to help. Rampart is small on purpose: one HTML file, no build tools, no frameworks, no servers that hold anyone's data.

## What's where

| Path | What it is |
| --- | --- |
| `site/index.html` | **The whole app**: markup, styles and script in one self-contained file |
| `site/sw.js` | The offline worker. It caches the app so it opens without internet |
| `site/manifest.webmanifest`, `site/icon-*.png` | What makes Rampart installable, plus its icons |
| `site/_headers` | Security headers for the hosting (no framing, no sniffing, strict referrer) |
| `relay/` | The optional sync relay (a Cloudflare Worker). It stores only locked copies |
| `tools/build.py` | Refreshes the app's security stamp. **Run it after every edit to `site/index.html`** |
| `docs/` | The user guide |
| `.github/workflows/` | Automatic deploys |

## Making a change to the app

1. Edit `site/index.html`.
2. Run:
   ```
   python3 tools/build.py
   ```
   The page's Content-Security-Policy only allows the app's own script, matched by its SHA-256 hash. If you skip this step, the app shows a blank page. The script also updates the build stamp the app uses to tell people a new version is ready.
3. Test it. Open the file through a local web server rather than by double-clicking, so the service worker and storage behave like the real site:
   ```
   cd site && python3 -m http.server 8080
   ```
   Then open <http://localhost:8080>. **Test on a phone-sized window too.** Mobile is the main way people use Rampart. Check that nothing scrolls sideways.
4. If you change cached files or ship a release, bump `CACHE` in `site/sw.js` (for example, `rampart-1-3` → `rampart-1-4`) so phones pick up the new version.

## How deploys work

Pushing to `main` deploys automatically through GitHub Actions:

- A change under `site/` publishes the app to Cloudflare Pages (`deploy-site.yml`). It first runs `python3 tools/build.py --check` and refuses to publish a stale security stamp.
- A change under `relay/` publishes the relay (`deploy-relay.yml`).

Both use two repository secrets, `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`. Secrets live only in GitHub's settings and never in the code. Either workflow can also be run by hand from the **Actions** tab.

## Ground rules

- **Data stays on the device.** No analytics, no third-party scripts, no fonts or images loaded from other sites, no network calls except the user's own sync relay.
- **No linked bank accounts.** Bank data comes in only from files the user downloads.
- **New features start in Labs.** Labs (`LAB_FEATURES` / `LAB_GROUPS` in the script) is where experimental features live until they've had a couple of weeks of real use without problems. Keep only a handful in Labs at a time.
- **Plain language.** Labels say what they are ("Bills", "Savings"). Write for someone who isn't a finance person.
- **Save files must keep opening.** Older Rampart, Sentinel and Pocketbook files have to keep loading. If you change the data shape, add to `migrate()` and `pkgShape()` rather than breaking old files.
- **Never** commit secrets, tokens, account IDs, personal data or real bank files.

## Releases

A release bumps `APP_VERSION` and `APP_BUILD` (the build number only ever goes up), adds an entry to `PATCH_NOTES` and `WHATS_NEW`, bumps `CACHE` in `site/sw.js`, and adds a section to `CHANGELOG.md`.

## Reporting bugs

Open an issue with what you did, what you expected, what happened, and your device and browser. Please **don't attach your save file or backup**: they contain your real finances. Security problems go through [SECURITY.md](SECURITY.md) instead.
