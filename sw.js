// Service worker Bali Trip. Naikkan VERSION setiap kali file aplikasi berubah.
const VERSION = "v21";
const SHELL_CACHE = "bali-trip-shell-" + VERSION;
const RUNTIME_CACHE = "bali-trip-runtime-v1";
const SHELL = ["./", "./index.html", "./rencana.html", "./manifest.webmanifest",
  "./icons/icon-192.png", "./icons/icon-512.png", "./icons/apple-touch-icon.png"];
// Tidak pernah di-cache: API berbayar / data yang harus segar
const NEVER = ["maps.googleapis.com", "routes.googleapis.com", "places.googleapis.com",
  "nominatim.openstreetmap.org", "router.project-osrm.org", "maps.gstatic.com"];
const MAX_RUNTIME_ENTRIES = 400;

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(SHELL_CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys().then(keys => Promise.all(
      keys.filter(k => k.startsWith("bali-trip-shell-") && k !== SHELL_CACHE).map(k => caches.delete(k))
    )).then(() => self.clients.claim())
  );
});

async function trim(cache) {
  const keys = await cache.keys();
  if (keys.length > MAX_RUNTIME_ENTRIES) {
    await Promise.all(keys.slice(0, keys.length - MAX_RUNTIME_ENTRIES).map(k => cache.delete(k)));
  }
}

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (NEVER.some(h => url.hostname === h)) return;

  // Halaman: jaringan dulu, cadangan dari cache (supaya update langsung terlihat)
  if (req.mode === "navigate" || (url.origin === location.origin && /\.(html)$|\/$/.test(url.pathname))) {
    e.respondWith(
      fetch(req).then(res => {
        const copy = res.clone();
        caches.open(SHELL_CACHE).then(c => c.put(req, copy));
        return res;
      }).catch(() => caches.match(req).then(r => r || caches.match("./index.html")))
    );
    return;
  }

  // Lainnya (aset sendiri, CDN, font, tile): cache dulu, perbarui di belakang
  e.respondWith(
    caches.open(RUNTIME_CACHE).then(async cache => {
      const cached = await caches.match(req);
      const network = fetch(req).then(res => {
        if (res && (res.ok || res.type === "opaque")) {
          cache.put(req, res.clone()).then(() => trim(cache));
        }
        return res;
      }).catch(() => cached);
      return cached || network;
    })
  );
});
