# Changelog

What changed in each Rampart release. The same notes are in the app under **your menu → What's new → See all patch notes**.

## 1.5.1 — Dec 7, 2026
*A new look for Bills*

### Changed
- **Bills has a new look, in two styles.** Pick **List** (each group is one rounded panel of rows, like the iPhone Settings app) or **Cards** (a grid, like Goals & debts) with the switch next to + Payment plan. Bills remembers the one you picked.
- **Bills are cards now.** Each bill has its own card with an icon, the amount, the due date and its status, laid out in a grid like Goals & debts. Cards for bills that are past due or due soon are tinted so they stand out.
- **Grouped by what needs doing:** Still to pay, Paid, Payment plans & pay-later, Taken out of your paycheck, Not due this month and Paused, each with how many and how much.
- **Mark paid and Edit are right on the card.** The **•••** button holds everything else: Payment arrangement, Pause and Delete. Marking a bill paid still only marks it paid; it never changes a balance.
- **On the phone**, bills sit two to a row. Tap the round tick to mark one paid, or tap the card for all its options.
- **Subscriptions are cards too**, with what each costs a month and a year, its share of your subscriptions, and Pause or Resume on the card.

## 1.5 — Dec 7, 2026
*Six Labs tools join the app*

### New
- **Quick-add favorites are on Today for everyone.** One-tap buttons under Quick add for the places you buy from most. A tap fills the box; press Enter to save.
- **Check all accounts** (Today, next to Update balance, and Settings → Accounts → Update balances): type every account balance in one place and see what's different from Rampart's numbers.
- **Something looks off** (Reports): possible duplicate charges, places you've never used before, and regular charges that went up in price.
- **Days of cushion** (Reports): how many days your checking, and your savings, would last at your usual spending, and whether that reaches payday.
- **Cost to be me** (Reports): what a month of your life costs, in dollars and in hours of work or paychecks.
- **Year-to-date pay** (Plan → Paychecks): take-home, pay before deductions, deductions and hours so far this year, month by month.

### Changed
- **Labs is smaller.** The six tools above moved into the app. Steadier deductions, Split a purchase, Swipe review and Bills, cleaned up are put away for now. Anything you entered in them is kept in your save file.
- Labs now has Was I paid right?, Pick up a shift?, What would it take?, Tax estimator, Paystub details, Money coming back and Lean-paycheck plan.
- If you had Steadier deductions turned on, paycheck estimates go back to the average of your last 4 paychecks.

## 1.4 — Dec 7, 2026
*A new icon, pay-later limits, a Security page and a full polish*

### New
- **Security page** (footer and Settings → App & display): what protects your data, how it's tested, and the A+ results from securityheaders.com and Mozilla Observatory.
- **Pay-later spending limits.** Set a limit for Afterpay, Sezzle and Purchase Power (now a pay-later option too). Bills shows what's available, owed and % used, in amber near the limit and red when over, and adding a purchase shows how much of the limit it leaves.
- **Name your pay-later apps.** Rename Afterpay, Sezzle or Purchase Power, and the new name shows everywhere: limit cards, purchases, Bills and the calendar.
- **Tap a pay-later card** to open its purchases right below it. Tap again or Close to hide them.
- **Quick add checks off pay-later payments.** Type "sezzle 162.50 today" and Rampart logs the payment and marks the matching installment paid. Undo reverses both.
- **Preview sample data** (Settings → App & display) shows a sample household while your own data waits safely in the background. Nothing is saved, sync and file saving stay off, and reloading always brings your data back.
- **Quick-add favorites** in Labs: one-tap buttons under Quick add for the places you buy from most.
- **A note from Claude** and a **Free. Always.** promise on the About page.

### Changed
- **A new app icon:** black with a brass edge and a white Battlement R. The logo inside the app matches.
- **About and Security, rewritten** to be shorter and more direct. Same facts, less filler.
- **Quick add is one line**, with a single example, and the preview only shows while you type.
- **Sample data** is a new household to explore.
- **Goals & debts** and **Net worth** are written the same way on the phone tabs as in the sidebar.
- Reminders are worded more calmly.

### Polish
- Every page was checked on desktop and phone so cards line up and match.
- About's two columns end at the same height, and Debt plan's rows line up edge to edge.
- Spending bars on Today and Year in review start and end in the same place. On phones they sit under the name and amount, full width.
- Big numbers shrink to fit their tile instead of being cut off (Net worth, Year in review, Labs).
- Reports' By category shows all five columns, including the 3-month average. Wide tables scroll sideways on phones.
- The Text size switch fits on phones, and the cards in Settings without icons now have them.

