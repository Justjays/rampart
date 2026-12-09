#!/usr/bin/env python3
"""Refresh site/index.html's security stamp after ANY edit to it.

The page carries a Content-Security-Policy that only lets the app's own script run (matched by its SHA-256
hash), plus a build stamp the app uses to spot new versions. Edit the script without re-running this and the
app shows a blank page, so the deploy workflow runs `--check` and refuses to publish a stale stamp.

  python3 tools/build.py          # update the stamp in place
  python3 tools/build.py --check  # exit 1 if the stamp is out of date (used by the deploy)
"""
import re, hashlib, base64, sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PATH = "site/index.html"
orig = open(PATH, encoding="utf-8").read()
head, sep, body = orig.partition("<script>")          # only ever touch the page header, never the script
head = re.sub(r'\n?<meta http-equiv="Content-Security-Policy"[^>]*>', '', head)
head = re.sub(r'\n?<meta name="rampart-build"[^>]*>', '', head)
s = head + sep + body
scripts = re.findall(r'<script\b[^>]*>(.*?)</script\s*>', s, re.S | re.I)   # any spelling of a script tag counts, so none can slip past the count
assert len(scripts) == 1, f"expected 1 inline script, found {len(scripts)}"
h = base64.b64encode(hashlib.sha256(scripts[0].encode("utf-8")).digest()).decode()
csp = ("default-src 'self'; script-src 'sha256-" + h + "' 'wasm-unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; "
       "font-src 'self' data:; connect-src 'self' https: http://localhost:* http://127.0.0.1:*; worker-src 'self'; manifest-src 'self'; "
       "media-src 'self' blob: data:; object-src 'none'; base-uri 'none'; form-action 'none'; frame-src 'none'")
stamp = hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]
assert s.count('<meta charset="UTF-8">') == 1
s = s.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">' + f'\n<meta http-equiv="Content-Security-Policy" content="{csp}">\n<meta name="rampart-build" content="{stamp}">', 1)
if "--check" in sys.argv:
    if s != orig:
        print("site/index.html changed without its security stamp being refreshed. Run: python3 tools/build.py"); sys.exit(1)
    print(f"stamp ok ({stamp})"); sys.exit(0)
open(PATH, "w", encoding="utf-8").write(s)
print(f"build {stamp} · script sha256-{h[:10]}…")
