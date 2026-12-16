// Ipon’t 1.3.7: fresh app shell on install; offline navigation fallback.
const CACHE = 'peso-v1.3.7-r2';
const ASSETS = ['./', './index.html', './manifest.webmanifest', './ipont-192.png', './ipont-512.png'];
const urls = new Set(ASSETS.map(path => new URL(path, self.registration.scope).href));
self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE)
    .then(cache => cache.addAll(ASSETS.map(path => new Request(path, {cache: 'reload'}))))
    .then(() => self.skipWaiting()));
});
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys
    .filter(key => key.startsWith('peso-') && key !== CACHE)
    .map(key => caches.delete(key)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET' || new URL(request.url).origin !== self.location.origin) return;
  event.respondWith((async () => {
    try {
      const response = await fetch(request);
      // A failed online request can still use the previously installed app shell.
      if (response.status >= 500) throw new Error('Server unavailable');
      return response;
    } catch (error) {
      const cache = await caches.open(CACHE);
      const hit = await cache.match(request);
      if (hit) return hit;
      if (request.mode === 'navigate' && urls.has(new URL(request.url).origin + new URL(request.url).pathname)) return (await cache.match('./index.html')) || Response.error();
      return Response.error();
    }
  })());
});
