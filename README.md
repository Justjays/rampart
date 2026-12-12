<p align="center"><img src="docs/images/logo.svg" width="96" height="96" alt="Rampart logo"></p>

<h1 align="center">Rampart</h1>

<p align="center"><b>A free budget and life planner that plans your money one paycheck at a time.</b><br>
No accounts, no bank logins, no subscription. Your data stays on your own device.</p>

<p align="center">
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Rampart-1.9.1-2f6fed" alt="Rampart 1.9.1"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Life-1.9.1-2e9e6a" alt="Life 1.9.1"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0-555" alt="License: AGPL-3.0"></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/security%20headers-A%2B-2e9e6a" alt="Security headers: A+"></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/CodeQL-weekly%20%2B%20every%20change-555" alt="CodeQL scans every change and weekly"></a>
</p>

<p align="center"><a href="https://rampart-mgy.pages.dev"><b>Open Rampart</b></a> · <a href="docs/getting-started.md">Getting started</a> · <a href="docs/faq.md">FAQ</a> · <a href="CHANGELOG.md">What's new</a></p>

> **Status: early.** Rampart is a few weeks old, built by one person with a lot of help from AI, and it has **not had an independent security review**. It's designed so that a bug can't expose anyone else's data (there's no server or database holding it), but please treat it as early software and keep backups. Security reviews are very welcome; see [SECURITY.md](SECURITY.md).

---

## Why it exists

Every good budgeting app I tried started out helpful and then put the features that mattered behind a subscription. The people who need help with money the most are the ones who can least afford another monthly bill. So I built a free one. AI helped write most of the code, which is one more reason Rampart will never charge a cent.

## What it does

Rampart has two sides that share one app and one save file: **Money** and **Life**.

### Money

- **Plans around your paychecks.** See which bills each paycheck has to cover and what's left after them.
- **Works for hourly pay.** Paid by the hour? Rampart works out each paycheck from your hours, overtime and holiday pay, and learns your real deductions as you log paychecks. On salary, you just enter your take-home.
- **Handles real-life bills.** Grace periods, payment plans, buy-now-pay-later, bills paid early, and moving a bill to a different paycheck.
- **Shows what's coming.** A 60-day look ahead at your checking balance, a calendar of the month, and "Can I afford it?" before you buy.
- **Tracks goals and debts.** Savings goals, sinking funds for yearly costs, a debt payoff plan, and a monthly money health checkup.

### Life

- **Today at a glance.** Calories left, water, a quick check-in (mood, sleep and a note), your to-do list and tonight's dinner.
- **Food and meals.** A food log with barcode scanning, meal planning, and a grocery list sorted by aisle with a pantry.
- **Recipes.** Categories, search, cook mode, ½× to 3× amounts, and recipes saved from a link.
- **Habits and goals.** Kind habits with rest days, routines, and goals like a target weight or a 5K, with milestones.
- **Optional, like everything else.** Don't want it? Turn Life off in Settings and nothing you logged is deleted.

<p align="center">
  <img src="docs/images/today-phone.png" width="200" alt="Today page on a phone">
  <img src="docs/images/bills-calendar-phone.png" width="200" alt="Bills calendar on a phone">
  <img src="docs/images/paychecks-phone.png" width="200" alt="Paychecks page on a phone">
</p>
<p align="center"><img src="docs/images/today-desktop.png" width="720" alt="Today page on a computer"></p>

## Why people switch to it

- **Free forever.** No subscription, so no price hikes either.
- **No bank links to break.** Nothing to reconnect, no logins to hand over.
- **Your data is in your own files.** If you keep a save file or backups, nobody can take your history away, even if this project ended tomorrow.
- **Open source.** Anyone can check what it does.
- **Money and life in one place.** Budget, meals and habits share one app, so you don't need three subscriptions.
- **Couples and families:** add a partner with their own separate money, and split the bills you share.

## Your privacy, in plain words

- Everything you enter is saved **on your device**, in your browser. There is no Rampart account and no Rampart server holding your data.
- Rampart never asks for your bank login. You add transactions yourself or import a file you downloaded from your bank.
- Nothing is sent anywhere unless you switch it on:
  - **Sync** between your own devices sends a **locked (encrypted) copy** to a relay that **you** set up. The key to unlock it never leaves your devices.
  - In Life, **barcode scanning** sends only the barcode number to Open Food Facts, and **recipes from a link** send only the link to your own relay.

  See [Data and privacy](docs/data-and-privacy.md).

## Try it

Open **[rampart-mgy.pages.dev](https://rampart-mgy.pages.dev)** in Safari, Chrome or Edge. It works on phones and computers, and you can add it to your Home Screen or Dock so it opens like an app and works offline. You can also look around with sample data before entering your own.

## What's new

**Latest: Rampart 1.9.1 and Life 1.9.1** (Dec 12, 2026)

- **Life goals** (new in Life 1.9): a target weight or any goal, with milestones and the habits tied to it.
- **Recipe costs** (in Life Labs, off until you switch it on): the real cost per serving from your ingredient prices.
- **Mark paid can update a balance** (in Labs, off until you switch it on): marking a bill paid can take it out of checking, savings or a card.
- Opening a damaged or tampered backup is safer.

Every release is in the [Changelog](CHANGELOG.md), and in the app under **your menu → What's new**.

## The guide

| Page | What's in it |
| --- | --- |
| [Getting started](docs/getting-started.md) | Opening Rampart, adding it to your Home Screen, and first-time setup |
| [Using Rampart](docs/using-rampart.md) | A short tour of every page |
| [Data and privacy](docs/data-and-privacy.md) | Where your data lives, save files, backups, and what clearing your browser does |
| [Sync between devices](docs/sync.md) | Setting up your own relay and pairing your phone and computer |
| [Host your own copy](docs/host-your-own.md) | Running Rampart and the relay on your own free Cloudflare account |
| [FAQ and fixes](docs/faq.md) | Common questions and what to do when something looks wrong |

For people working on the code: [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

## Cost

Rampart is free and always will be. There are no ads, no paid tier and no tracking.
