// Rampart sync relay: a private mailbox for one locked copy of your data.
// It never sees your data or your pairing phrase. It only stores the scrambled copy your devices send it,
// and only devices that know the phrase can read or replace it.
//
// API (all under /v1/box/<id>, where <id> is 32 hex characters derived from your phrase):
//   GET    ?since=<ver>   -> 200 with the locked copy and an "x-ver" header, 204 if nothing newer, 404 if empty
//   PUT    (If-Match: <ver you last saw>) -> 200 {"ver": n}, or 409 if another device saved first
//   DELETE                -> 200, erases the copy
// Every request needs the "x-auth" header. The relay keeps only a SHA-256 hash of it, set by the first save.
//
// Phone notifications (bill reminders), under /v1/push/<id>, where <id> is 32 random hex characters made by the device:
//   GET  /v1/push-key       -> {"key": "..."}: the relay's public key, which the device needs to sign up for pushes
//   PUT  /v1/push/<id>      -> body {"sub": <push subscription>, "reminders": [{"at": <ms>, "t": "3days"|"tomorrow"|"today"|"late"|"life", "n": <count>, "b"?: <icon badge number>, "x"?: <locked wording>}]}
//   POST /v1/push/<id>/test -> sends one test notification now (?in=<seconds> schedules it, up to 10 minutes; ?next=1 sends the next real reminder now)
//   DELETE /v1/push/<id>    -> forgets this device
// The relay only learns WHEN to ping and how many bills. If the device wants names and amounts shown, it sends that
// wording locked ("x") with its own key, which the relay never has; the phone unlocks it when the push arrives.
// It wakes itself (a Durable Object alarm) at the next reminder time; the readable fallback is "A bill is due tomorrow". The signing key is made on first use and kept here.
//
// Abuse limits: the relay holds at most MAX_BOXES mailboxes (set MAX_BOXES in wrangler.toml to change it), each at
// most 20 MB, and only accepts locked Rampart copies. A stranger who finds the address can't read anything, and
// can't fill your Cloudflare storage with junk either.

const MAX_BYTES = 20 * 1024 * 1024, CHUNK = 1024 * 1024;
const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, PUT, POST, DELETE, OPTIONS",
  "Access-Control-Allow-Headers": "x-auth, if-match, content-type",
  "Access-Control-Expose-Headers": "x-ver",
  "Access-Control-Max-Age": "86400",
};
const reply = (body, status = 200, extra = {}) => new Response(body === null ? null : typeof body === "string" || body instanceof ArrayBuffer || body instanceof Uint8Array ? body : JSON.stringify(body),
  { status, headers: { ...CORS, "cache-control": "no-store", ...(body !== null && !(body instanceof ArrayBuffer) && !(body instanceof Uint8Array) && typeof body !== "string" ? { "content-type": "application/json" } : {}), ...extra } });
async function sha256hex(s) { const h = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)); return [...new Uint8Array(h)].map(b => b.toString(16).padStart(2, "0")).join(""); }

// Keeps the list of mailboxes so the total stays small. Only Box talks to it, never the internet.
export class Reg {
  constructor(ctx, env) { this.ctx = ctx; this.max = Math.max(1, Number(env.MAX_BOXES) || 8); }
  async fetch(req) {
    const s = this.ctx.storage, { op, id } = await req.json(), list = (await s.get("ids")) || [];
    if (op === "admit") {
      if (list.includes(id)) return Response.json({ ok: true });
      if (list.length >= this.max) return Response.json({ ok: false });
      list.push(id); await s.put("ids", list); return Response.json({ ok: true });
    }
    if (op === "vapid") {   // the relay's own push signing key, made once and kept here
      let v = await s.get("vapid");
      if (!v) {
        const kp = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]);
        v = { jwk: await crypto.subtle.exportKey("jwk", kp.privateKey), pub: b64u(await crypto.subtle.exportKey("raw", kp.publicKey)) };
        await s.put("vapid", v);
      }
      return Response.json(v);
    }
    if (op === "drop") { await s.put("ids", list.filter(x => x !== id)); return Response.json({ ok: true }); }
    return Response.json({ ok: false });
  }
}
const reg = (env, op, id, name = "all") => env.REG.get(env.REG.idFromName(name)).fetch("https://reg/", { method: "POST", body: JSON.stringify({ op, id }) }).then(r => r.json());

