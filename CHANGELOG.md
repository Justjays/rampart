# Changelog

What changed in each Rampart release. The same notes are in the app under **your menu → What's new → See all patch notes**.

## Rampart 1.9.1 — Dec 12, 2026
*Bills can update your balance*

### New in Labs
- **Mark paid can update a balance.** Turn it on in Settings → Accounts & pay → How balances change. When you mark a bill paid, Rampart asks which balance it came out of (checking, savings or a card) and shows the before and after. Mark it unpaid to put the money back. It starts switched off.

## Life 1.9.1 — Dec 12, 2026
*Life Labs, on the main site*

### New
- **Life Labs** is back under Life with one idea to try: **Recipe costs** (real cost per serving from ingredient prices, on recipes and the grocery list). It starts switched off.

### Fixed
- Opening a damaged or tampered backup in Restore is safer. A broken payday no longer freezes the app.

## Life 1.9 — Dec 12, 2026
*Life goals*

### New
- **Life goals** on Habits: a target weight or any goal, like running a 5K.
- **Target weight:** pounds to go, your pace from the last 4 weeks and a likely date. Milestones every 5 or 10 lb check themselves off from your weigh-ins.
- **Other goals** get milestones you check off yourself.
- **Habits tied to a goal**, with how often you kept them over the last 2 weeks. Goals show on Today once you have one.

## Life 1.8 — Dec 10, 2026
*Recipes get a home, and a journal*

### New
- **Recipes** is its own page, with categories, search and filters.
- **How was today?** on Life's Today page: mood, tags and a note, with a year-in-color view.
- **Routines:** ordered checklists, made on Habits and ticked off on Today.
- **A shorter Today:** calories, check-in, list and dinner tonight. Week in review moved to Habits.
- **Cook mode** and **½×, 2×, 3×** scaling on recipes.
- **Hours slept**, past-day editing and an optional evening check-in reminder.
- Every page now has a header with its icon and name (on computers); the date shows only where it matters.
- **Color choices** under Settings, App & display.

### Fixed
- On phones, a habit's menu button stays beside its name.

## 1.9 — Dec 8, 2026
*Trimmed for the public release*

