#!/usr/bin/env python3
"""Labs checks: every Money and Life Labs tool, with numbers worked out by hand.

Opens the app in a real browser (Chromium through Playwright), loads sample data, and runs each tool's math
against answers worked out separately in the comments below. Also opens every Labs page on a computer-sized
and a phone-sized window and fails on any script error.

  pip install playwright && python3 -m playwright install chromium
  python3 tools/qa/labs_test.py            # exits 1 if anything fails
  CHROME=/usr/bin/google-chrome python3 tools/qa/labs_test.py   # use an installed Chrome instead
"""
import asyncio, functools, http.server, json, os, sys, threading
from playwright.async_api import async_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "site")
PORT = 8799

# Each check is JavaScript that returns [ok, detail]. It runs after sample data is loaded, in a fresh page.
CHECKS = {
  # ---------------- Money Labs ----------------
  "Was I paid right? flags short, extra and right": """(() => {
    const tol = paidTol(1000), r = paidVerdict(1000, 1000), s = paidVerdict(1000, 1000 - tol - 5), m = paidVerdict(1000, 1000 + tol + 5);
    return [r.k === 'right' && s.k === 'short' && m.k === 'more' && Math.abs(s.diff + tol + 5) < .01, {tol, r: r.k, s: [s.k, s.diff], m: [m.k, m.diff]}]; })()""",
  "Lean-paycheck plan uses your own floor when you set one": """(() => { LEANP().floor = 1500; const f = leanFloor(); return [f.floor === 1500 && f.own, f]; })()""",
  # 2026 federal, single, $60,000 wages: taxable 60,000 - 16,100 = 43,900.
  # 10% of 12,400 = 1,240; 12% of (43,900 - 12,400) = 3,780; total 5,020.
  "Tax estimator: 2026 federal brackets (single, $60k wages = $5,020)": """(() => { const t = bracketTax(60000 - FED.std.s, FED.b.s); return [Math.round(t) === 5020, t]; })()""",
  # What would it take: $1,000 at overtime take-home of rate x 1.5 x (1 - deductions)
  # Hourly at $20 with your deductions d: overtime take-home = 20 x 1.5 x (1 - d) an hour; $1,000 / that = the hours.
  # Salary: $1,000 / take-home per paycheck = the paychecks.
  "What would it take? hours (hourly) and paychecks (salary) match hand math": """(() => {
    S.payType = 'hourly'; S.shifts = Object.assign({}, S.shifts || {}, {rate: 20, otMult: 1.5, wh: 20}); TAKE().amount = 1000; TAKE().goal = ''; TAKE().by = '';
    view = 'goals'; render();
    const wh = whPct() / 100, otHr = Math.round(20 * 1.5 * (1 - wh) * 100) / 100, wantH = Math.round(1000 / otHr * 10) / 10, hourly = document.querySelector('#view').innerText.includes(wantH + ' hrs');
    S.payType = 'salary'; S.pay = Object.assign({}, S.pay || {freq: 'biweekly'}, {amount: 1600}); render();
    const wantP = Math.round(1000 / 1600 * 10) / 10, salary = document.querySelector('#view').innerText.includes(String(wantP));
    return [hourly && salary, {wh, otHr, wantH, hourly, wantP, salary}]; })()""",
  "Turning a Money Labs tool off keeps its data": """(() => {
    const L = LB(); L.on.back = true; L.back = L.back || {}; const before = JSON.stringify(L.back); L.on.back = false; save(); const after = JSON.stringify(LB().back);
    return [before === after, {before: before.slice(0, 60)}]; })()""",

  # ---------------- Life Labs ----------------
  "Faster logging: copy yesterday copies every item and its calories": """(() => {
    const d = LP(), y = addDays(todayISO(), -1), t = todayISO(); d.log[y] = [{id: 'a', name: 'Eggs', cal: 140, p: 12, qty: 2, meal: 'breakfast'}, {id: 'b', name: 'Toast', cal: 80, p: 3, qty: 1, meal: 'breakfast'}]; d.log[t] = [];
    const add = lplCopy(y, t, ''); const cal = lpTotals(t).cal; return [add.length === 2 && cal === 360 && d.log[t][0].id !== 'a', {n: add.length, cal}]; })()""",
  # 21 days at 2,000 a day while the trend falls 0.5 lb a week (1/14 lb a day):
  # burn = 2,000 + (0.5/7) x 3,500 = 2,250. Goal lose 1 lb a week: 2,250 - 500 = 1,750 (above the 1,500 floor).
  "A target that learns: 2,000 a day and -0.5 lb a week means a 2,250 burn": """(() => {
    const d = LP(), td = todayISO(); Object.assign(d.me, {sex: 'm', age: 40, heightIn: 70, weight: 200, act: '1.375', goal: 'lose1'}); d.log = {}; d.weights = [];
    for (let i = 21; i >= 1; i--) { const day = addDays(td, -i); d.log[day] = [{id: 'x' + i, name: 'Day', cal: 2000, p: 100, qty: 1, meal: 'lunch'}]; }
    for (let i = 21; i >= 0; i -= 3) d.weights.push({date: addDays(td, -i), lb: Math.round((200 - (21 - i) * 0.5 / 7) * 100) / 100});
    const a = lplAdapt(); return [a.ready && a.burn === 2250 && a.sug === 1750, {burn: a.burn, sug: a.sug, logged: a.logged}]; })()""",
  "Fasting timer shows how long you've gone": """(() => { LPL().on.fast = true; LPL().fast = {start: Date.now() - 10 * 36e5 - 5 * 6e4, goal: 16}; const h = lplFastHTML(); return [/10h\\s*5m|10h 5m|10h 05m/.test(h.replace(/<[^>]*>/g, ' ')), h.replace(/<[^>]*>/g, ' ').replace(/\\s+/g, ' ').slice(0, 120)]; })()""",
  # UPC-A 036000291452: odd places 0+6+0+2+1+5 = 14, x3 = 42; even places 3+0+0+9+4 = 16; 58 -> check digit 2.
  "Barcode scanning: check digits and UPC/EAN as the same product": """(() => {
    const ok = lpCodeOk('036000291452'), bad = lpCodeOk('036000291453'), same = lpCodeKey('0036000291452') === lpCodeKey('036000291452');
    return [ok && !bad && same, {ok, bad, same}]; })()""",
  # UPC-E 0425261 + check 4 expands to UPC-A 042100005264 (0 42 1 0000 526 4). Read as EAN-8 its check would be 0, so
  # before Life 1.5 every such code was rejected. Then: draw a small UPC-E and a small sideways UPC-A, and read them back.
  "Barcode scanning: small UPC-E codes and sideways codes read": """(async () => {
    const norm = [lpCodeNorm('04252614'), lpCodeNorm('0042100005264', 'UPCE'), lpCodeNorm('96385074'), lpCodeNorm('04252615')];
    const L = {0:'0001101',1:'0011001',2:'0010011',3:'0111101',4:'0100011',5:'0110001',6:'0101111',7:'0111011',8:'0110111',9:'0001011'}, G = {}, R = {};
    for (const k in L) { R[k] = L[k].replace(/./g, b => b === '0' ? '1' : '0'); G[k] = R[k].split('').reverse().join(''); }
    const upce = '101' + 'EOEEOO'.split('').map((p, i) => (p === 'E' ? G : L)['425261'[i]]).join('') + '010101';
    const upca = c => '101' + c.slice(0, 6).split('').map(d => L[d]).join('') + '01010' + c.slice(6).split('').map(d => R[d]).join('') + '101';
    const frame = (bits, mod, turn) => { const c = document.createElement('canvas'); c.width = 1920; c.height = 1080; const x = c.getContext('2d');
      x.fillStyle = '#777'; x.fillRect(0, 0, 1920, 1080); const w = (bits.length + 18) * mod, h = 60 * mod; x.save(); x.translate(960, 540); if (turn) x.rotate(Math.PI / 2);
      x.fillStyle = '#fff'; x.fillRect(-w / 2, -h / 2 - 10, w, h + 20); x.fillStyle = '#000'; [...bits].forEach((b, i) => { if (b === '1') x.fillRect(-w / 2 + (9 + i) * mod, -h / 2, mod, h); }); x.restore(); return c; };
    const zx = await lpZxReady(); if (!zx) return [false, 'the WebAssembly reader did not load'];
    const read = async c => { for (const crops of [[[.6, .45, 1400]], [[1, 1, 1920]], [[.32, .26, 0, 2.2]]]) { const r = await lpScanRead(c, 1920, 1080, null, crops, zx); if (r) return r; } return ''; };
    const a = await read(frame(upce, 2, false)), b = await read(frame(upca('036000291452'), 2, true));
    const ok = norm[0] === '042100005264' && norm[1] === '042100005264' && norm[2] === '96385074' && norm[3] === '' && a === '042100005264' && b === '036000291452';
    return [ok, {norm, upce: a, sideways: b}]; })()""",
  "Food and money: groceries and eating out add up": """(() => {
    const cat = n => (S.categories.find(c => c.name === n) || {}).id;
    const g = cat('Groceries'), o = cat('Dining Out'); if (!g || !o) return [false, 'sample data lacks Groceries or Dining Out'];
    S.transactions.push({id: 'q1', type: 'expense', amount: 100, date: '2030-01-05', catId: g}, {id: 'q2', type: 'expense', amount: 50, date: '2030-01-06', catId: g}, {id: 'q3', type: 'expense', amount: 30, date: '2030-01-07', catId: o});
    const r = lplSpend('2030-01-01', '2030-01-31'); return [r.g === 150 && r.o === 30 && r.gn === 2 && r.on === 1, r]; })()""",
  "Recipes count their calories: reads amounts and units": """(() => {
    const a = lplIng('1 ½ cups cooked white rice'), b = lplIng('2 lb boneless chicken breast'), c = lplIng('3 cloves garlic, minced'), e = lplIng('1/2 tsp salt');
    const ok = a.qty === 1.5 && a.unit === 'cup' && Math.abs(b.qty * b.per - 907.2) < .1 && b.name === 'chicken breast' && c.qty === 3 && c.unit === 'each' && c.name === 'garlic' && Math.abs(e.qty - .5) < 1e-9 && e.unit === 'cup';
    return [ok, {a, b: [b.qty, b.per, b.name], c: [c.qty, c.unit, c.name], e: [e.qty, e.unit]}]; })()""",
  # Whole recipes, as bought (raw meat, dry pasta), against USDA totals worked by hand:
  # chicken & rice 454 g raw breast 545 + 2 cups cooked rice 411 + 1 cup broccoli 31 + 2 tbsp oil 239 = 1,226;
  # spaghetti 1 lb dry 1,684 + 1 lb 80/20 beef 1,153 + 24 oz jar marinara 340 + 1/2 cup parmesan 216 = 3,393;
  # pancakes 1.5 cups flour 683 + 2 tbsp sugar 97 + 1.25 cups 2% milk 153 + 1 egg 72 + 3 tbsp butter 305 = 1,310.
  # And lookalikes: rice vinegar isn't rice, almond milk isn't dairy milk, chicken broth isn't chicken, salt isn't a granola bar.
  "Recipes count their calories: whole recipes within 2% of hand math": """(async () => {
    await lpUsdaLoad(); const total = ing => lplSum(lplRcalRows({id: 'qa' + Math.random(), ing: ing.join('\\n')}).filter(x => x.u).map(x => x.cal));
    const got = {rice: total(['1 lb boneless skinless chicken breast', '2 cups cooked white rice', '1 cup broccoli florets', '2 tbsp olive oil', '1 tsp salt']),
      spag: total(['1 lb spaghetti', '1 lb ground beef', '1 jar marinara sauce', '1/2 cup grated parmesan']),
      cakes: total(['1 1/2 cups all-purpose flour', '2 tbsp sugar', '1 1/4 cups milk', '1 egg', '3 tbsp butter, melted'])};
    const want = {rice: 1226, spag: 3393, cakes: 1310}, off = Object.keys(want).filter(k => Math.abs(got[k] - want[k]) / want[k] > .02);
    const name = l => { const p = lplIng(l), u = lplRawFind(p); return u ? u.key : 'usda'; };
    const look = {v: name('2 tbsp rice vinegar'), m: name('1 cup almond milk'), b: name('2 cups chicken broth'), s: name('1 tsp salt')};
    const lookOk = look.v === 'vinegar' && look.m === 'plantmilk' && look.b === 'chbroth' && look.s === 'salt';
    return [!off.length && lookOk, {got, want, look}]; })()""",
  "Recipes from a link or text: finds the link, and sorts pasted text": """(() => {
    const L1 = lpLinkOf('https://www.allrecipes.com/recipe/123/tacos/'), L2 = lpLinkOf('Check this out https://site.com/r/1'), L3 = lpLinkOf('Taco Tuesday\\nServes 4');
    const p = lplParse('Taco Tuesday\\nServes 4\\nIngredients\\n1 lb ground turkey\\n8 taco shells\\n1 cup cheese\\nDirections\\nBrown the turkey.\\nFill the shells.');
    const ok = L1 && L2 === 'https://site.com/r/1' && !L3 && p.name === 'Taco Tuesday' && p.servings === 4 && p.ing.split('\\n').length === 3 && p.steps.split('\\n').length === 2;
    return [ok, {L1, L2, L3, p}]; })()""",
  "Grocery aisles: common items land in the right aisle": """(() => {
    const want = {'frozen peas': 'frozen', 'paper towels': 'home', 'chicken broth': 'pantry', 'peanut butter': 'pantry', 'ground beef': 'meat', 'eggs': 'dairy', 'cream cheese': 'dairy', 'tortillas': 'bakery',
      'bananas': 'produce', 'bell pepper': 'produce', 'orange juice': 'drinks', 'garlic powder': 'pantry', 'black pepper': 'pantry', 'ice cream': 'frozen', 'tomato sauce': 'pantry', 'coffee': 'drinks'};
    const bad = Object.entries(want).filter(([k, v]) => lplAisle(k) !== v).map(([k, v]) => `${k}: ${lplAisle(k)} (want ${v})`); return [!bad.length, bad]; })()""",
  "Household sharing: merges item by item": """(() => {
    const n = Date.now(), A = {items: {'g:1': {v: '"milk"', u: n - 5000}, 'r:1': {v: '"recipe v1"', u: n - 4000}, 'g:3': {v: '"bread"', u: n - 3000}}, tomb: {'g:4': n - 1000}, order: ['g:1', 'r:1', 'g:3']};
    const B = {items: {'g:2': {v: '"eggs"', u: n - 4500}, 'r:1': {v: '"recipe v2"', u: n - 2000}, 'g:4': {v: '"apples"', u: n - 2000}, 'g:3': {v: '"bread"', u: n - 3000}}, tomb: {}, order: ['g:2', 'r:1', 'g:4', 'g:3']};
    const M = hhMerge(A, B), C = hhMerge(M, {items: {'g:4': {v: '"apples again"', u: n}}, tomb: {}, order: ['g:4']});
    const ok = M.items['g:1'] && M.items['g:2'] && M.items['r:1'].v === '"recipe v2"' && !M.items['g:4'] && M.tomb['g:4'] && Object.keys(M.items).length === 4 && C.items['g:4'] && !C.tomb['g:4'];
    return [ok, {items: Object.keys(M.items), tomb: Object.keys(M.tomb), readded: !!C.items['g:4']}]; })()""",
  # Daily habit done on 0,1,2 days ago, rested 3 days ago, done 4 and 5, missed 6.
  # Kinder habits (always on since 1.4): the rest day doesn't break it, so the streak is 5, not 3.
  "Kinder habits: a rest day keeps the streak": """(() => {
    const d = LP(), td = todayISO(), h = {id: 'kh', name: 'Walk', days: [], created: addDays(td, -30)}; d.habits = [h]; d.done = {}; LPL().skip = {};
    [0, 1, 2, 4, 5].forEach(i => { d.done[addDays(td, -i)] = ['kh']; }); LPL().skip[addDays(td, -3)] = ['kh'];
    const on = lpStreak(h); return [on === 5, {on}]; })()""",
  # "Gym 3 times a week", nothing done yet: Monday has 7 days left, so no nudge; Friday has 3 left, so nudge; Sunday nudges.
  # After 3 sessions it never nudges. A rest day never nudges.
  "Kinder habits: reminders only nudge when the week runs out of days": """(() => {
    const d = LP(), td = todayISO(), mon = lplWeekStart(addDays(td, 7)), fri = addDays(mon, 4), sun = addDays(mon, 6), h = {id: 'g3', name: 'Gym', days: [], perWeek: 3, created: addDays(td, -30)};
    d.habits = [h]; d.done = {}; LPL().skip = {}; LPL().on.kind = true;
    const a = lpNeeds(h, mon), b = lpNeeds(h, fri), c = lpNeeds(h, sun); [mon, addDays(mon, 1), addDays(mon, 2)].forEach(x => { d.done[x] = ['g3']; }); const done3 = lpNeeds(h, sun);
    const daily = {id: 'dr', name: 'Read', days: [], created: addDays(td, -30)}; LPL().skip[sun] = ['dr']; const rest = lpNeeds(daily, sun);
    return [!a && b && c && !done3 && !rest, {mon: a, fri: b, sun: c, after3: done3, rested: rest}]; })()""",
  "Weekly check-in: averages the days you logged": """(() => {
    const d = LP(), td = todayISO(); d.log = {}; d.log[addDays(td, -2)] = [{id: 'w1', name: 'A', cal: 2000, qty: 1, meal: 'lunch'}]; d.log[addDays(td, -4)] = [{id: 'w2', name: 'B', cal: 1800, qty: 1, meal: 'lunch'}];
    const w = lplWeekData(); return [w.logged === 2 && Math.round(w.cal) === 1900, {logged: w.logged, cal: w.cal}]; })()""",

  # ---------------- Life basics the Labs tools lean on ----------------
  # Navy, male, height 70, neck 16.5, waist 40: 86.010 log10(23.5) - 70.041 log10(70) + 36.76 = 25.45%.
  "Your body: Navy body fat and BMI": """(() => {
    const d = LP(); Object.assign(d.me, {sex: 'm', age: 35, heightIn: 70}); d.weights = [{date: todayISO(), lb: 215.2}]; d.meas = [{date: todayISO(), neck: 16.5, waist: 40}];
    const B = lpBody(true); return [B.bf === 25.5 && B.bmi === 30.9, {bf: B.bf, bmi: B.bmi, lean: B.lean}]; })()""",
  "Daily target never goes below the safe minimum": """(() => {
    const d = LP(); d.weights = []; Object.assign(d.me, {sex: 'f', age: 70, heightIn: 58, weight: 95, act: '1.2', goal: 'lose1', calOverride: ''}); d.meas = [];
    const t = lpTargets(); return [t && t.cal >= 1200, t && t.cal]; })()""",
}

