# Host your own copy

Most people should just use the official Rampart at **[rampart-mgy.pages.dev](https://rampart-mgy.pages.dev)**. It updates itself, and your data stays on your device either way.

Hosting your own copy is for people who want full control: your own web address, choosing when updates arrive, or running a changed version. It's free on Cloudflare's free plan.

> Your data is never stored on the website, yours or the official one. Moving to your own copy means opening a different address, so bring your data along with a backup or your save file. Each web address keeps its own separate data in the browser.

## What you need

- A free Cloudflare account: <https://dash.cloudflare.com/sign-up>
- Node.js (LTS) from <https://nodejs.org>
- Python 3, only if you'll edit the app
- A copy of this repository: on GitHub, use **Fork**, or **Code → Download ZIP**

## Option A: publish the app by hand

1. Open Terminal (or PowerShell) in the repository folder.
2. Sign in to Cloudflare:
   ```
   npx wrangler login
   ```
3. Publish the `site` folder. The first time, Wrangler creates the project for you. Pick any project name:
   ```
   npx wrangler pages deploy site --project-name my-rampart
   ```
4. Wrangler prints your address, like `https://my-rampart.pages.dev`. Open it, add it to your Home Screen, and restore your backup.

To update later, get the newer files and run the same `deploy` command again.

## Option B: publish automatically from GitHub

If you fork the repository on GitHub, every push to `main` can publish for you. The workflows are already in `.github/workflows/`.

1. **Make a Cloudflare API token.** In the Cloudflare dashboard, open your profile → **API Tokens** → **Create Token** → **Create Custom Token**, and give it these permissions:
   - Account → **Cloudflare Pages** → Edit
   - Account → **Workers Scripts** → Edit
   - Account → **Account Settings** → Read
2. **Find your Account ID.** It's on the right side of the dashboard's **Workers & Pages** overview page.
3. **Add both to your fork** in **Settings → Secrets and variables → Actions → New repository secret**:
   - `CLOUDFLARE_API_TOKEN`: the token from step 1
   - `CLOUDFLARE_ACCOUNT_ID`: the ID from step 2
4. **Point the workflow at your project.** In `.github/workflows/deploy-site.yml`, change `--project-name=rampart` to your project's name, and `--branch=Rampart` to the branch Cloudflare treats as production for your project. That's usually `main`; you can check it in Cloudflare under **Workers & Pages → your project → Settings**.
5. Push a change under `site/`, or run the workflow by hand from the **Actions** tab.

Never put the token itself in a file in the repository. It belongs only in GitHub's secrets.

## Your own relay for sync

Sync needs a relay. See [Sync between devices](sync.md), step 1. The relay lives in the `relay` folder and deploys with `npx wrangler deploy`. In a fork with the secrets above, a push that changes `relay/` deploys it automatically.

## If you edit the app

The whole app is `site/index.html`. Its security policy only lets the page run a script whose fingerprint matches, so **after any edit, run**:

```
python3 tools/build.py
```

It updates the fingerprint and the build stamp. The GitHub workflow refuses to publish if you forget. See [Contributing](../CONTRIBUTING.md).

## Free plan notes

- **The app** is a static site. Cloudflare serves static files on the free plan at no cost.
- **The relay** is a Cloudflare Worker with Durable Objects. The free plan includes 100,000 Worker requests a day and SQLite-backed Durable Objects, far more than a household's syncing needs.
- Limits can change. Check Cloudflare's current pricing if you plan to share your relay with many people.
