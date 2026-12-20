/* 식품안전기사 필기 문제집 — Service Worker
 * 전략: precache 후 cache-first(stale-while-revalidate) + network fallback.
 * 버전을 올리면 새 캐시로 교체됩니다.
 */
const CACHE_NAME = 'fsq-pwa-v3';

const PRECACHE = [
  './',
  './index.html',
  './manifest.json',
  './diagram-1.png',
  './diagram-2.png',
  './diagram-3.png',
  './diagram-4.png',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/apple-touch-icon.png',
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) => cache.addAll(PRECACHE))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;

  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  // 페이지 이동 요청은 항상 app shell(index.html)로 응답
  const isNavigate = req.mode === 'navigate';

  event.respondWith(
    (async () => {
      const cache = await caches.open(CACHE_NAME);
      const cacheKey = isNavigate ? './index.html' : req;
      const cached = await cache.match(cacheKey, { ignoreSearch: true });

      // 네트워크에서 최신본을 받아 백그라운드로 캐시 갱신 (실패해도 무시)
      const network = fetch(req)
        .then((res) => {
          if (res && res.ok) {
            const copy = res.clone();
            const putKey = isNavigate ? './index.html' : req;
            cache.put(putKey, copy).catch(() => {});
          }
          return res;
        })
        .catch(() => null);

      if (cached) {
        event.waitUntil(network);
        return cached;
      }

      const fresh = await network;
      if (fresh) return fresh;

      // 오프라인 폴백
      if (isNavigate) {
        const shell = await cache.match('./index.html', { ignoreSearch: true });
        if (shell) return shell;
      }
      return new Response('오프라인 상태입니다.', {
        status: 503,
        statusText: 'Offline',
        headers: { 'Content-Type': 'text/plain; charset=utf-8' },
      });
    })()
  );
});
