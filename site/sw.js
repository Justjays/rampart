// Rampart offline support: keeps a copy of the app so it opens without internet.
const CACHE = "rampart-1-8-3-life-1-5-1";
const FILES = ["./", "foods-usda.json", "manifest.webmanifest", "icon-192.png", "icon-512.png", "icon-maskable-512.png", "icon-life-192.png", "zxing_reader.wasm"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k !== "rampart-push").map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return;
  if (u.searchParams.has("check")) return;   // update checks always go straight to the server and are never stored
  // the app page is stored under one key, whatever the address looked like
  const key = e.request.mode === "navigate" || u.pathname.endsWith("/") || u.pathname.endsWith("/index.html") ? "./" : e.request;
  // network first (so updates show up), fall back to the saved copy when offline
  e.respondWith(fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(key, copy)); } return r; })
    .catch(() => caches.match(key).then(r => r || caches.match("./"))));
});
// Phone notifications: bill reminders sent by your relay. If the app chose names and amounts, the wording arrives locked
// with this device's own key (kept in the "rampart-push" cache), and is unlocked here. Otherwise, or if that fails,
// the relay's generic wording ("A bill is due tomorrow") shows.
const unb64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
async function unlock(x) {
  try {
    const r = await (await caches.open("rampart-push")).match(new URL("./__push-key", self.registration.scope).href); if (!r) return null;
    const k = await crypto.subtle.importKey("raw", unb64(await r.text()), "AES-GCM", false, ["decrypt"]), u = unb64(x);
    return new TextDecoder().decode(await crypto.subtle.decrypt({name: "AES-GCM", iv: u.slice(0, 12)}, k, u.slice(12)));
  } catch(err) { return null; }
}
// Life reminders arrive locked too, as {"l":1,"title","body"}. They get their own title ("Life · Habits"), their own tag
// (so a Life reminder never replaces a bill reminder, or the other way round), the Life icon, and open Life's Today page.
const lifeOf = text => { if (!text || text[0] !== "{") return null; try { const j = JSON.parse(text); return j && j.l === 1 && j.body ? j : null; } catch(err) { return null; } };
self.addEventListener("push", e => {
  let m = {}; try { m = e.data ? e.data.json() : {}; } catch(err) { m = {body: e.data ? e.data.text() : ""}; }
  e.waitUntil((m.x ? unlock(m.x) : Promise.resolve(null)).then(text => { const L = lifeOf(text) || (m.tag === "life" ? {title: m.title, body: m.body} : null);
    return L ? self.registration.showNotification(L.title || "Life", {body: L.body || "You have things left on today's list.", tag: "life", icon: "icon-life-192.png", badge: "icon-life-192.png", data: {url: "./?go=lifetoday", go: "lifetoday"}})
      : self.registration.showNotification(m.title || "Bill reminder", {body: text || m.body || "You have a bill coming up.", tag: m.tag || "bills", icon: "icon-192.png", badge: "icon-192.png", data: {url: "./"}}); })
    .then(() => { if (typeof m.b === "number" && self.navigator.setAppBadge) return (m.b ? self.navigator.setAppBadge(m.b) : self.navigator.clearAppBadge()).catch(() => {}); }));
});
self.addEventListener("notificationclick", e => {
  e.notification.close();
  e.waitUntil(self.clients.matchAll({type: "window", includeUncontrolled: true}).then(cs => {
    const go = e.notification.data && e.notification.data.go;
    for (const c of cs) if ("focus" in c) { if (go) try { c.postMessage({go}); } catch(err) {} return c.focus(); }
    return self.clients.openWindow(e.notification.data && e.notification.data.url || "./");
  }));
});
