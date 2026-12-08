// Rampart offline support: keeps a copy of the app so it opens without internet.
const CACHE = "rampart-1-6";
const FILES = ["./", "manifest.webmanifest", "icon-192.png", "icon-512.png", "icon-maskable-512.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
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
// Phone notifications: bill reminders sent by your relay ("A bill is due tomorrow"). Tapping one opens Rampart.
self.addEventListener("push", e => {
  let m = {}; try { m = e.data ? e.data.json() : {}; } catch(err) { m = {body: e.data ? e.data.text() : ""}; }
  e.waitUntil(self.registration.showNotification(m.title || "Rampart", {body: m.body || "You have a bill coming up.", tag: m.tag || "bills", icon: "icon-192.png", badge: "icon-192.png", data: {url: "./"}}));
});
self.addEventListener("notificationclick", e => {
  e.notification.close();
  e.waitUntil(self.clients.matchAll({type: "window", includeUncontrolled: true}).then(cs => {
    for (const c of cs) if ("focus" in c) return c.focus();
    return self.clients.openWindow(e.notification.data && e.notification.data.url || "./");
  }));
});