export class Box {
  constructor(ctx, env) { this.ctx = ctx; this.env = env; }
  async fetch(req) {
    const s = this.ctx.storage, url = new URL(req.url), meta = await s.get("meta"), boxId = url.pathname.slice(-32);
    const token = req.headers.get("x-auth") || "";
    if (token.length < 32) return reply({ error: "auth" }, 401);
    const hash = await sha256hex(token);
    if (meta && meta.auth !== hash) return reply({ error: "auth" }, 403);

    if (req.method === "GET") {
      if (!meta) return reply({ error: "empty" }, 404);
      const since = Number(url.searchParams.get("since")) || 0;
      if (meta.ver <= since) return reply(null, 204, { "x-ver": String(meta.ver) });
      const keys = Array.from({ length: meta.n }, (_, i) => "c" + i), got = await s.get(keys), out = new Uint8Array(meta.size);
      let off = 0; for (const k of keys) { const part = new Uint8Array(got.get(k)); out.set(part, off); off += part.length; }
      return reply(out, 200, { "x-ver": String(meta.ver), "content-type": "application/octet-stream" });
    }
    if (req.method === "PUT") {
      const base = req.headers.get("if-match");
      if (meta && base !== null && base !== "*" && Number(base) !== meta.ver) return reply({ error: "conflict", ver: meta.ver }, 409, { "x-ver": String(meta.ver) });
      const len = Number(req.headers.get("content-length"));
      if (len > MAX_BYTES) return reply({ error: "size" }, 413);
      const buf = new Uint8Array(await req.arrayBuffer());
      if (!buf.length || buf.length > MAX_BYTES) return reply({ error: "size" }, 413);
      if (buf.length < 32 || buf[0] !== 82 || buf[1] !== 83 || buf[2] !== 49) return reply({ error: "format" }, 400);   // must be a locked Rampart copy ("RS1")
      if (!meta && this.env.REG && !(await reg(this.env, "admit", boxId)).ok) return reply({ error: "full" }, 507);
      const n = Math.ceil(buf.length / CHUNK), put = {};
      for (let i = 0; i < n; i++) put["c" + i] = buf.slice(i * CHUNK, (i + 1) * CHUNK).buffer;
      const ver = (meta ? meta.ver : 0) + 1;
      put.meta = { ver, n, size: buf.length, auth: hash, at: Date.now() };
      if (meta && meta.n > n) await s.delete(Array.from({ length: meta.n - n }, (_, i) => "c" + (n + i)));
      await s.put(put);
      return reply({ ver }, 200, { "x-ver": String(ver) });
    }
    if (req.method === "DELETE") { if (!meta) return reply({ ok: true }); await s.deleteAll(); if (this.env.REG) await reg(this.env, "drop", boxId); return reply({ ok: true }); }
    return reply({ error: "method" }, 405);
  }
}