async def main():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Quiet, directory=ROOT)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url, failed = f"http://127.0.0.1:{PORT}/", 0
    async with async_playwright() as p:
        kw = {"args": ["--no-sandbox"]}
        if os.environ.get("CHROME"): kw["executable_path"] = os.environ["CHROME"]
        browser = await p.chromium.launch(**kw)

        async def fresh(w=1400, h=900):
            pg = await browser.new_page(viewport={"width": w, "height": h}); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(url); await pg.wait_for_function("typeof actions === 'object' && typeof render === 'function'")
            await pg.evaluate("actions.loadDemo()"); await pg.evaluate("lpUsdaLoad()"); await pg.wait_for_timeout(600)
            return pg, errs

        print("Math and behavior")
        for name, js in CHECKS.items():
            pg, errs = await fresh()
            try: ok, detail = await pg.evaluate(js)
            except Exception as e: ok, detail = False, f"error: {e}"
            if errs: ok, detail = False, {"script errors": errs[:3], "detail": detail}
            failed += 0 if ok else 1
            print(f"  {'pass' if ok else 'FAIL'}  {name}" + ("" if ok else f"\n        {json.dumps(detail, default=str)[:400]}"))
            await pg.close()

        print("Every Labs tool and its new home opens without errors")
        homes = ["reports", "bills", "goals", "labs", "lifetoday", "lifefood", "lifehabits", "lifelabs", "lifeimport", "lifecalc", "lifecosts", "lifepantry", "lifesaved", "lifeburn", "lifefast", "lifekind", "lifeweek"]
        for w, h, label in [(1400, 900, "computer"), (390, 844, "phone")]:
            for pay in ["hourly", "salary"]:
                pg, errs = await fresh(w, h)
                await pg.evaluate(f"S.payType = '{pay}'; if ('{pay}' === 'hourly') S.shifts = Object.assign({{}}, S.shifts || {{}}, {{rate: 20}}); save();")
                bad = []
                for v in homes:
                    errs.clear(); n = await pg.evaluate(f"(() => {{ view = '{v}'; render(); return document.querySelector('#view').innerText.length; }})()")
                    if n < 150 or errs: bad.append(f"{v}: {errs[:2] or 'nearly empty'}")
                money = await pg.evaluate("LAB_GROUPS.flatMap(g => g[1])"); life = await pg.evaluate("LPL_GROUPS.flatMap(g => g[1])")
                for k in money:
                    errs.clear(); await pg.evaluate(f"(() => {{ const L = LB(); L.on['{k}'] = true; labOpenSet = new Set(['{k}']); view = 'labs'; render(); }})()")
                    if errs: bad.append(f"Labs {k}: {errs[:2]}")
                for k in life:
                    errs.clear(); await pg.evaluate(f"(() => {{ LPL().on['{k}'] = true; lplOpenSet = new Set(['{k}']); view = 'lifelabs'; render(); }})()")
                    if errs: bad.append(f"Life Labs {k}: {errs[:2]}")
                failed += len(bad)
                print(f"  {'pass' if not bad else 'FAIL'}  {label}, {pay}: {len(homes)} pages" + ("" if not bad else "\n        " + "\n        ".join(bad)))
                await pg.close()
        await browser.close()
    srv.shutdown()
    print(f"\n{'All Labs checks passed.' if not failed else f'{failed} check(s) failed.'}")
    sys.exit(1 if failed else 0)

asyncio.run(main())
