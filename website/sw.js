// Keeps the browser component (about 580 MB) in the visitor's browser after its first
// download, so a second visit to the try page costs the visitor and the server nothing.
// It answers only /files/<version>/web/<file>; every other request goes to the network
// untouched. Each version's files never change, so a kept copy is never stale; the
// component still checks every file's SHA-256 itself. See website/README.md.
const PREFIX = 'dg-web-';
const ASSET = /^\/files\/([^/]+)\/web\/[^/]+$/;
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', event => event.waitUntil(self.clients.claim()));
self.addEventListener('fetch', event => {
  const url = new URL(event.request.url);
  const found = event.request.method === 'GET' && url.origin === self.location.origin && ASSET.exec(url.pathname);
  if (!found) return;
  const name = PREFIX + found[1];
  event.respondWith((async () => {
    let cache = null;
    try {
      cache = await caches.open(name);
      const kept = await cache.match(url.pathname, { ignoreVary: true });
      if (kept) return kept;
    } catch {}
    const response = await fetch(event.request);
    if (cache && response.status === 200) {
      const copy = response.clone();
      // A download that stops half way, or a full disk, keeps nothing: put() rejects.
      event.waitUntil((async () => {
        try {
          await cache.put(url.pathname, copy);
          for (const key of await caches.keys()) if (key.startsWith(PREFIX) && key !== name) await caches.delete(key);
        } catch {}
      })());
    }
    return response;
  })());
});