// ================= Phone notifications (Web Push, RFC 8291 + VAPID RFC 8292), WebCrypto only =================
const b64u = buf => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const unb64u = s => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/") + "===".slice((s.length + 3) % 4)), c => c.charCodeAt(0));
const cat = (...a) => { const out = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let o = 0; for (const x of a) { out.set(x, o); o += x.length; } return out; };
const te = s => new TextEncoder().encode(s);
// Only real browser push services, so the relay can't be used to send requests anywhere else
const PUSH_HOSTS = /(^|\.)(push\.apple\.com|fcm\.googleapis\.com|push\.services\.mozilla\.com|notify\.windows\.com)$/;
let VAPID = null;
async function vapid(env) {
  if (!VAPID) { const v = await reg(env, "vapid", "", "keys"); VAPID = { pub: v.pub, key: await crypto.subtle.importKey("jwk", v.jwk, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]) }; }
  return VAPID;
}
async function hkdf(salt, ikm, info, len) {
  const k = await crypto.subtle.importKey("raw", ikm, "HKDF", false, ["deriveBits"]);
  return new Uint8Array(await crypto.subtle.deriveBits({ name: "HKDF", hash: "SHA-256", salt, info }, k, len * 8));
}
async function encrypt(sub, text) {   // aes128gcm content coding, one record
  const uaPub = unb64u(sub.keys.p256dh), authSecret = unb64u(sub.keys.auth);
  const eph = await crypto.subtle.generateKey({ name: "ECDH", namedCurve: "P-256" }, true, ["deriveBits"]);
  const asPub = new Uint8Array(await crypto.subtle.exportKey("raw", eph.publicKey));
  const ua = await crypto.subtle.importKey("raw", uaPub, { name: "ECDH", namedCurve: "P-256" }, false, []);
  const shared = new Uint8Array(await crypto.subtle.deriveBits({ name: "ECDH", public: ua }, eph.privateKey, 256));
  const ikm = await hkdf(authSecret, shared, cat(te("WebPush: info\0"), uaPub, asPub), 32);
  const salt = crypto.getRandomValues(new Uint8Array(16));
  const cek = await hkdf(salt, ikm, te("Content-Encoding: aes128gcm\0"), 16), nonce = await hkdf(salt, ikm, te("Content-Encoding: nonce\0"), 12);
  const key = await crypto.subtle.importKey("raw", cek, "AES-GCM", false, ["encrypt"]);
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv: nonce }, key, cat(te(text), new Uint8Array([2]))));
  return cat(salt, new Uint8Array([0, 0, 16, 0]), new Uint8Array([asPub.length]), asPub, ct);
}
async function sendPush(env, sub, msg) {
  const { pub, key } = await vapid(env), aud = new URL(sub.endpoint).origin;
  const head = b64u(te(JSON.stringify({ typ: "JWT", alg: "ES256" })));
  const claims = b64u(te(JSON.stringify({ aud, exp: Math.floor(Date.now() / 1000) + 12 * 3600, sub: env.VAPID_SUBJECT || "https://github.com/Justjays/rampart" })));
  const sig = b64u(await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, key, te(head + "." + claims)));
  const r = await fetch(sub.endpoint, { method: "POST", body: await encrypt(sub, JSON.stringify(msg)), headers: {
    Authorization: `vapid t=${head}.${claims}.${sig}, k=${pub}`, "Content-Encoding": "aes128gcm", "Content-Type": "application/octet-stream", TTL: "43200", Urgency: "normal" } });
  return r.status;
}
const KINDS = ["3days", "tomorrow", "today", "late", "life"];   // "life": a Life reminder (habits and to-dos), shown with its own title and tag
// What the relay sends. "x" is the full wording, locked by the device with a key the relay never sees; the phone unlocks it.
// iOS already shows the app name above every notification, so the title says what it's about instead.
const TITLES = { "3days": "Due in 3 days", tomorrow: "Due tomorrow", today: "Due today", late: "Past due", life: "Life", test: "Test reminder" };
const msgFor = r => ({ title: TITLES[r.t] || "Bill reminder", body: words(r), tag: r.t === "test" ? "test" : r.t === "life" ? "life" : "bills", ...(r.x ? { x: r.x } : {}), ...(r.b != null ? { b: r.b } : {}) });
const words = r => {
  const n = Math.max(1, Math.min(99, Number(r.n) || 1));
  if (r.t === "test") return "Scheduled test: bill reminders are working.";
  if (r.t === "life") return "You have things left on today's list.";
  const when = { today: "due today", tomorrow: "due tomorrow", "3days": "due in 3 days", late: "past due" }[r.t] || "due soon";
  return n === 1 ? `A bill is ${when}.` : `${n} bills are ${when}.`;
};

