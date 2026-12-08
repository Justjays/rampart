# Rampart sync relay: setup

The relay is a tiny private mailbox that holds one locked copy of your Rampart data so your devices can pass it back and forth. It can't read anything. Your data is encrypted on your device with a key made from your pairing phrase, and that key never leaves your devices.

You set this up once, which takes about 10 minutes. It runs on Cloudflare's free plan.

## What you need

- A free Cloudflare account: https://dash.cloudflare.com/sign-up
- Node.js on your Mac. Check by opening Terminal and typing `node -v`. If it says "command not found", install the LTS version from https://nodejs.org.
- This folder (`relay`), unzipped somewhere such as your Desktop.

## Steps

1. Open **Terminal** and go to this folder (type `cd `, drag the folder into the window, then press Return):

   ```
   cd ~/Desktop/relay
   ```

2. Sign in to Cloudflare. A browser window opens; click **Allow**.

   ```
   npx wrangler login
   ```

3. Put the relay online:

   ```
   npx wrangler deploy
   ```

   When it finishes, it prints an address like:

   ```
   https://rampart-relay.YOUR-NAME.workers.dev
   ```

   That's your relay address. Open it in a browser. You should see `{"ok":true,"app":"rampart-relay"}`.

4. In Rampart on your Mac, go to **Settings → Save & backup → Sync between devices**, paste the relay address, and tap **Turn on sync**. Rampart shows a 16-character pairing phrase.

5. On your phone, open Rampart (on iPhone, the Home Screen app) and go to **Settings → Save & backup → Sync between devices**. Paste the same relay address, type the phrase, and tap **Pair this device**.

That's it. From now on, changes on either device show up on the other within a few seconds of opening Rampart.

## Phone notifications

The same relay can send bill reminders to your phone. There's nothing extra to set up: it makes its own signing key the first time a device turns notifications on.

In Rampart, open **More → Phone notifications**, check the relay address, and tap **Turn on notifications**, then **Send a test**. On iPhone this only works in the Home Screen app (iOS 16.4 or later).

What the relay keeps for each device: its push sign-up from Apple or your browser, and a list of times with a count ("2 bills, tomorrow"). If you choose to see bill names and amounts, that wording is locked on your phone with a key that never leaves it; the relay stores and forwards it but can't read it. Each device counts toward `MAX_BOXES` separately from sync mailboxes.

## Optional: use your own domain

If your domain is on Cloudflare, you can use an address like `https://sync.yourdomain.com` instead. In the Cloudflare dashboard, go to **Workers & Pages**, then **rampart-relay**, then **Settings**, then **Domains & Routes**, then **Add**, then **Custom domain**, and enter `sync.yourdomain.com`. Then use that address in Rampart on both devices.

## Good to know

- **What the relay stores:** one scrambled copy of your data, replaced each time a device syncs. There's no history and nothing readable.
- **The pairing phrase is the key.** Anyone with your phrase *and* your relay address could read your synced data. Don't share or screenshot it. You can see it again anytime in Settings → Save & backup → Sync between devices → Show pairing phrase.
- **Lost a phone?** On your other device tap **Make a new phrase**. The old copy is erased, the lost phone stops syncing, and you pair your other devices again.
- **Built-in limits:** the relay only accepts locked Rampart copies (anything else is refused), at most 20 MB each, and holds at most 8 mailboxes in total. One mailbox covers all the devices you pair with one phrase. So even if a stranger found your relay address, they couldn't read anything or fill your Cloudflare account with junk. To allow more mailboxes, change `MAX_BOXES` in `wrangler.toml` and deploy again.
- **Updating the relay later:** run `npx wrangler deploy` again from this folder.
- **Removing it:** in the Cloudflare dashboard, go to **Workers & Pages**, then **rampart-relay**, then **Settings**, then **Delete**.
