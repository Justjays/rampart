# FAQ and fixes

## General

**Is Rampart really free?**
Yes. No ads, no paid tier, no tracking, and that won't change.

**Do I need an account?**
No. There's nothing to sign up for.

**Does Rampart connect to my bank?**
No. You enter transactions yourself, or download a CSV file from your bank's website and import it in **Settings → Import & export**. Rampart skips anything you already have.

**Does Marking a bill paid change my balance?**
Not by default. It only checks the bill off. Your balances change when you update them from your bank. To have balances move with new transactions instead, see **Settings → Accounts & pay → How balances change**.

**I'm paid by the hour / on salary. Can I switch?**
Yes: **Settings → Accounts & pay → How you're paid**. Switching only shows or hides things. Hours, pay rates and logged paychecks are kept.

**Where did the Calendar go?**
It's inside **Bills** now. Use the **List / Calendar** switch at the top.

## My data is missing

Work through these in order:

1. **Are you in the same browser and at the same web address as before?** Each browser, and each web address, keeps its own data. On iPhone, make sure you opened the **Home Screen app**, not a Safari tab (or the other way around).
2. **Using a save file?** On the welcome screen, choose **Open my save file** and pick it.
3. **Have a backup?** **Settings → Save & backup → Restore from backup…**
4. **Something just went wrong after an import or update?** **Your menu → Safety copies** can roll back to a copy from before.
5. **Using sync?** Pair this device again with your phrase (see [Sync](sync.md)), and your data comes back from your other device.

If none of these apply and the browser's website data was cleared, the data on that device is gone. That's why a save file or regular backups matter.

## iPhone and Safari

**Safari keeps clearing my data.**
iOS can clear website data in a regular Safari tab after a week without visits. Add Rampart to your Home Screen (Share → Add to Home Screen) and always open it from there. Then restore your latest backup into the Home Screen app once.

**Why can't I choose a save file on my iPhone or in Safari?**
Only Chrome and Edge on a computer let a web app keep a file up to date. On iPhone and in Safari, save a backup now and then to iCloud Drive or Files, or use sync.

## Sync

**"Check your internet connection."**
Your device couldn't reach the relay. Check you're online, and that the relay address is exactly right (open it in a browser: it should say `{"ok":true,"app":"rampart-relay"}`).

**"That phrase doesn't match this mailbox."**
Check that both devices use the **same relay address** and that the phrase is typed exactly (letters and numbers, dashes optional). If you made a new phrase on one device, the old phrase no longer works anywhere.

**"Your relay is full."**
Your relay holds 8 mailboxes by default, one per set of paired devices. **Make a new phrase** erases the old mailbox before starting a new one, so this usually only happens if several groups of devices share one relay. Turn sync off on devices you no longer use, or raise `MAX_BOXES` in `relay/wrangler.toml` and deploy the relay again.

**Something I entered disappeared after syncing.**
If both devices changed things before syncing, the newer change wins. On the device that lost the change, Rampart shows **Replaced by a newer change** in **Settings → Save & backup → Your devices**. Tap **Bring back this device's copy**.

**Can I use someone else's relay?**
You can, if you trust them to keep it running. They can't read your data without your phrase. But the guide assumes you run your own, so nobody else is involved.

## Moving from Sentinel

Rampart was called Sentinel (and before that, Pocketbook). Rampart opens Sentinel save files and backups:

- **Save file:** on Rampart's welcome screen, choose **Open my save file**.
- **Backup:** **Settings → Save & backup → Restore from backup…**

Sentinel can also open files that Rampart saves, so you can go back if you need to.

## Updates

**How do I get updates?**
On the official site, automatically. When a new version is out, Rampart shows **A new version of Rampart is ready**. Tap **Refresh**. Your data isn't touched, and a safety copy is saved before the new version runs for the first time.

**Where can I see what changed?**
**Your menu → What's new**, then **See all patch notes**. Or read the [Changelog](../CHANGELOG.md).
