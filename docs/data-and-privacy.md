# Data and privacy

Rampart has no accounts and no server that holds your data. This page explains where your data lives, how to keep it safe, and the one optional case where anything leaves your device.

## Where your data lives

Everything you enter is saved **in your browser, on this device**. Rampart saves after every change, so there's no Save button to remember.

That has two consequences worth knowing:

- **Each browser keeps its own copy.** Rampart in Safari and Rampart in Chrome on the same computer are two separate copies. To have the same data on your phone and computer, use a save file, a backup or [sync](sync.md).
- **Clearing your browser's website data erases Rampart's copy** on that device. That's why save files and backups matter (see below).

> **iPhone tip:** iOS can clear website data in a regular Safari tab after a week without visits. Add Rampart to your Home Screen (see [Getting started](getting-started.md)) and always open it from there. The Home Screen app keeps its data.

## Your save file (recommended)

In **Chrome or Edge on a computer**, Rampart can keep a file on your computer up to date for you: pick it once, and every change is written to it a moment later.

- Set it up in **Settings → Save & backup → Your save file**, or from **Choose a save file** on Today.
- Put the file somewhere that's backed up, like iCloud Drive, OneDrive, Google Drive or Dropbox.
- You can **password-protect** the save file. Rampart locks it before writing, and you'll need the password to open it. If you forget the password, the file can't be unlocked, by anyone.
- On a new computer or browser, choose **Open my save file** on the welcome screen to pick up where you left off.

Safari and phones don't allow apps to keep a file updated like this. On those, use backups.

## Backups

A backup is a dated snapshot file, such as `rampart-backup-2026-12-04.json`, that you keep somewhere safe.

- Make one in **Settings → Save & backup → Save backup file**. Backups include receipt photos.
- Bring one back with **Restore from backup…**.
- Rampart reminds you on Today when you haven't made a backup in a while.

## Automatic safety copies

Before anything big, like an update, a bank import or restoring a backup, Rampart quietly saves a copy of your data on this device and keeps the last six. If something goes wrong, roll back from **your menu → Safety copies**. Safety copies live on the same device, so they don't replace backups.

## Sentinel files

Rampart used to be called Sentinel, and before that Pocketbook. Rampart opens save files and backups from both, and Sentinel can open Rampart's files.

## What Rampart never does

- It never asks for your bank username or password, and never connects to your bank. Bank transactions come in only when you import a file you downloaded yourself.
- It has no analytics, no ads and no tracking.
- It never sends your data anywhere, except the optional sync below.

## What sync sends (only if you turn it on)

[Sync](sync.md) lets your phone and computer share the same data. When it's on:

- Your data is **locked (encrypted) on your device** before it leaves, using a key made from your 16-character pairing phrase.
- The locked copy goes to **a relay that you set up** on your own Cloudflare account. The relay only holds the scrambled copy, one per set of paired devices, replaced each time you sync. It keeps no history.
- **The pairing phrase and the key never leave your devices.** The relay can't read your data, and neither can the person who runs it.
- Anyone with **both** your pairing phrase **and** your relay address could unlock your synced data, so keep the phrase to yourself.

## Hide amounts

**Your menu → Hide amounts** blurs dollar amounts on screen, which is handy in public or when sharing your screen. It changes nothing in your data.
