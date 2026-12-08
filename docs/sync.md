# Sync between devices

Sync keeps Rampart the same on your phone and computer. Change something on one, and it shows up on the other within a few seconds of opening Rampart.

Sync is **optional** and **bring-your-own-relay**: you set up a small free relay on your own Cloudflare account, so your locked data only ever goes to a place you control. Rampart doesn't run a shared relay.

## How it works

1. On one device, Rampart creates a **pairing phrase** (16 characters, like `ABCD-EFGH-JKLM-NPQR`).
2. Your data is **locked on the device** with a key made from that phrase, then sent to your relay.
3. Your other device, paired with the same phrase, downloads the locked copy and unlocks it.

The relay is a simple mailbox. It holds one scrambled copy per set of paired devices, replaced each time you sync. It can't read anything, and the phrase never leaves your devices.

## Step 1: set up your relay (once, about 10 minutes)

You need:
- A free Cloudflare account: <https://dash.cloudflare.com/sign-up>
- Node.js on your computer. Check by typing `node -v` in Terminal (Mac) or PowerShell (Windows). If it isn't found, install the LTS version from <https://nodejs.org>.
- The `relay` folder from this repository: on GitHub, click **Code → Download ZIP** and unzip it.

Then:

1. Open Terminal (or PowerShell) and go to the `relay` folder. Type `cd `, drag the folder into the window, and press Return.
2. Sign in to Cloudflare. A browser window opens; click **Allow**.
   ```
   npx wrangler login
   ```
3. Put the relay online:
   ```
   npx wrangler deploy
   ```
   When it finishes, it prints your relay address, something like `https://rampart-relay.YOUR-NAME.workers.dev`.
4. Open that address in a browser. You should see `{"ok":true,"app":"rampart-relay"}`.

The relay runs on Cloudflare's free plan. A couple of people syncing a few devices use a tiny fraction of the free allowance.

## Step 2: turn on sync on your first device

1. Open Rampart and go to **Settings → Save & backup → Your devices**.
2. Paste your relay address into **Your relay address**.
3. Tap **Turn on sync**. Rampart shows your pairing phrase.

<p align="center"><img src="images/sync-setup.png" width="300" alt="Sync setup in Settings"></p>

## Step 3: pair your other device

1. On your other device, open Rampart. On iPhone, use the Home Screen app.
2. Go to **Settings → Save & backup → Your devices**.
3. Paste the **same relay address**.
4. Under **Already have a phrase?**, type the phrase from your first device and tap **Pair this device**.

That's it. Each device syncs when you open Rampart, after you make changes, and every so often while it's open. **Sync now** forces it.

> If both devices changed something before syncing, the newer change wins and Rampart tells you on the other device. You can tap **Bring back this device's copy** if something you entered went missing.

## Seeing your phrase again

**Settings → Save & backup → Your devices → Show pairing phrase.** Don't share it or post a screenshot of it: anyone with your phrase *and* your relay address could unlock your synced data.

## Lost a phone, or want a fresh start?

On a device you still have, tap **Make a new phrase**. This erases the copy on your relay and starts over with a new key. The lost phone stops getting updates. Pair your other devices again with the new phrase.

## Turning sync off

Tap **Turn off on this device**. Syncing stops there, and your data stays on the device.

## Good to know about your relay

- **Built-in limits:** it only accepts locked Rampart copies (anything else is refused), at most 20 MB each, and holds at most 8 mailboxes in total. One mailbox covers all devices paired with one phrase. So even if a stranger found your relay address, they couldn't read anything or fill your account with junk. To allow more, change `MAX_BOXES` in `relay/wrangler.toml` and run `npx wrangler deploy` again.
- **Your own domain:** if your domain is on Cloudflare, you can give the relay an address like `https://sync.yourdomain.com`. In the Cloudflare dashboard, go to **Workers & Pages → rampart-relay → Settings → Domains & Routes → Add → Custom domain**. Then use that address on every device.
- **Updating the relay:** run `npx wrangler deploy` again from the `relay` folder.
- **Removing it:** in the Cloudflare dashboard, go to **Workers & Pages → rampart-relay → Settings → Delete**.

## Sharing groceries with your household (Life Labs)

**Life → Meals → Share with your household** shares just the grocery list, recipes and dinner plan with the people you live with. It uses the same relay but its own household phrase, so it never touches your device sync. Money, food logs, weight and habits stay private on each phone.

Changes merge item by item: if two people add or check off groceries at the same time, both changes are kept, and an item someone deleted stays deleted.

Having trouble? See [FAQ and fixes](faq.md#sync).
