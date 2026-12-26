/* 룩북ON v2 — 세계 CC0 아카이브 로더
   The Metropolitan Museum of Art · Cleveland Museum of Art
   모든 작품은 각 미술관 공식 오픈 액세스 API가 제공하는 퍼블릭 도메인(CC0) 작품이며,
   이미지는 미술관 CDN에서 직접 불러온다. 저장소에는 가벼운 메타데이터 인덱스(JSON)만 둔다. */
window.LB_ARCHIVE = (function () {
  'use strict';

  var BASE = 'data/archive/';

  var SOURCES = {
    met: {
      key: 'met', short: 'The Met', name: 'The Metropolitan Museum of Art', nameKo: '메트로폴리탄 미술관',
      license: 'CC0 1.0', site: 'https://www.metmuseum.org'
    },
    cma: {
      key: 'cma', short: 'CMA', name: 'Cleveland Museum of Art', nameKo: '클리블랜드 미술관',
      license: 'CC0 1.0', site: 'https://www.clevelandart.org'
    }
  };

  function enc(s) { return encodeURIComponent(String(s)); }

  function mk(src, sid, title, artist, year, cat, w, h, thumb, full, medium, extra, page) {
    return {
      kind: 'archive', id: src + '-' + sid, src: src, sid: sid,
      title: title || ('No. ' + sid), artist: artist || '', year: year || '',
      cat: cat || 'art', w: w || 0, h: h || 0,
      thumb: thumb, full: full, medium: medium || '', origin: extra || '', page: page
    };
  }

  /* 소스별 압축 행 → 공통 아이템. 행 형식은 빌드 스크립트(build_archive.py)와 맞물린다. */
  function buildRow(src, r) {
    if (!r) return null;
    if (src === 'met') {
      return mk('met', r[0], r[1], r[2], r[3], r[4], r[5], r[6],
        'https://images2.metmuseum.org/CRDImages/' + (r[7] || ''),
        'https://images2.metmuseum.org/CRDImages/' + (r[8] || r[7] || ''),
        r[9], r[10], 'https://www.metmuseum.org/art/collection/search/' + r[0]);
    }
    if (src === 'cma') {
      if (!r[1]) return null;
      var e = enc(r[1]);
      return mk('cma', r[0], r[2], r[3], r[4], r[5], r[6], r[7],
        'https://openaccess-cdn.clevelandart.org/' + e + '/' + e + '_web.jpg',
        'https://openaccess-cdn.clevelandart.org/' + e + '/' + e + '_print.jpg',
        r[8], r[9], 'https://clevelandart.org/art/' + e);
    }
    return null;
  }

  var A = {
    loaded: false,
    loading: false,
    total: 0,
    manifest: null,
    sources: [],       // [{key, short, name, nameKo, count, ...}]
    preview: [],       // 즉시 첫 화면용 90점
    items: [],         // 전체 (미리보기 → 인터리브)
    byId: {}
  };
  var listeners = [];
  var readyPromise = null;

  function notify() {
    listeners.forEach(function (fn) { try { fn(A); } catch (e) {} });
  }

  function fetchJSON(url) {
    return fetch(url, { cache: 'no-cache' }).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    });
  }

  function register(list) {
    list.forEach(function (it) {
      if (!it || A.byId[it.id]) return;
      it.index = A.items.length;
      A.items.push(it);
      A.byId[it.id] = it;
    });
  }

  A.get = function (id) { return A.byId[id] || null; };

  A.onUpdate = function (fn) {
    listeners.push(fn);
    if (A.loaded || A.preview.length) fn(A);
  };

  A.load = function () {
    if (readyPromise) return readyPromise;
    A.loading = true;
    readyPromise = fetchJSON(BASE + 'manifest.json')
      .then(function (m) {
        A.manifest = m;
        A.total = m.total || 0;
        A.sources = (m.sources || []).map(function (s) {
          var extra = SOURCES[s.key] || {};
          return {
            key: s.key, short: s.short || extra.short, name: s.name || extra.name,
            nameKo: s.nameKo || extra.nameKo, license: s.license || 'CC0 1.0',
            site: s.site || extra.site, count: s.count || 0, file: s.file, cats: s.cats || {}
          };
        });
        // 1) 미리보기 90점으로 즉시 첫 화면을 채운다
        var prev = (m.preview || []).map(function (row) {
          if (!row || row.length < 2) return null;
          return buildRow(row[0], row.slice(1));
        }).filter(Boolean);
        A.preview = prev;
        register(prev);
        notify();

        // 2) 소스 인덱스 3종을 병렬로 불러와 인터리브한다
        var srcs = A.sources.filter(function (s) { return s.file && s.count > 0; });
        return Promise.all(srcs.map(function (s) {
          return fetchJSON(s.file).then(function (d) { return { s: s, rows: d.items || [] }; })
            .catch(function () { return { s: s, rows: [] }; });
        })).then(function (results) {
          var lists = {}; results.forEach(function (r) { lists[r.s.key] = r.rows; });
          var order = ['cma', 'met'];
          var max = 0; order.forEach(function (k) { if (lists[k] && lists[k].length > max) max = lists[k].length; });
          var inter = [];
          for (var i = 0; i < max; i++) {
            order.forEach(function (k) {
              var L = lists[k];
              if (L && i < L.length) {
                var it = buildRow(k, L[i]);
                if (it) inter.push(it);
              }
            });
          }
          // 미리보기 중복을 제외한 나머지를 뒤에 붙인다
          register(inter);
          var realTotal = 0; results.forEach(function (r) { realTotal += (lists[r.s.key] || []).length; });
          if (realTotal) A.total = realTotal;
          A.loaded = true; A.loading = false;
          notify();
          return A;
        });
      })
      .catch(function (err) {
        A.loading = false;
        notify();
        return A;
      });
    return readyPromise;
  };

  return A;
})();