### Security and reliability
- GitHub's CodeQL scanner now checks the code on every change. Its first scan flagged 16 possible issues, and all were fixed the same day.
- Profile colors and filter menu values from a save file are checked before they're used.

### Fixed
- No-spend days dots could stretch into ovals in Safari. They're round again.

## 1.3 — Dec 4, 2026
*Hourly or salary, a new look, and Bills on a calendar*

### New
- **How do you get paid?** Setup now asks whether you're paid **by the hour** or a **salary**. By the hour asks for your rate, usual hours, overtime and holiday pay and a starting deductions %. Salary just asks for your take-home.
- With **Salary**, logging a paycheck only asks what reached your bank. Pay rates, hours on paycheck cards and the hour-only Labs tools (Was I paid right?, Pick up a shift?) are hidden, and **What would it take?** answers in paychecks instead of hours.
- Switch anytime in **Settings → Accounts & pay → How you're paid**. Switching only shows or hides things; hours, rates and logged paychecks are kept.
- If you already had pay rates, you're set to By the hour automatically. Anyone else sees a one-time **How do you get paid?** card on Today.
- **Bills has a List / Calendar switch.** Calendar shows the month with paydays, bills, plan payments, to-dos, no-spend days and daily spending, and Bills remembers which view you used last. The separate Calendar tab is gone, so Plan is Budget, Bills and Paychecks.

### New in Labs
- **Year-to-date pay** and **Paystub details** are back.
- **Steadier deductions** learns your deductions from typical paychecks only, so one short paycheck doesn't pull your estimates down. It only changes your estimates if you tick the box inside it.
- **Swipe review**: sort recent purchases one at a time into Needs, Wants or Savings & debt, and see your split next to 50/30/20.
- **Something looks off**: possible duplicate charges, places you've never used before, and regular charges that went up in price.
- **Cost to be me**: what a month of your life costs, in dollars and hours of work or paychecks.
- **Days of cushion**: how long your checking and savings would last at your usual spending.
- **Balance check-in**: update every account balance in one place.
- **Lean-paycheck plan**: plan bills against your lowest likely paycheck and see which paychecks would come up short.
- **Money coming back** is back: track refunds, reimbursements and money people owe you.

### Changed
- **A new look.** Pick **Light**, **Dim** (soft gray) or **Dark** (pure black, the default), then an accent: **Brass** (gold on buttons and highlights, the default) or **Mono** (black and white only, with color just for money in and past due).
- The big card on Today is a dark slab in every theme, with a thin brass edge when Brass is on.
- Crimson, Raven and Ledger are retired. If you were using one, Rampart opens in Dark with Brass.

### Fixed
- Icons in the Paychecks list sat off-center in their tiles. Every icon in the app was checked and is now centered.
- In Light, the switches in Labs were hard to see when off.

## 1.2 — Dec 4, 2026
*Dark themes, and the original green is back*

### New
- **A portrait of the maker** on the About page.

### Changed
- **Rampart is dark-only now**, with three themes: **Crimson** (the new default), **Raven**, and **Ledger**, the original deep green from the early days.
- Classic, Sage, Pine and Nightshade are retired, along with the light/dark/auto switch. If you were using one, Rampart opens on the closest match: Pine becomes Ledger, Nightshade becomes Raven, and the rest become Crimson.
- No more white flash while Rampart opens.
- The **Avant Garde** font no longer turns labels and buttons bold. It only has regular and bold built in, and in-between text now uses the regular weight.

### Behind the scenes
- Updates now publish automatically, so new versions reach you faster.

## 1.1 — Dec 2–3, 2026
*A new name, sync between devices and a security pass*

### New
- **A new name and logo.** The app is now Rampart, with the Battlement R logo on the app icon, sidebar, splash screen and About page. Your existing save files and backups open as before.
- **Sync between devices** (Settings → Save & backup). Pair once with a 16-character phrase, and changes show up on your other device within seconds. Your data is locked on the device (AES-256) before it leaves, and goes only to a relay you own.
- **Paychecks** is a new tab under Plan: each paycheck, the bills due before the next one and what's left, with the Due date balancer below. A **Move** link on each unpaid bill lets a different paycheck pay it; the due date stays the same.
- **Closed accounts.** Tick "This account is closed" on an account's Edit screen. Its history stays in Activity, Reports and Year in review, but it leaves the Accounts page, your totals, net worth and the account lists for new transactions.
- **Was I paid right?** (Labs) checks a paycheck against the hours you worked, and your pay stub if you have it, and names missing hours, a wrong rate or higher deductions.
- **Pick up a shift?** (Labs) shows what extra shifts really bring home and what that could cover: a bill, a goal or your debt-free date.
- **About the maker** on the About page.

