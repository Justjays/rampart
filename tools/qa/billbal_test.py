#!/usr/bin/env python3
"""Labs check: "take a bill out of a balance when I mark it paid" (off by default).

  python3 tools/qa/billbal_test.py      # exits 1 if anything fails
"""
import asyncio, functools, http.server, json, os, sys, threading
from playwright.async_api import async_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "site")
PORT = 8798

# Shared setup: one fixed $100 bill due this month, unpaid, and checking set to $1,000 three days ago.
SETUP = """
  S.balAuto = false; S.billBal = false;
  const ym = thisMonth(), at0 = Date.now() - 3 * 864e5; S.acctBal.checking = {amount: 1000, at: at0};
  const b = {id: 'tb1', name: 'Test Power', amount: 100, dueDay: 15, freq: 'monthly', paid: {}, arr: {}}; S.bills.push(b);
  const key = 'b|tb1|' + ym, sub = () => document.querySelector('#mok').click(), open = () => document.querySelector('#modal').open;
  const bal = () => S.acctBal.checking.amount;
"""
CHECKS = {
  "Off by default: marking paid only ticks it off": """(() => {""" + SETUP + """
    payOb(key); return [!!b.paid[ym] && bal() === 1000 && !open(), {paid: b.paid[ym], bal: bal(), open: open()}]; })()""",
  "On: takes the bill out of checking, keeps the 'updated' time, Home shows it": """(() => {""" + SETUP + """
    S.billBal = true; payOb(key); const asked = open(), txt = document.querySelector('#mbody').innerText; sub();
    view = 'dashboard'; render(); const home = document.querySelector('#view').innerText.includes('$900.00');
    return [asked && /1,000\\.00 → \\$900\\.00/.test(txt) && bal() === 900 && S.acctBal.checking.at === at0 && b.balAdj[ym].amt === 100 && home && S.transactions.length === S.transactions.length, {asked, bal: bal(), at: S.acctBal.checking.at === at0, home, txt: txt.slice(0, 200)}]; })()""",
  "Mark unpaid puts it back": """(() => {""" + SETUP + """
    S.billBal = true; payOb(key); sub(); payOb(key); return [!b.paid[ym] && bal() === 1000 && !b.balAdj, {bal: bal(), adj: b.balAdj}]; })()""",
  "Toast Undo puts it back": """(() => {""" + SETUP + """
    S.billBal = true; payOb(key); sub(); document.querySelector('#toastUndo').click(); return [!b.paid[ym] && bal() === 1000, {bal: bal()}]; })()""",
  "No double count: a hand update after marking paid is never changed by un-marking": """(() => {""" + SETUP + """
    S.billBal = true; payOb(key); sub(); S.acctBal.checking = {amount: 912.34, at: Date.now()}; payOb(key);
    return [!b.paid[ym] && bal() === 912.34 && !b.balAdj, {bal: bal()}]; })()""",
  "'Don't change any balance' leaves it alone": """(() => {""" + SETUP + """
    S.billBal = true; payOb(key); document.querySelector('#bbAcct').value = ''; sub(); payOb(key);
    return [bal() === 1000 && !b.paid[ym] && !b.balAdj, {bal: bal()}]; })()""",
  "A card: paying with it adds to what's owed": """(() => {""" + SETUP + """
    S.billBal = true; S.acctBal.democard.amount = -500; payOb(key); document.querySelector('#bbAcct').value = 'democard'; sub();
    const ok1 = S.acctBal.democard.amount === -600 && bal() === 1000; payOb(key); return [ok1 && S.acctBal.democard.amount === -500, {card: S.acctBal.democard.amount}]; })()""",
  "Variable bill: takes the amount you type": """(() => {""" + SETUP + """
    S.billBal = true; b.variable = true; payOb(key); const i = document.querySelector('#mform [name=amt]'); i.value = '87.65'; i.dispatchEvent(new Event('input')); sub();
    return [bal() === 912.35 && b.balAdj[ym].amt === 87.65, {bal: bal(), adj: b.balAdj}]; })()""",
  "Split bill: takes only your share": """(() => {""" + SETUP + """
    S.billBal = true; b.split = {share: 50}; const want = r2(100 * shareOf(b)); payOb(key); sub(); return [bal() === r2(1000 - want), {bal: bal(), want}]; })()""",
  "Auto balance mode: never offered (it already handles bills its own way)": """(() => {""" + SETUP + """
    S.billBal = true; S.balAuto = true; const before = acctBalance('checking'); payOb(key);
    return [!open() && !!b.paid[ym] && acctBalance('checking') === before && !b.balAdj, {open: open()}]; })()""",
  "Switching to auto later doesn't count a linked bank charge twice": """(() => {""" + SETUP + """
    S.billBal = true; payOb(key); sub();
    const t = {id: 'bk1', date: todayISO(), type: 'expense', amount: 100, desc: 'TEST POWER', src: 'bank', acct: 'checking', created: Date.now() + 5}; S.transactions.push(t); b.paid[ym] = 'bk1';
    S.balAuto = true; const a = acctBalance('checking'); return [a === 900, {a}]; })()""",
  "Deleting the linked transaction puts the money back too": """(async () => {""" + SETUP + """
    S.billBal = true; payOb(key); sub(); S.transactions.push({id: 'bk2', date: todayISO(), type: 'expense', amount: 100, desc: 'x', src: 'bank', created: Date.now()}); b.paid[ym] = 'bk2';
    const p = actions.delTx('bk2'); await new Promise(r => setTimeout(r, 50)); document.querySelector('#askYes').click(); await p;
    return [!b.paid[ym] && bal() === 1000, {bal: bal(), paid: b.paid[ym]}]; })()""",
  "Settings switch turns it on and off; hidden in auto mode": """(() => {""" + SETUP + """
    view = 'settings'; stTab = 'accounts'; render(); const cb = document.querySelector('[data-billbal]'); cb.click(); const on = S.billBal === true;
    render(); document.querySelector('[data-billbal]').click(); const off = S.billBal === false; S.balAuto = true; render();
    return [on && off && !document.querySelector('[data-billbal]'), {on, off}]; })()""",
  "A tampered backup can't plant bad balance records": """(async () => {
    const d = await buildPackage(); d.billBal = 'yes'; d.bills[0].balAdj = {'2026-12': {acct: 'checking', amt: 'x"><img src=x onerror=1>', at: 1}, 'bad': {acct: 'checking', amt: 5, at: 1}, '2026-11': {acct: 'checking', amt: 25, at: 7}}; d.bills[0].balAcct = {x: 1};
    await applyPackage(d); const b = S.bills[0];
    return [S.billBal === false && b.balAdj && Object.keys(b.balAdj).join() === '2026-11' && b.balAcct === undefined, {billBal: S.billBal, adj: b.balAdj}]; })()""",
}

async def main():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Quiet, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    failed = 0
    async with async_playwright() as p:
        kw = {"args": ["--no-sandbox", "--headless=new"]}
        if os.environ.get("CHROME"): kw["executable_path"] = os.environ["CHROME"]
        browser = await p.chromium.launch(**kw)
        for name, js in CHECKS.items():
            pg = await browser.new_page(viewport={"width": 1400, "height": 900}); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(f"http://127.0.0.1:{PORT}/"); await pg.wait_for_function("typeof actions === 'object' && typeof render === 'function'")
            await pg.evaluate("actions.loadDemo()"); await pg.wait_for_timeout(400)
            try: ok, detail = await pg.evaluate(js)
            except Exception as e: ok, detail = False, f"error: {e}"
            if errs: ok, detail = False, {"script errors": errs[:3], "detail": detail}
            failed += 0 if ok else 1
            print(f"  {'pass' if ok else 'FAIL'}  {name}" + ("" if ok else f"\n        {json.dumps(detail, default=str)[:500]}"))
            await pg.close()
        await browser.close()
    print("all passed" if not failed else f"{failed} failed"); sys.exit(1 if failed else 0)

asyncio.run(main())