### Removed
- **Labs is closed:** the Tax estimator, Was I paid right?, Paystub details, Pick up a shift? and the Lean-paycheck plan are gone (yearly tax tables and paycheck modelling aren't kept up). Their data stays in the save file, and they stay off even if an old file has them switched on.
- What would it take?, Money coming back, the Due date balancer and Year-to-date pay stay.

## 1.8.3 — Dec 8, 2026
*No more Pay page*

- **Back to Labs:** Was I paid right?, Paystub details, Pick up a shift? and the Lean-paycheck plan (switched off; anything entered is kept).
- **The Pay page is gone:** Year-to-date pay moved to Reports and the Due date balancer to Bills.

## 1.8.2 — Dec 8, 2026
*Updates tell you what's new*

- **What's new covers both sides:** after an update to Rampart or Life, a banner on Home and Life's Today shows what's new, built from the patch notes (it was hand-written and Rampart-only before).
- **Update ready** names the versions that are coming, Life included.
- **An "Updated" notice** on whatever page the app opens to, on each device, whenever the app opens on a newer build than last time (small fixes included), with a What's new button.

## 1.8.1 — Dec 8, 2026
*The + button follows you*

- **On your phone, the + button logs food on Life pages** (and turns orange there), and adds a transaction everywhere else.
- **Behind the scenes:** the page's security policy now allows WebAssembly (`'wasm-unsafe-eval'`), for Life's barcode reader. Only Rampart's own files can load, as before.

## 1.8 — Dec 8, 2026
*Six Labs tools join the app*

### New
- **A Pay page** (Plan → Pay): Was I paid right?, Paystub details, Pick up a shift? and the Lean-paycheck plan, plus Year-to-date pay and the Due date balancer. The hourly-only tools show when you're paid hourly.
- **What would it take?** at the bottom of Progress, and **Money coming back** at the bottom of Bills.

### Changed
- **Labs is down to the Tax estimator**, which stays until it has 2027 tax rules. Anything entered in the tools that moved is kept.

## 1.7.1 — Dec 8, 2026
*A proper header on Home*

### Changed
- **On a computer, Home opens with the Rampart logo,** large, with the name and today's date beside your buttons. Life's Today page gets the same header with the orange Life logo.
- The sidebar keeps just the small logo tile at the top. Phones are unchanged.

## 1.7 — Dec 8, 2026
*Life joins Rampart*

### New
- **Life 1.0 is here.** Food and calories, meals and groceries, habits and to-dos, in their own section of the sidebar. Life has its own version numbers and its own patch notes (see [Life](#life) below).
- **Patch notes for each side.** Switch between Money and Life at the top of Patch notes.

### Changed
- **A new sidebar order.** Your money pages, then Labs, then Life and Life Labs. Settings now sits on its own at the very bottom.
- **One Settings for everything.** Settings has a new Life tab: show or hide Life, your daily target, Life reminders and Life Labs.
- **On your phone,** Settings and backups moved to the bottom of your menu, under Life.

### Behind the scenes
- The relay knows Life reminders apart from bill reminders, so one never replaces the other. Update it once (it updates itself if you deploy from GitHub).
- The USDA food list is saved with the rest of the app, so Life works offline from the first time you open Rampart.

## 1.6.2 — Dec 8, 2026
*Reminders your way, and new fonts*

### New
- **Bill names and amounts in notifications.** Like "Electric $142.00 is due tomorrow." They're locked on your phone with a key that never leaves it, so your relay passes them along without being able to read them. Prefer less? Pick Bill names only, or Just how many.
- **Pick the time and the days.** Get reminded at any hour from 6 AM to 10 PM: 3 days before, the day before, on the day, or the day after if a bill still isn't marked paid. Bills in a grace period don't get the past-due one.
- **Preview my next reminder** sends your next real reminder right now, worded exactly as it will be.
- **Red number on the app icon.** The Home Screen icon shows how many bills are due tomorrow, due today or past due, and it goes down as you mark them paid. Turn it off under More → Phone notifications.

### Changed
- **Cleaner notifications.** The title says what it's about (Due tomorrow, Due today, Past due) instead of repeating Rampart.
- **Four new fonts.** Figtree (the new default), Manrope, Plus Jakarta Sans and Lexend replace the old choices. All are built in, so they work offline. Pick one under Settings → App & display → Font.

## 1.6 — Dec 8, 2026
*Bill reminders on your phone*

### New
- **Phone notifications.** Turn them on from **More → Phone notifications** and get a lock screen reminder at 9 AM the day before a bill is due and on the day. On iPhone, open Rampart from its Home Screen icon first.
- **Your relay sends them, and learns almost nothing.** It's told only when to ping you and how many bills (like "2 bills are due tomorrow"), never names or amounts. Reminders update by themselves when you add, change or pay a bill.
- **Send a test** checks that a notification arrives, and **Test a scheduled reminder** sends one in 2 minutes the same way real reminders are sent.

### Behind the scenes
- The sync relay can now send notifications. Update it once (it updates itself if you deploy from GitHub).

## 1.5.11 — Dec 7, 2026
*Savings on Home*

### New
- **Savings on Home.** The In checking card now has a second side: your total in savings, and under it each savings account with its balance and when you last updated it. Tap an account to update its balance. On a phone it sits below checking.

## 1.5.10 — Dec 7, 2026
*Pop-ups fit the window*

### Fixed
- **Pop-ups always fit.** On a big screen or with a larger text size, What's new and other pop-ups could run off the top and bottom of the window, hiding the title and the Done button. Now they always fit: the title and buttons stay in view and only the middle scrolls.

### Changed
- **Reports is shorter.** Top places this month is gone; By category already covers where the money went.

## 1.5.9 — Dec 7, 2026
*Balance tap is back*

### Changed
- **Tap your balance to update it.** On Home, tap the checking amount (or Update balance under it) to type a new balance, like before the new look.
- **Updates are easy to spot.** When a new version is out, a big banner at the top names it, with an Update now button. It used to be a small strip at the bottom.

## 1.5.8 — Dec 7, 2026
*iPhone tidy-up*

### Fixed
- **Amounts in opened rows look right again.** 1.5.7 made some of them small and grey; they're back to normal.
- **Tidier on iPhone.** The Bills calendar legend has every dot and the selected day reads as a list. Stat tiles line up, the Subscriptions table fits, notes in Budget rows don't indent, tags in Activity wrap instead of being cut off, and cards have a little more room.

## 1.5.7 — Dec 7, 2026
*Hidden, neatly*

### Changed
- **Hidden amounts look clean.** With the eye button on, every dollar amount shows as $•••• in its own size and colour, instead of a blur. It now covers every page, including the new Home, Budget, Net worth and the month strip, plus pop-ups and amounts inside sentences.

## 1.5.6 — Dec 7, 2026
*Lined up*

### Changed
- **Rows line up again.** Lists you tap to open are one rounded panel with thin lines between rows, with the same spacing on Home, Budget, Net worth, Goals and Debts.
- **Budget categories say how they're doing.** Each one shows what's left (or how much you're over), what you've spent of the limit, and a tag: a bill past due, a bill due soon, over, all used, or on track.
- **Late bills are red.** A bill past its due date now shows in red on Bills, in your month's plan and on its category, instead of amber.
- **Tidier pages.** The month strip fits every month on a computer and three whole months on a phone. Headings, cards, stat tiles and account cards share one edge. The net worth number fits on a phone.

## 1.5.5 — Dec 7, 2026
*A new look*

### New
- **Set aside from this paycheck.** When you log a paycheck, choose a savings goal and an amount that goes to another account. It's added to the goal and shown on that paycheck in Budget.
- **Take-home on the hours screen.** Type what actually reached your bank, and Rampart uses it for that paycheck.

### Changed
- **A new look.** One look: a black base with sage, sky and soft pink. Each main page opens with a big summary card, and lists are rows you tap to open. Behavior and numbers are unchanged.
- **A new logo.** The Ring logo is on the header, the loading screen and the Home Screen icon.
- **Today is now Home, and Goals & debts is now Progress.**
- **Home has one checking number**, with Bills before payday, Free to spend and Needs you as rows you can open. The Next 60 days card moved off Home.
- **Budget is redone**: a summary card, your month's plan opening to the items behind each total, and each category as a row with its limit, roll over and transactions.
- **Paychecks fold**: only the next paycheck is open.
- **Net worth**: summary card and rows that open to the real items behind them.
- **Reports**: spending summary, rows you can open, and a Month / Year switch. Year in review now lives here.
- **The category window** shows what's left at the top, and each transaction opens to an Edit button.
- **Setup no longer marks any bill paid on its own.**
- **About me** is longer.

## 1.5.1 — Dec 7, 2026
*Bills, laid out by payday*

### Changed
- **Bills is laid out by payday.** This month's bills run in date order, and each payday is a marker with what's coming in. Under it you see which bills that paycheck covers, what's still to pay and what's left of the paycheck.
- **A Today line** shows where you are in the month, so what's behind you and what's coming up are easy to tell apart.
- **Cleaner rows.** Each bill has an icon, its category, status, amount and due date in one slim row. Past-due bills get a red edge, and bills due soon are tinted.
- **Mark paid and Edit are on each row.** The **•••** button holds Payment arrangement, Pause and Delete. Marking a bill paid still only marks it paid; it never changes a balance.
- **On the phone**, tap the round tick to mark a bill paid, or tap the bill for all its options.
- Bills taken out of your paycheck, bills not due this month and paused bills sit below the timeline in the same style.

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

## Life

Life, Rampart's food, meals and habits section, keeps its own version numbers.

### Life 1.7 — Dec 10, 2026
*Restaurant food, typed the way you say it*

- Chick-fil-A, Bojangles, McDonald's, Burger King and Taco Bell menu items are built in and work offline.
- Quick add understands lines like "I had an egg white grill from chick fila".

### Life 1.6 — Dec 8, 2026
*Trimmed for the public release*

- **Life Labs is closed:** the Fasting timer and Household sharing are gone. Their data stays in the save file.

### Life 1.5.1 — Dec 8, 2026
*No more frozen scans*

- **Fixed: the scanner froze while looking up a barcode** when Open Food Facts was slow. Each try now has a 6-second limit (about 12 in all), with a Cancel button and the barcode shown; with no answer, the type-it-in form opens with the barcode kept.
- 12-digit UPCs are also tried in their 13-digit form, and a busy (429/5xx) answer gets one retry.
- Live reading paces itself to the phone's speed.

### Life 1.5 — Dec 8, 2026
*A barcode scanner that reads small packages*

- **Fixed: small packages scan.** UPC-E codes (the short 8-digit barcode on small packages) were checked as EAN-8 and quietly skipped. They're now expanded to their full UPC-A form, checked, and looked up that way.
- **A new barcode reader:** zxing-wasm 3.1.8 (zxing-cpp for WebAssembly, MIT/Apache-2.0), served by Rampart and kept offline (`site/zxing_reader.wasm`). Reads tiny, sideways and upside-down codes at full detail. The old reader stays as a backup.
- **Zoom (starts at 2× when the camera allows), a light button, Take a photo instead,** and a hint when it's still looking.

### Life 1.4 — Dec 8, 2026
*Ten Labs tools join Life*

- **On Food:** faster logging (copy yesterday, saved meals), barcode scanning, a target that learns, and in Meal planning: recipes from a link, count a recipe's calories, food and money, and the grocery list by aisle with a pantry.
- **On Habits and Today:** Kinder habits (rest days, "N times a week"), Fasting at the bottom of Habits (the timer shows on Today only during a fast), and Your week in review.
- **Life Labs is down to Household sharing**, which stays until it's tested on two phones.

### Life 1.3 — Dec 8, 2026
*Labs, checked*

- **Fixed: Recipes count their calories** counts ingredients as recipes list them (raw meat, dry pasta and rice, flour, canned goods, pantry staples). Five test recipes land within 2% of the USDA math.
- **Fixed: Life reminders and Kinder habits** work together: no nudge on a rest day, and "N times a week" habits only nudge when the week is running out of days.
- **Fixed: Grocery aisles** put juice with drinks and spices in the pantry.
- **Behind the scenes:** automated checks for every Labs tool (`tools/qa/labs_test.py`), run on every update.

### Life 1.2 — Dec 8, 2026
*Recipes from a link, and tighter rows*

- **Recipes from a link** (Life Labs): paste a recipe's web address and Life saves it to Recipes by itself, with its name, servings, time, ingredients, steps, and calories and protein when the site lists them. Each saved recipe keeps an Open on the site button. Only the link goes to your own relay, which returns just the recipe. (Relay: new `POST /v1/recipe`; it updates itself if you deploy from GitHub.)

- **Protein to go:** bars for protein, carbs, fat, fiber (14g per 1,000 calories) and sodium (2,300mg limit) with what's left, where today's calories came from, protein by meal, and high-protein foods you've logged before that still fit today. Tap one to log it.
- **Dinner tonight and recipes:** a serving's numbers in one compact row, its calorie split, and how it fits in today's calories and protein. Ingredients and steps side by side on a computer.
- **My foods** open to the same compact row.

### Life 1.1 — Dec 8, 2026
*Your body*

- **Food and Meals are one page:** your food log on top, meal planning (dinners, recipes, grocery list) at the bottom of Food.
- **Your body** on the Food page: body fat, waist to height, BMI and the healthy weight range for your height.
- **Body fat from a tape measure:** neck and waist (plus hips for women), using the U.S. Navy method, usually within 3–4% of a lab scan. Shows fat and lean pounds. Measurements keep their dates.
- **Your burn and goal:** daily and resting burn, pounds to your goal, your pace from the last 4 weeks of weigh-ins, and the date you'd reach your goal at that pace.
- **Your burn, measured:** after about 3 weeks of logging and weighing in, Life works out your real burn from what you ate and how your weight moved.
- **A heads-up if you're losing more than 1% of your weight a week.**
- **Fixed:** the Food and money card in Life Labs could break apart when an amount started with $1.
- **A more accurate target:** with body fat known, the calorie target starts from your lean mass (Katch-McArdle).

### Life 1.0 — Dec 8, 2026
*The first release*

- **Today:** calories left, water, tonight's dinner, and today's habits and to-dos in one place.
- **Food:** a log by meal with quick add ("2 eggs breakfast"), about 5,400 everyday foods from the USDA's FoodData Central with real portions, your own foods first in search, a daily calorie and protein target (never below 1,500 calories for men or 1,200 for women), weight and water.
- **Meals:** a week of dinners, recipes with calories per serving you can log in one tap, and a grocery list.
- **Habits:** habits for the days you pick, with streaks, and to-dos with dates that turn red when late.
- **Life reminders:** habits you haven't checked off and to-dos that are due, on your phone at the hour you pick. They say Life in the title, use the Life icon, open Life's Today page, and never replace a bill reminder. Names are locked on your phone before they reach your relay.
- **Life Labs:** eleven ideas, each with its own switch, all starting off: faster logging, a target that learns, a fasting timer, barcode scanning, food and money, recipes that count their calories, paste a recipe, grocery aisles and pantry, household sharing, kinder habits, and a weekly check-in.
- **Your data:** stored in your save file with everything else, synced the same way, and each person in the save file has their own Life. Only barcode scanning and household sharing go online, and only when you switch them on.