### Changed
- **Debt plan** moved to the bottom of Goals & debts. Avalanche/Snowball and a debt group's tackle order are now one setting.
- **Goals & debts cards** sit side by side and wrap onto the next line as you add more.
- **Money health checkup** moved to the bottom of Reports.
- **Labs** is down to five tools: Was I paid right?, Pick up a shift?, What would it take?, Tax estimator and Split a purchase, plus Bills, cleaned up for testing. PTO bank and the other retired tools are switched off; anything entered in them stays in your save file.
- **Bills on the phone** are compact rows with a round tick to mark paid. Tap a bill for all its options in a sheet from the bottom.
- **Phone bottom bar:** Today, Plan, +, Progress and More, shorter, with the + in the center. More opens your menu.
- **Page tabs** are centered in the bar when they fit.
- **Pages stretch with the window**, so wide screens no longer have empty space down the sides. The About page uses two columns on wide screens.

### Security and reliability
- Names, bank descriptions and file contents can never run as code, and the page only runs Rampart's own script.
- A damaged or tampered backup, save file or synced copy is refused before it can touch your data, and nothing on your device changes.
- If a page ever can't load, it shows a short message with ways back instead of going blank.
- Exported spreadsheets can't run formulas hidden in text.
- The sync relay only accepts locked Rampart copies (up to 20 MB) and holds a limited number of mailboxes.
- Other websites can't show Rampart inside their own page.

### Fixed
- The "new version" banner could keep coming back after a refresh. It now only appears when a newer version is really available.
- In Was I paid right? and Pick up a shift?, results update as you type, and Done on the phone keypad closes the keyboard.
- Names with quote marks or other symbols show correctly everywhere.
- The sample data's Emergency fund now appears.

## 1.0.1 — Dec 1, 2026
*Activity lives on Today*

### Changed
- **Activity is no longer a tab.** Today already covers adding transactions, your most recent ones, and new bank lines to review. For everything else (searching, older months, one account at a time, transfers, hidden items), tap **Search all activity** on Today's Recent card.
- Plan is now By paycheck, Budget, Bills and Calendar.

## 1.0 — Dec 1, 2026
*The relaunch*

### What Rampart 1.0 is
- **Plan by paycheck:** every paycheck gets a job: its bills, your everyday budget, your goals, and what's left free to spend until the next one. Move a bill to another paycheck, carry leftovers forward, and compare planned vs. actual when it's over.
- **Safe to spend** on Today: what's in checking, minus bills before payday and goal set-asides, with a 60-day forecast and "Can I afford it?".
- **Paychecks from your hours:** log a paycheck with regular, overtime and holiday hours, confirm the deposit, and Rampart learns your real deductions.
- **Bills that fit real life:** grace periods, paid ahead, payment arrangements, amounts that change month to month, paused subscriptions, buy now pay later, and payroll deductions.
- **Budget, goals and debts:** category limits, savings goals and sinking funds, a debt payoff plan, net worth, reports and year in review.
- **Bring in your bank's CSV** with rules that rename and sort, a review step, and duplicate protection. Balances only change when you update them.
- **You and a partner** in one save file, with split bills.
- **Your data stays yours:** everything lives on your device, in a save file you choose (optionally password-protected), with backups and automatic safety copies. Installs as an app and works offline.

### New in this release
- **About** and **Patch notes** at the bottom of every page. Patch notes cover every build back to the very first one.
- **Activity moved into Plan**, next to By paycheck, Budget, Bills and Calendar. New bank lines to review show up on Today under Needs you, and Rules moved to Settings. The bottom bar is now Today, Plan, + and Progress.
- **Version numbers start over at 1.0.** Save files and backups from the 4.x builds open normally.

### Cleaned up
- The Life planner is out of the app (about 200 KB of code and styles). Anything you entered there is still in your save file and backups, untouched, in case it comes back later.
- Removed leftover code for features that were replaced, and checked every page on desktop and phone.

## Before 1.0

Rampart's first build was on November 14, 2026, and it was developed privately until the 1.0 relaunch on December 1, 2026. Every one of those earlier releases is listed in the app's patch notes (your menu → What's new → See all patch notes).
