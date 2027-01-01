/* 룩북ON v44 서비스 워커 — 앱 껍데기(HTML·CSS·JS·아이콘)만 즉시 프리캐시한다. (v44: 2027-01-02 매일 새벽 AI 오리지널 20장 — 캐릭터 일러스트 10(l1704~l1713) + 패션·한복·스트릿·아트·건축 화보 10(l1714~l1723) → AI 오리지널 1723장(룩북ON 1594 + Gemini 129) · 전체 20,727장 · 인물·패션 화보 19,004장 그대로 · v38 런던 거리 영상 표지 인트로 유지(assets/video/* 는 프리캐시 제외 · SW가 가로채지 않고 브라우저가 Range 스트리밍) · 랜덤 열기·오늘의 표지(v17) 유지 · 껍데기 ?v=44)
   v4까지는 install 단계에서 이미지 226장(약 27MB)을 addAll로 통째로 받아, 모바일에서 설치가 오래 걸리거나 실패해
   구버전 SW(v3)에 머물렀다. 그 상태에서 새 index.html만 내려오면 옛 SW가 ignoreSearch 캐시 매칭으로 옛 app.js를
   돌려줘 화면이 하얗게 깨졌다(사진이 안 나옴).
   v5부터는(그대로 유지):
     · install  — 핵심 앱 껍데기만(약 0.3MB) 받고 바로 skipWaiting(). 파일 하나가 실패해도 설치는 막지 않는다.
     · activate — lookbookon-shell-v44 외 모든 구버전 캐시(v1~v44) 삭제 + clients.claim()
                  + 구버전 캐시가 있던 기기는 새 껍데기로 한 번 새로고침(깨진 화면에서 스스로 복구).
     · fetch    — HTML(navigate) · .js · .css · .json → 무조건 네트워크 우선(실패 시 캐시). ignoreSearch 사용 안 함!
                  assets/looks/* → 캐시 우선(없으면 네트워크에서 받아 캐시 저장)
                  assets/video/* → SW가 손대지 않는다(프리캐시 0 · Range 요청 그대로 브라우저 스트리밍)
                  외부 CDN(images.unsplash.com · fonts.googleapis.com 등) → SW가 손대지 않고 브라우저 직접 로드.
   저장한 보드(핀)는 이 기기의 localStorage에만 남는다. */
const CACHE = 'lookbookon-shell-v44';
const FILES = [
  './',
  './index.html',
  './css/app.css?v=44',
  './js/i18n.js?v=44',
  './js/looks-data.js?v=44',
  './js/unsplash.js?v=44',
  './js/app.js?v=44',
  './manifest.json',
  './icons/favicon-32.png',
  './icons/favicon.png',
  './icons/apple-touch-icon.png',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-192-maskable.png',
  './icons/icon-512-maskable.png'
];

self.addEventListener('install', (e) => {
  e.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    // addAll(원자적) 대신 파일별 독립 저장 — 한 파일이 잠깐 실패해도 설치는 절대 막지 않는다
    await Promise.all(FILES.map(async (f) => {
      try {
        const res = await fetch(new Request(f, { cache: 'reload' }));
        if (res && res.ok) await cache.put(f, res.clone());
      } catch (err) {}
    }));
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (e) => {
  e.waitUntil((async () => {
    const keys = await caches.keys();
    const oldShell = keys.filter((k) => k.indexOf('lookbookon-') === 0 && k !== CACHE);
    await Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)));
    await self.clients.claim();
    // 옛 캐시(v1~v40)가 남아 있던 기기는 낡은 JS로 깨진 화면일 수 있으므로 새 껍데기로 한 번 새로고침
    if (oldShell.length) {
      const cls = await self.clients.matchAll({ type: 'window', includeUncontrolled: true });
      cls.forEach((c) => { try { c.navigate(c.url); } catch (err) {} });
    }
  })());
});

function networkFirst(req) {
  return fetch(req).then((res) => {
    if (res && res.ok) {
      const copy = res.clone();
      caches.open(CACHE).then((c) => c.put(req, copy));
    }
    return res;
  });
}

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // 외부 CDN(images.unsplash.com · fonts.googleapis.com 등)은 SW가 건드리지 않는다
  if (url.origin !== self.location.origin) return;

  // 1) HTML(문서 이동) → 네트워크 우선, 실패 시 캐시된 index.html
  if (req.mode === 'navigate') {
    e.respondWith(
      fetch(req)
        .then((res) => {
          if (res && res.ok) {
            const copy = res.clone();
            caches.open(CACHE).then((c) => c.put('./index.html', copy));
          }
          return res;
        })
        .catch(() => caches.match('./index.html'))
    );
    return;
  }

  // 2) 앱 코드·데이터(.js .css .json) → 무조건 네트워크 우선(실패 시 캐시). ignoreSearch 금지!
  if (/\.(?:js|css|json)$/i.test(url.pathname) || url.pathname.indexOf('/data/') >= 0) {
    e.respondWith(networkFirst(req).catch(() => caches.match(req)));
    return;
  }

  // 2.5) 영상 표지(assets/video/*) → 프리캐시·런타임 캐시에 넣지 않고 브라우저가 직접 Range 스트리밍
  if (url.pathname.indexOf('/assets/video/') >= 0) return;

  // 3) 로컬 이미지(assets/looks/*) → 캐시 우선, 없으면 네트워크에서 받아 캐시에 저장
  if (url.pathname.indexOf('/assets/looks/') >= 0) {
    e.respondWith(caches.match(req).then((hit) => hit || networkFirst(req)));
    return;
  }

  // 4) 그 밖의 같은 오리진 정적 파일(아이콘·og 이미지 등) → 캐시 우선, 없으면 네트워크
  e.respondWith(caches.match(req).then((hit) => hit || networkFirst(req)));
});