export class Push {
  constructor(ctx, env) { this.ctx = ctx; this.env = env; }
  async fetch(req) {
    const s = this.ctx.storage, url = new URL(req.url), meta = await s.get("meta"), id = url.pathname.match(/[0-9a-f]{32}/)[0];
    const token = req.headers.get("x-auth") || "";
    if (token.length < 32) return reply({ error: "auth" }, 401);
    const hash = await sha256hex(token);
    if (meta && meta.auth !== hash) return reply({ error: "auth" }, 403);
    if (req.method === "PUT") {
      let body; try { body = await req.json(); } catch (e) { return reply({ error: "format" }, 400); }
      const sub = body && body.sub;
      let host = ""; try { const u = new URL(sub.endpoint); host = u.protocol === "https:" ? u.hostname : ""; } catch (e) {}
      if (!PUSH_HOSTS.test(host) || !sub.keys || typeof sub.keys.p256dh !== "string" || typeof sub.keys.auth !== "string") return reply({ error: "subscription" }, 400);
      const now = Date.now(), list = (Array.isArray(body.reminders) ? body.reminders : [])
        .map(r => ({ at: Number(r.at), t: KINDS.includes(r.t) ? r.t : "tomorrow", n: Math.max(1, Math.min(99, Number(r.n) || 1)),
          ...(Number.isInteger(r.b) && r.b >= 0 && r.b <= 99 ? { b: r.b } : {}),
          ...(typeof r.x === "string" && r.x.length <= 1500 && /^[A-Za-z0-9+/=]+$/.test(r.x) ? { x: r.x } : {}) }))
        .filter(r => r.at > now - 60e3 && r.at < now + 400 * 864e5).sort((a, b) => a.at - b.at).slice(0, 120);
      for (const r of (meta && meta.list || [])) if (r.t === "test" && r.at > now) list.push(r);   // keep a pending scheduled test
      list.sort((a, b) => a.at - b.at);
      if (!meta && !(await reg(this.env, "admit", id, "push")).ok) return reply({ error: "full" }, 507);
      await s.put("meta", { id, auth: hash, sub: { endpoint: sub.endpoint, keys: { p256dh: sub.keys.p256dh, auth: sub.keys.auth } }, list, at: now });
      if (list.length) await s.setAlarm(Math.max(list[0].at, now + 1000)); else await s.deleteAlarm();
      return reply({ ok: true, next: list.length ? list[0].at : null });
    }
    if (req.method === "POST" && url.pathname.endsWith("/test")) {
      if (!meta) return reply({ error: "empty" }, 404);
      const wait = Math.max(0, Math.min(600, Number(url.searchParams.get("in")) || 0));
      if (wait) {   // a scheduled test goes through the same timer as real reminders
        const at = Date.now() + wait * 1000;
        meta.list = meta.list.filter(r => r.t !== "test").concat({ at, t: "test", n: 1 }).sort((a, b) => a.at - b.at);
        await s.put("meta", meta); await s.setAlarm(meta.list[0].at);
        return reply({ ok: true, at });
      }
      let msg = { title: "Notifications are on", body: "Bill reminders will show up like this.", tag: "test" };
      if (url.searchParams.get("next")) {   // preview: the next real reminder, sent now, worded exactly as it will be
        const nx = meta.list.find(r => r.t !== "test"); if (!nx) return reply({ error: "none" }, 404);
        msg = msgFor(nx);
      }
      const st = await sendPush(this.env, meta.sub, msg);
      if (st === 404 || st === 410) { await this.forget(id); return reply({ error: "gone" }, 410); }
      return st >= 200 && st < 300 ? reply({ ok: true }) : reply({ error: "push", status: st }, 502);
    }
    if (req.method === "DELETE") { await this.forget(id); return reply({ ok: true }); }
    return reply({ error: "method" }, 405);
  }
  async forget(id) { await this.ctx.storage.deleteAlarm(); await this.ctx.storage.deleteAll(); await reg(this.env, "drop", id, "push"); }
  async alarm() {
    const s = this.ctx.storage, meta = await s.get("meta"); if (!meta) return;
    const now = Date.now(), due = meta.list.filter(r => r.at <= now + 30e3), rest = meta.list.filter(r => r.at > now + 30e3);
    // if several piled up (phone off, relay asleep), send only the newest bill reminder and the newest Life reminder
    for (const life of [false, true]) {
      const g = due.filter(r => (r.t === "life") === life), last = g[g.length - 1];
      if (last && now - last.at < 12 * 3600e3) {
        const st = await sendPush(this.env, meta.sub, msgFor(last));
        if (st === 404 || st === 410) { await this.forget(meta.id || ""); return; }
      }
    }
    meta.list = rest; await s.put("meta", meta);
    if (rest.length) await s.setAlarm(rest[0].at);
  }
}

export default {
  async fetch(req, env) {
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    const path = new URL(req.url).pathname;
    if (path === "/v1/push-key") return reply({ key: (await vapid(env)).pub });
    const p = path.match(/^\/v1\/push\/([0-9a-f]{32})(\/test)?$/);
    if (p) return env.PUSH.get(env.PUSH.idFromName(p[1])).fetch(req);
    const m = path.match(/^\/v1\/box\/([0-9a-f]{32})$/);
    if (!m) return reply({ ok: true, app: "rampart-relay" }, new URL(req.url).pathname === "/" ? 200 : 404);
    return env.BOX.get(env.BOX.idFromName(m[1])).fetch(req);
  },
};
