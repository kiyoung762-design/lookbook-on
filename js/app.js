/* 룩북ON — 핀터레스트식 AI 화보 매거진 앱 */
(function () {
  'use strict';

  var LB = window.LOOKBOOK;
  var I18N = window.LB_I18N;
  var LOOKS = LB.looks;
  var CATS = LB.categories;
  var SEASONS = LB.seasons;
  var COLORS = LB.colors;
  var LANGS = ['ko', 'en', 'ja'];

  var LS = { lang: 'lookbookon.lang', theme: 'lookbookon.theme', boards: 'lookbookon.boards.v1' };

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function el(tag, cls, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  }

  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };

  var S = {
    lang: (function () { var v = store.get(LS.lang, null); return LANGS.indexOf(v) >= 0 ? v : 'ko'; })(),
    theme: store.get(LS.theme, null) === 'dark' ? 'dark' : 'light',
    cat: 'all', season: null, color: null, q: '', order: null,
    detailId: null, detailList: [],
    boardSheetLook: null,
    bvBoard: 'default'
  };

  var boards = loadBoards();
  function loadBoards() {
    var b = store.get(LS.boards, null);
    if (!Array.isArray(b) || !b.length) b = [{ id: 'default', name: null, items: [] }];
    b.forEach(function (x) { if (!Array.isArray(x.items)) x.items = []; });
    if (!b.some(function (x) { return x.id === 'default'; })) b.unshift({ id: 'default', name: null, items: [] });
    return b;
  }
  function saveBoards() { store.set(LS.boards, boards); }
  function boardName(b) { return b.name || t('defaultBoard'); }
  function isSaved(id) { return boards.some(function (b) { return b.items.indexOf(id) >= 0; }); }
  function getLook(id) { for (var i = 0; i < LOOKS.length; i++) if (LOOKS[i].id === id) return LOOKS[i]; return null; }

  /* ---------- i18n ---------- */
  function t(k) {
    var L = I18N[S.lang] || I18N.ko;
    if (L[k] != null) return L[k];
    return I18N.ko[k] != null ? I18N.ko[k] : k;
  }
  function tf(k, n) { return t(k).replace('{n}', n); }
  function lookTitle(l) { return l.title[S.lang] || l.title.ko; }
  function lookCaption(l) { return l.caption[S.lang] || l.caption.ko; }
  function lookTags(l) { return l.tags[S.lang] || l.tags.ko; }
  function catName(c) { return t('cat_' + c); }
  function seasonName(s) { return t('season_' + s); }
  function colorName(c) { return t('color_' + c); }
  function ratioLabel(l) {
    function g(a, b) { return b ? g(b, a % b) : a; }
    var d = g(l.w, l.h);
    return (l.w / d) + ':' + (l.h / d);
  }
  function slug(s) {
    return String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40);
  }

  /* ---------- toast ---------- */
  var toastTimer = 0;
  function toast(msg) {
    var node = $('#toast');
    node.textContent = msg;
    node.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { node.classList.remove('show'); }, 1900);
  }

  /* ---------- theme ---------- */
  function applyTheme() {
    document.documentElement.setAttribute('data-theme', S.theme);
    var ico = $('#themeBtn .th-ico');
    if (ico) ico.textContent = S.theme === 'dark' ? '☀' : '☾';
    var label = S.theme === 'dark' ? t('themeToLight') : t('themeToDark');
    var btn = $('#themeBtn');
    btn.title = label; btn.setAttribute('aria-label', label);
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', S.theme === 'dark' ? '#121110' : '#F7F4EE');
  }

  /* ---------- filters & grid ---------- */
  function haystack(l) {
    var parts = [l.cat, l.season, catName(l.cat), seasonName(l.season)];
    LANGS.forEach(function (lg) {
      parts.push(l.title[lg] || '', l.caption[lg] || '', (l.tags[lg] || []).join(' '));
    });
    l.colors.forEach(function (c) { parts.push(c, colorName(c)); });
    return parts.join(' ').toLowerCase();
  }

  function filtered() {
    var q = S.q.trim().toLowerCase();
    var arr = LOOKS.filter(function (l) {
      if (S.cat !== 'all' && l.cat !== S.cat) return false;
      if (S.season && l.season !== S.season) return false;
      if (S.color && l.colors.indexOf(S.color) < 0) return false;
      if (q && haystack(l).indexOf(q) < 0) return false;
      return true;
    });
    if (S.order) {
      var pos = {};
      S.order.forEach(function (id, i) { pos[id] = i; });
      arr.sort(function (a, b) {
        var pa = pos[a.id] != null ? pos[a.id] : 999;
        var pb = pos[b.id] != null ? pos[b.id] : 999;
        return pa - pb;
      });
    }
    return arr;
  }

  function renderChips() {
    var catWrap = $('#catChips');
    catWrap.innerHTML = '';
    var catList = [{ key: 'all', label: t('all') }].concat(CATS.map(function (c) { return { key: c, label: catName(c) }; }));
    catList.forEach(function (o) {
      var b = el('button', 'chip' + (S.cat === o.key ? ' on' : ''), esc(o.label));
      b.type = 'button';
      b.dataset.cat = o.key;
      b.setAttribute('aria-pressed', S.cat === o.key ? 'true' : 'false');
      b.addEventListener('click', function () { S.cat = o.key; S.order = null; renderChips(); render(); });
      catWrap.appendChild(b);
    });

    var seaWrap = $('#seasonChips');
    seaWrap.innerHTML = '';
    SEASONS.forEach(function (s) {
      var b = el('button', 'chip' + (S.season === s ? ' on' : ''), esc(seasonName(s)));
      b.type = 'button';
      b.dataset.season = s;
      b.setAttribute('aria-pressed', S.season === s ? 'true' : 'false');
      b.addEventListener('click', function () {
        S.season = S.season === s ? null : s; S.order = null; renderChips(); render();
      });
      seaWrap.appendChild(b);
    });

    var colWrap = $('#colorChips');
    colWrap.innerHTML = '';
    COLORS.forEach(function (c) {
      var b = el('button', 'dot' + (S.color === c.key ? ' on' : ''));
      b.type = 'button';
      b.style.background = c.hex;
      b.dataset.color = c.key;
      b.title = colorName(c.key);
      b.setAttribute('aria-label', colorName(c.key));
      b.setAttribute('aria-pressed', S.color === c.key ? 'true' : 'false');
      b.addEventListener('click', function () {
        S.color = S.color === c.key ? null : c.key; S.order = null; renderChips(); render();
      });
      colWrap.appendChild(b);
    });
  }

  function bindImgLoad(scope) {
    $$('img', scope).forEach(function (im) {
      if (im.complete && im.naturalWidth > 0) { im.classList.add('ld'); return; }
      im.addEventListener('load', function () { im.classList.add('ld'); }, { once: true });
      im.addEventListener('error', function () { im.classList.add('ld'); }, { once: true });
    });
  }

  function buildCard(l, o) {
    o = o || {};
    var mode = o.mode || 'main';
    var card = document.createElement('article');
    card.className = 'card';
    card.dataset.id = l.id;
    card.tabIndex = 0;
    card.setAttribute('role', 'button');
    card.setAttribute('aria-label', lookTitle(l));
    if (o.i != null) card.style.setProperty('--i', Math.min(o.i, 14));

    var html = '<div class="ph" style="aspect-ratio:' + l.w + '/' + l.h + '">' +
      '<img src="' + l.thumb + '" alt="' + esc(lookTitle(l)) + '" width="' + l.w + '" height="' + l.h + '" loading="lazy" decoding="async">' +
      '</div>';

    if (mode === 'main') {
      html += '<div class="ov-grad"></div>' +
        '<div class="c-info"><h3>' + esc(lookTitle(l)) + '</h3><p>' + esc(catName(l.cat)) + ' · ' + esc(seasonName(l.season)) + '</p></div>' +
        '<button type="button" class="pin' + (isSaved(l.id) ? ' on' : '') + '" data-pin="' + l.id + '" aria-label="' + esc(t('save')) + '" title="' + esc(t('save')) + '">📌</button>';
    } else if (mode === 'sim') {
      html += '<div class="sim-cap"><h4>' + esc(lookTitle(l)) + '</h4><p>' + esc(catName(l.cat)) + ' · ' + esc(seasonName(l.season)) + '</p></div>';
    } else if (mode === 'board') {
      html += '<div class="bcap"><h4>' + esc(lookTitle(l)) + '</h4><p>' + esc(catName(l.cat)) + ' · ' + esc(seasonName(l.season)) + '</p></div>' +
        '<button type="button" class="pin unpin" data-unpin="' + l.id + '" aria-label="' + esc(t('unpinToast')) + '" title="✕">✕</button>';
    }
    card.innerHTML = html;

    card.addEventListener('click', function (e) {
      if (e.target.closest('.pin')) return;
      if (o.open) o.open(l.id); else openDetail(l.id, o.list);
    });
    card.addEventListener('keydown', function (e) {
      if (e.target !== card && e.target.closest('.pin')) return;
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        if (o.open) o.open(l.id); else openDetail(l.id, o.list);
      }
    });

    var pin = card.querySelector('.pin');
    if (pin) {
      pin.addEventListener('click', function (e) {
        e.stopPropagation();
        if (pin.dataset.unpin) unpinFromBoard(S.bvBoard, pin.dataset.unpin);
        else openBoardSheet(pin.dataset.pin);
      });
    }
    return card;
  }

  function render() {
    var arr = filtered();
    var grid = $('#masonry');
    var frag = document.createDocumentFragment();
    arr.forEach(function (l, i) { frag.appendChild(buildCard(l, { i: i })); });
    grid.innerHTML = '';
    grid.appendChild(frag);
    bindImgLoad(grid);

    $('#resultCount').textContent = tf('count', arr.length);
    var active = S.cat !== 'all' || !!S.season || !!S.color || S.q.trim() !== '';
    $('#resetBtn').hidden = !active;
    $('#empty').hidden = arr.length > 0;
    grid.hidden = arr.length === 0;
    updatePinStates();
  }

  function updatePinStates() {
    $$('#masonry .pin[data-pin]').forEach(function (p) {
      var on = isSaved(p.dataset.pin);
      p.classList.toggle('on', on);
      p.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    var uniq = {};
    boards.forEach(function (b) { b.items.forEach(function (id) { uniq[id] = 1; }); });
    var bc = $('#boardCount');
    if (bc) bc.textContent = String(Object.keys(uniq).length);
  }

  function resetFilters() {
    S.cat = 'all'; S.season = null; S.color = null; S.q = ''; S.order = null;
    $('#q').value = ''; $('#qClear').hidden = true;
    renderChips(); render();
  }

  /* ---------- overlays ---------- */
  function showOverlay(id) {
    var node = document.getElementById(id);
    node.hidden = false;
    document.body.classList.add('lock');
    requestAnimationFrame(function () {
      requestAnimationFrame(function () { node.classList.add('show'); });
    });
  }
  function closeOverlay(id) {
    var node = document.getElementById(id);
    if (!node || node.hidden) return;
    node.classList.remove('show');
    setTimeout(function () {
      node.hidden = true;
      if (!document.querySelector('.ov:not([hidden])')) document.body.classList.remove('lock');
    }, 260);
  }

  /* ---------- detail ---------- */
  function openDetail(id, listIds) {
    var ids = (listIds && listIds.length) ? listIds.slice() : filtered().map(function (l) { return l.id; });
    if (ids.indexOf(id) < 0) {
      var f = filtered().map(function (l) { return l.id; });
      ids = f.indexOf(id) >= 0 ? f : [id];
    }
    S.detailList = ids;
    S.detailId = id;
    renderDetail(id);
    showOverlay('detail');
  }
  function goDetail(id) {
    if (S.detailList.indexOf(id) < 0) {
      var f = filtered().map(function (l) { return l.id; });
      S.detailList = f.indexOf(id) >= 0 ? f : S.detailList.concat([id]);
    }
    S.detailId = id;
    renderDetail(id);
  }
  function stepDetail(d) {
    if (!S.detailList.length) return;
    var i = S.detailList.indexOf(S.detailId);
    if (i < 0) i = 0;
    i = (i + d + S.detailList.length) % S.detailList.length;
    goDetail(S.detailList[i]);
  }

  function similar(l) {
    var baseTags = (l.tags.ko || []).map(function (x) { return x.toLowerCase(); });
    return LOOKS.filter(function (x) { return x.id !== l.id; }).map(function (x) {
      var sc = 0;
      if (x.cat === l.cat) sc += 3;
      if (x.season === l.season) sc += 2;
      x.colors.forEach(function (c) { if (l.colors.indexOf(c) >= 0) sc += 2; });
      var tx = (x.tags.ko || []).map(function (v) { return v.toLowerCase(); });
      tx.forEach(function (v) { if (baseTags.indexOf(v) >= 0) sc += 1; });
      return { x: x, sc: sc };
    }).sort(function (a, b) { return b.sc - a.sc || a.x.index - b.x.index; })
      .slice(0, 6).map(function (o) { return o.x; });
  }

  function renderDetail(id) {
    var l = getLook(id);
    if (!l) return;
    var img = $('#dImg');
    img.src = l.src;
    img.alt = lookTitle(l);
    img.width = l.w; img.height = l.h;
    var zoom = $('#dZoom');
    zoom.classList.remove('zoomed');
    $('#dZoomBtn').querySelector('span').textContent = t('zoomIn');

    $('#dRatio').textContent = ratioLabel(l);
    $('#dCat').textContent = catName(l.cat);
    $('#dSeason').textContent = seasonName(l.season);
    $('#dTitle').textContent = lookTitle(l);
    $('#dCap').textContent = lookCaption(l);

    var pal = $('#dPalette');
    pal.innerHTML = '';
    l.palette.forEach(function (hex) {
      var b = el('button', 'sw', '<i style="background:' + hex + '"></i><span>' + hex + '</span>');
      b.type = 'button';
      b.dataset.hex = hex;
      b.setAttribute('aria-label', hex + ' ' + t('copied'));
      b.addEventListener('click', function () { copyText(hex); toast(t('copied') + ' · ' + hex); });
      pal.appendChild(b);
    });

    var tg = $('#dTags');
    tg.innerHTML = '';
    lookTags(l).forEach(function (tag) {
      var s = document.createElement('span');
      s.textContent = '#' + tag;
      tg.appendChild(s);
    });

    var pos = S.detailList.indexOf(id);
    $('#dPos').textContent = (pos >= 0 ? (pos + 1) : '–') + ' / ' + S.detailList.length;

    updateDetailBoards(l);

    var a = $('#dDown');
    a.href = l.src;
    a.setAttribute('download', 'lookbook-on-' + l.id + '-' + slug(l.title.en) + '.webp');

    var sim = $('#simGrid');
    sim.innerHTML = '';
    similar(l).forEach(function (s, i) {
      sim.appendChild(buildCard(s, { mode: 'sim', i: i, open: function (sid) { goDetail(sid); } }));
    });
    bindImgLoad(sim);

    var infoEl = $('#dInfo'); if (infoEl) infoEl.scrollTop = 0;
    var cardEl = $('.detail-card'); if (cardEl) cardEl.scrollTop = 0;
  }

  function updateDetailBoards(l) {
    if (!l) return;
    var saved = boards.filter(function (b) { return b.items.indexOf(l.id) >= 0; });
    var btn = $('#dSave');
    btn.classList.toggle('on', saved.length > 0);
    btn.querySelector('span').textContent = saved.length ? t('savedState') : t('saveToBoard');

    var wrap = $('#dInBoards');
    wrap.innerHTML = '';
    if (saved.length) {
      var bLabel = document.createElement('b');
      bLabel.textContent = t('savedBoardsLabel');
      wrap.appendChild(bLabel);
      saved.forEach(function (bd) {
        var c = el('button', 'ib-chip', '📌 ' + esc(boardName(bd)));
        c.type = 'button';
        c.addEventListener('click', function () {
          closeOverlay('detail');
          setTimeout(function () { openBoardsView(bd.id); }, 200);
        });
        wrap.appendChild(c);
      });
    }
  }

  /* ---------- boards storage ---------- */
  function toggleBoard(boardId, lookId) {
    var b = boards.filter(function (x) { return x.id === boardId; })[0];
    if (!b) return;
    var i = b.items.indexOf(lookId);
    if (i >= 0) { b.items.splice(i, 1); toast(t('unpinToast')); }
    else { b.items.push(lookId); toast(t('pinToast')); }
    saveBoards();
    updatePinStates();
    if (!$('#detail').hidden) updateDetailBoards(getLook(S.detailId));
    if (!$('#boardsView').hidden) renderBoardsView();
  }
  function unpinFromBoard(boardId, lookId) {
    var b = boards.filter(function (x) { return x.id === boardId; })[0];
    if (!b) return;
    var i = b.items.indexOf(lookId);
    if (i >= 0) {
      b.items.splice(i, 1);
      saveBoards();
      toast(t('unpinToast'));
      updatePinStates();
      renderBoardsView();
    }
  }
  function createBoard(name) {
    var nm = String(name || '').trim();
    if (!nm) return null;
    if (boards.some(function (b) { return (b.name || '').toLowerCase() === nm.toLowerCase(); })) {
      toast(t('boardExists'));
      return null;
    }
    var b = { id: 'b' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5), name: nm, items: [] };
    boards.push(b);
    saveBoards();
    toast(t('boardCreated'));
    return b;
  }

  /* ---------- board sheet ---------- */
  function openBoardSheet(lookId) {
    S.boardSheetLook = lookId;
    renderBoardSheet();
    showOverlay('boardSheet');
  }
  function renderBoardSheet() {
    var l = getLook(S.boardSheetLook);
    if (!l) return;
    $('#bsLook').innerHTML = '<img src="' + l.thumb + '" alt="">' +
      '<div><h4>' + esc(lookTitle(l)) + '</h4><p>' + esc(catName(l.cat)) + ' · ' + esc(seasonName(l.season)) + '</p></div>';
    var list = $('#bsList');
    list.innerHTML = '';
    boards.forEach(function (b) {
      var on = b.items.indexOf(l.id) >= 0;
      var btn = el('button', 'board-opt' + (on ? ' on' : ''),
        '<span class="bo-name">' + esc(boardName(b)) + '</span>' +
        '<span class="bo-count">' + esc(tf('pinUnit', b.items.length)) + '</span>' +
        '<span class="bo-check">✓</span>');
      btn.type = 'button';
      btn.dataset.board = b.id;
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      btn.addEventListener('click', function () {
        toggleBoard(b.id, l.id);
        renderBoardSheet();
      });
      list.appendChild(btn);
    });
    $('#bsName').placeholder = t('newBoardPh');
  }

  /* ---------- boards view ---------- */
  function openBoardsView(boardId) {
    if (boardId) S.bvBoard = boardId;
    var cur = boards.filter(function (b) { return b.id === S.bvBoard; })[0];
    if (!cur || (cur.id === 'default' && cur.items.length === 0)) {
      var withItems = boards.filter(function (b) { return b.items.length > 0; })
        .sort(function (a, b) { return b.items.length - a.items.length; })[0];
      if (withItems) S.bvBoard = withItems.id;
    }
    if (!boards.some(function (b) { return b.id === S.bvBoard; })) S.bvBoard = boards[0].id;
    renderBoardsView();
    showOverlay('boardsView');
  }
  function renderBoardsView() {
    if (!boards.some(function (b) { return b.id === S.bvBoard; })) S.bvBoard = boards[0].id;
    var tabs = $('#bvTabs');
    tabs.innerHTML = '';
    boards.forEach(function (b) {
      var btn = el('button', 'bv-tab' + (b.id === S.bvBoard ? ' on' : ''),
        esc(boardName(b)) + ' <i>' + b.items.length + '</i>');
      btn.type = 'button';
      btn.dataset.board = b.id;
      btn.addEventListener('click', function () { S.bvBoard = b.id; renderBoardsView(); });
      tabs.appendChild(btn);
    });
    var cur = boards.filter(function (b) { return b.id === S.bvBoard; })[0] || boards[0];
    $('#bvDel').hidden = !cur || cur.id === 'default';

    var grid = $('#bvGrid');
    grid.innerHTML = '';
    var items = cur ? cur.items.map(getLook).filter(Boolean) : [];
    var ids = items.map(function (l) { return l.id; });
    items.forEach(function (l, i) {
      grid.appendChild(buildCard(l, { mode: 'board', i: i, list: ids }));
    });
    bindImgLoad(grid);
    $('#bvEmpty').hidden = items.length > 0;
    grid.hidden = items.length === 0;
  }

  /* ---------- slideshow ---------- */
  var SS_DUR = 4500;
  var ss = { list: [], i: 0, playing: false, elapsed: 0, startedAt: 0, raf: 0, front: 'a' };

  function startSlideshow() {
    var arr = filtered();
    if (!arr.length) { toast(t('empty')); return; }
    ss.list = arr.map(function (l) { return l.id; });
    ss.i = -1;
    ss.playing = true; ss.elapsed = 0; ss.startedAt = performance.now();
    ss.front = 'a';
    $('#ssA').classList.remove('on'); $('#ssB').classList.remove('on'); $('#ssA').removeAttribute('src'); $('#ssB').removeAttribute('src');
    var ov = $('#slideshow');
    ov.hidden = false; ov.classList.remove('ss-paused');
    document.body.classList.add('lock');
    $('#ssPause').textContent = '⏸';
    $('#ssPause').title = t('pause');
    arr.forEach(function (l) { var im = new Image(); im.src = l.src; });
    ssShow(0, true);
    cancelAnimationFrame(ss.raf);
    ss.raf = requestAnimationFrame(ssTick);
  }

  function ssShow(i, instant) {
    if (!ss.list.length) return;
    ss.i = ((i % ss.list.length) + ss.list.length) % ss.list.length;
    var l = getLook(ss.list[ss.i]);
    var imgA = $('#ssA'), imgB = $('#ssB');
    var cur = ss.front === 'a' ? imgA : imgB;
    var nxt = ss.front === 'a' ? imgB : imgA;
    if (instant) {
      cur.src = l.src; cur.alt = lookTitle(l);
      cur.classList.add('on'); nxt.classList.remove('on');
    } else {
      nxt.src = l.src; nxt.alt = lookTitle(l);
      var done = false;
      var swap = function () {
        if (done) return; done = true;
        nxt.classList.add('on'); cur.classList.remove('on');
        ss.front = ss.front === 'a' ? 'b' : 'a';
      };
      if (nxt.complete && nxt.naturalWidth > 0) swap();
      else { nxt.onload = swap; setTimeout(swap, 700); }
    }
    $('#ssBg').style.backgroundImage = 'url("' + l.thumb + '")';
    $('#ssCount').textContent = (ss.i + 1) + ' / ' + ss.list.length;
    $('#ssCat').textContent = catName(l.cat) + ' · ' + seasonName(l.season);
    $('#ssTitle').textContent = lookTitle(l);
    $('#ssCap').textContent = lookCaption(l);
    ss.elapsed = 0;
    ss.startedAt = performance.now();
    $('#ssBar').style.width = '0%';
  }

  function ssTick(now) {
    if ($('#slideshow').hidden) return;
    if (ss.playing) {
      var e = ss.elapsed + (now - ss.startedAt);
      var pct = Math.min(100, (e / SS_DUR) * 100);
      $('#ssBar').style.width = pct + '%';
      if (e >= SS_DUR) ssShow(ss.i + 1);
    }
    ss.raf = requestAnimationFrame(ssTick);
  }
  function toggleSSPause() {
    if (ss.playing) {
      ss.elapsed += performance.now() - ss.startedAt;
      ss.playing = false;
    } else {
      ss.startedAt = performance.now();
      ss.playing = true;
    }
    $('#slideshow').classList.toggle('ss-paused', !ss.playing);
    $('#ssPause').textContent = ss.playing ? '⏸' : '▶';
    $('#ssPause').title = ss.playing ? t('pause') : t('play');
    $('#ssPause').setAttribute('aria-label', $('#ssPause').title);
  }
  function ssNext(d) { if (!ss.list.length) return; ssShow(ss.i + d); }
  function closeSlideshow() {
    cancelAnimationFrame(ss.raf);
    var ov = $('#slideshow');
    ov.hidden = true; ov.classList.remove('ss-paused');
    $('#ssA').classList.remove('on'); $('#ssB').classList.remove('on');
    ss.playing = false;
    if (!document.querySelector('.ov:not([hidden])')) document.body.classList.remove('lock');
  }

  /* ---------- clipboard ---------- */
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).catch(function () { fallbackCopy(text); });
    } else fallbackCopy(text);
  }
  function fallbackCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(ta);
  }

  /* ---------- language ---------- */
  function applyLang() {
    document.documentElement.lang = S.lang;
    document.title = t('htmlTitle');
    var md = document.querySelector('meta[name="description"]');
    if (md) md.setAttribute('content', t('metaDesc'));
    $$('[data-i18n]').forEach(function (n) { n.textContent = t(n.dataset.i18n); });
    $$('[data-i18n-ph]').forEach(function (n) { n.setAttribute('placeholder', t(n.dataset.i18nPh)); });
    var qi = $('#q');
    if (qi) qi.setAttribute('placeholder', window.innerWidth < 640 ? t('searchPhShort') : t('searchPh'));
    $$('[data-i18n-title]').forEach(function (n) {
      var v = t(n.dataset.i18nTitle); n.title = v; n.setAttribute('aria-label', v);
    });
    $$('.lang button').forEach(function (b) { b.classList.toggle('on', b.dataset.lang === S.lang); });
    applyTheme();
    renderChips();
    render();
    if (!$('#detail').hidden && S.detailId) renderDetail(S.detailId);
    if (!$('#boardSheet').hidden) renderBoardSheet();
    if (!$('#boardsView').hidden) renderBoardsView();
  }

  /* ---------- events ---------- */
  function wire() {
    // language
    $$('.lang button').forEach(function (b) {
      b.addEventListener('click', function () {
        if (b.dataset.lang === S.lang) return;
        S.lang = b.dataset.lang;
        store.set(LS.lang, S.lang);
        applyLang();
      });
    });
    // theme
    $('#themeBtn').addEventListener('click', function () {
      S.theme = S.theme === 'dark' ? 'light' : 'dark';
      store.set(LS.theme, S.theme);
      applyTheme();
    });
    // search
    var q = $('#q');
    q.addEventListener('input', function () {
      S.q = q.value; S.order = null;
      $('#qClear').hidden = q.value === '';
      render();
    });
    $('#qClear').addEventListener('click', function () {
      q.value = ''; S.q = ''; S.order = null; $('#qClear').hidden = true; render(); q.focus();
    });
    // shuffle
    $('#shuffleBtn').addEventListener('click', function () {
      var ids = filtered().map(function (l) { return l.id; });
      for (var i = ids.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1));
        var tmp = ids[i]; ids[i] = ids[j]; ids[j] = tmp;
      }
      S.order = ids;
      render();
      toast('🎲 ' + t('shuffle'));
    });
    // reset
    $('#resetBtn').addEventListener('click', resetFilters);
    $('#emptyReset').addEventListener('click', resetFilters);
    // toolbar buttons
    $('#ssBtn').addEventListener('click', startSlideshow);
    $('#boardBtn').addEventListener('click', function () { openBoardsView(); });

    // detail
    $('#dClose').addEventListener('click', function () { closeOverlay('detail'); });
    $('#dPrev').addEventListener('click', function () { stepDetail(-1); });
    $('#dNext').addEventListener('click', function () { stepDetail(1); });
    $('#dSave').addEventListener('click', function () { if (S.detailId) openBoardSheet(S.detailId); });
    var dz = $('#dZoom');
    function toggleZoom() {
      var on = dz.classList.toggle('zoomed');
      $('#dZoomBtn').querySelector('span').textContent = on ? t('zoomOut') : t('zoomIn');
      if (on) {
        dz.scrollLeft = Math.max(0, (dz.scrollWidth - dz.clientWidth) / 2);
        dz.scrollTop = Math.max(0, (dz.scrollHeight - dz.clientHeight) / 3);
      }
    }
    $('#dZoomBtn').addEventListener('click', function (e) { e.stopPropagation(); toggleZoom(); });
    $('#dImg').addEventListener('click', toggleZoom);

    // board sheet
    $('#bsDone').addEventListener('click', function () { closeOverlay('boardSheet'); });
    $('#bsForm').addEventListener('submit', function (e) {
      e.preventDefault();
      var inp = $('#bsName');
      var nm = inp.value.trim();
      if (!nm) { inp.focus(); return; }
      var b = createBoard(nm);
      if (b) {
        inp.value = '';
        if (S.boardSheetLook) toggleBoard(b.id, S.boardSheetLook);
        renderBoardSheet();
      }
    });

    // boards view
    $('#bvDel').addEventListener('click', function () {
      var cur = boards.filter(function (b) { return b.id === S.bvBoard; })[0];
      if (!cur) return;
      if (cur.id === 'default') { toast(t('boardDefaultLock')); return; }
      boards = boards.filter(function (b) { return b.id !== cur.id; });
      saveBoards();
      S.bvBoard = 'default';
      toast(t('boardDeleted'));
      updatePinStates();
      renderBoardsView();
    });

    // slideshow
    $('#ssClose').addEventListener('click', closeSlideshow);
    $('#ssPause').addEventListener('click', toggleSSPause);
    $('#slideshow').addEventListener('click', function (e) {
      if (e.target.closest('.ss-btn')) return;
      ssNext(1);
    });

    // backdrops & close buttons
    document.addEventListener('click', function (e) {
      var c = e.target.closest('[data-close]');
      if (!c) return;
      var id = c.dataset.close;
      if (id === 'slideshow') closeSlideshow(); else closeOverlay(id);
    });

    // placeholder adapts to viewport width
    var wasNarrow = window.innerWidth < 640;
    window.addEventListener('resize', function () {
      var narrow = window.innerWidth < 640;
      if (narrow !== wasNarrow) {
        wasNarrow = narrow;
        var inp = $('#q');
        if (inp) inp.setAttribute('placeholder', narrow ? t('searchPhShort') : t('searchPh'));
      }
    });

    // keyboard
    document.addEventListener('keydown', function (e) {
      if (!$('#slideshow').hidden) {
        if (e.key === 'Escape') closeSlideshow();
        else if (e.key === ' ') { e.preventDefault(); toggleSSPause(); }
        else if (e.key === 'ArrowRight') ssNext(1);
        else if (e.key === 'ArrowLeft') ssNext(-1);
        return;
      }
      var sheetOpen = $('#boardSheet').classList.contains('show');
      var detailOpen = $('#detail').classList.contains('show');
      var boardsOpen = $('#boardsView').classList.contains('show');
      if (e.key === 'Escape') {
        if (sheetOpen) closeOverlay('boardSheet');
        else if (detailOpen) closeOverlay('detail');
        else if (boardsOpen) closeOverlay('boardsView');
        return;
      }
      if (detailOpen && !sheetOpen && !boardsOpen) {
        if (e.key === 'ArrowRight') stepDetail(1);
        else if (e.key === 'ArrowLeft') stepDetail(-1);
      }
    });
  }

  function registerSW() {
    if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1')) {
      window.addEventListener('load', function () {
        navigator.serviceWorker.register('./sw.js').catch(function () {});
      });
    }
  }

  function init() {
    wire();
    applyLang();
    registerSW();
  }

  init();
})();
