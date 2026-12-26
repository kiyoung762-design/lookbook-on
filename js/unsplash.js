/* 룩북ON v3 — Unsplash 인물·패션·스트릿 화보 로더
   Unsplash 공식 API로 수집한 메타데이터(data/unsplash_meta.json + data/unsplash_NNN.json 샤드)만 저장소에 두고,
   이미지는 Unsplash 공식 CDN(images.unsplash.com)을 그대로 핫링크한다.
   각 사진의 저작권은 작가에게 있으며, 화면에는 항상 "Photo by {작가} on Unsplash" 출처를 표시한다. */
window.LB_UNSPLASH = (function () {
  'use strict';

  var BASE = 'data/';
  var U = {
    loaded: false,
    loading: false,
    total: 0,
    meta: null,
    cats: {},
    catOrder: ['fashion', 'street', 'portrait', 'beauty', 'mood'],
    items: [],     // 전체 (샤드 순서 = 수집 순서)
    byId: {},
    error: null
  };
  var listeners = [];
  var readyPromise = null;

  function notify() {
    listeners.forEach(function (fn) { try { fn(U); } catch (e) {} });
  }

  function fetchJSON(url) {
    return fetch(url, { cache: 'no-cache' }).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    });
  }

  function register(list) {
    list.forEach(function (it) {
      if (!it || !it.id || U.byId[it.id]) return;
      it.kind = 'unsplash';
      it.source = 'unsplash';
      it.index = U.items.length;
      U.items.push(it);
      U.byId[it.id] = it;
    });
  }

  U.get = function (id) { return U.byId[id] || null; };

  U.onUpdate = function (fn) {
    listeners.push(fn);
    if (U.loaded || U.error) fn(U);
  };

  U.load = function () {
    if (readyPromise) return readyPromise;
    U.loading = true;
    readyPromise = fetchJSON(BASE + 'unsplash_meta.json')
      .then(function (m) {
        U.meta = m;
        U.total = m.total || 0;
        U.cats = m.cats || {};
        if (m.cat_order && m.cat_order.length) U.catOrder = m.cat_order;
        var shards = (m.shards || []).map(function (s) { return s.file; });
        // 샤드를 병렬로 받아 수집 순서대로 합친다
        return Promise.all(shards.map(function (f) {
          return fetchJSON(f).then(function (d) { return d.items || []; }).catch(function () { return []; });
        })).then(function (lists) {
          var all = [];
          lists.forEach(function (l) { all = all.concat(l); });
          register(all);
          U.loaded = true;
          U.loading = false;
          notify();
          return U;
        });
      })
      .catch(function (err) {
        U.error = String(err && err.message || err);
        U.loading = false;
        notify();
        return U;
      });
    return readyPromise;
  };

  return U;
})();
