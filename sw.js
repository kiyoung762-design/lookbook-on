/* 룩북ON v3 서비스 워커 — 앱 껍데기, AI 오리지널 104장, 아카이브·Unsplash 인덱스를 캐시해 오프라인에서도 열린다.
   세계 명화 이미지는 미술관 CDN, 인물·패션 화보 이미지는 Unsplash 공식 CDN(images.unsplash.com)에서 직접 불러온다.
   저장한 보드(핀)는 이 기기의 localStorage에만 남는다. */
const CACHE = 'lookbookon-shell-v3';
const FILES = [
  './',
  './index.html',
  './css/app.css?v=3',
  './js/i18n.js?v=3',
  './js/looks-data.js?v=3',
  './js/archive.js?v=3',
  './js/unsplash.js?v=3',
  './js/app.js?v=3',
  './manifest.json',
  './og-cover.jpg',
  './icons/favicon-32.png',
  './icons/favicon.png',
  './icons/apple-touch-icon.png',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-192-maskable.png',
  './icons/icon-512-maskable.png'
];
for (let i = 1; i <= 104; i++) {
  const id = 'l' + String(i).padStart(2, '0');
  FILES.push('./assets/looks/' + id + '.webp');
  FILES.push('./assets/looks/t/' + id + '.webp');
}

self.addEventListener('install', (e) => {
  e.waitUntil(
    caches.open(CACHE).then((c) => c.addAll(FILES)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  if (req.mode === 'navigate') {
    e.respondWith(
      fetch(req)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put('./index.html', copy));
          return res;
        })
        .catch(() => caches.match('./index.html'))
    );
    return;
  }

  // 아카이브·Unsplash 인덱스 JSON은 네트워크 우선(갱신 반영), 실패 시 캐시
  if (url.pathname.indexOf('/data/archive/') >= 0 || url.pathname.indexOf('/data/unsplash') >= 0) {
    e.respondWith(
      fetch(req)
        .then((res) => {
          if (res && res.status === 200) {
            const copy = res.clone();
            caches.open(CACHE).then((c) => c.put(req, copy));
          }
          return res;
        })
        .catch(() => caches.match(req, { ignoreSearch: true }))
    );
    return;
  }

  e.respondWith(
    caches.match(req, { ignoreSearch: true }).then((hit) => {
      if (hit) return hit;
      return fetch(req).then((res) => {
        if (res && res.status === 200 && res.type === 'basic') {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy));
        }
        return res;
      }).catch(() => hit);
    })
  );
});
