/* Open Ambilight Classic. Vite embeds the complete release list in production. */
if (self.classicBuild) {
  const { id, files } = self.classicBuild;
  const root = new URL(self.registration.scope);
  const index = new URL('index.html', root).href;
  const prefix = 'ambilight-classic-cache-' + root.pathname + '-';
  const name = prefix + id;
  const assets = new Set(files.map((file) => new URL(file, root).href));

  self.addEventListener('install', (event) => {
    event.waitUntil((async () => {
      const cache = await caches.open(name);
      // Failure leaves the previous complete release in charge. Optional features
      // such as the song scanner must also work on the first offline launch.
      await cache.addAll([...assets].map((url) => new Request(url, { cache: 'reload' })));
      await self.skipWaiting();
    })());
  });

  self.addEventListener('activate', (event) => {
    event.waitUntil((async () => {
      const keys = await caches.keys();
      await Promise.all(keys.filter((key) => key.startsWith(prefix) && key !== name)
        .map((key) => caches.delete(key)));
      // Migrate only Classic's previous cache at this deployment path.
      const legacy = 'ambilight-classic-cache-v15';
      if (keys.includes(legacy) && await caches.match(index, { cacheName: legacy, ignoreVary: true })) {
        await caches.delete(legacy);
      }
      await self.clients.claim();
    })());
  });

  // Handle only the built Classic shell and its explicit asset list. LAN devices,
  // APIs, Studio, imported songs and unrelated same-origin apps bypass this worker.
  self.addEventListener('fetch', (event) => {
    const request = event.request;
    if (request.method !== 'GET') return;
    const url = new URL(request.url);
    if (url.origin !== root.origin || !url.pathname.startsWith(root.pathname)) return;
    url.search = '';
    url.hash = '';
    const key = url.href === root.href ? index : url.href;
    if (!assets.has(key)) return;

    event.respondWith((async () => {
      if (key === index) {
        try {
          const page = await fetch(request);
          if (page.ok) return page;
        } catch { /* use the last successfully installed shell */ }
      }
      // Precache and module requests can carry different Origin headers on Vite.
      const cached = await caches.match(key, { cacheName: name, ignoreVary: true });
      return cached || fetch(request);
    })());
  });
}
