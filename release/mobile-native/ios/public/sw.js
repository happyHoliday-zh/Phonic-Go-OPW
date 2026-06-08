const CACHE_NAME = 'phonic-go-opw-mobile-v1';
const SHELL_FILES = [
  './',
  './index.html',
  './play.html',
  './growth-tree-preview.html',
  './manifest.webmanifest',
  './mobile-icon.svg',
  './mobile-icon-maskable.svg',
  './opw1-data.js',
  './opw-books-data.js'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(SHELL_FILES))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  event.respondWith(
    caches.match(event.request).then((cached) => {
      if (cached) return cached;
      return fetch(event.request).then((response) => {
        const copy = response.clone();
        caches.open(CACHE_NAME).then((cache) => {
          if (event.request.url.startsWith(self.location.origin)) {
            cache.put(event.request, copy);
          }
        });
        return response;
      }).catch(() => caches.match('./index.html'));
    })
  );
});
