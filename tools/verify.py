#!/usr/bin/env python3
"""룩북ON v2 — 로컬 서버 + Playwright 전 기능 검증 (모바일 390×844 · 데스크톱 1280×720).

사용법:
  LD_LIBRARY_PATH=$PWD/.sysroot/root/usr/lib/x86_64-linux-gnu python3 lookbook-on/tools/verify.py
  LD_LIBRARY_PATH=$PWD/.sysroot/root/usr/lib/x86_64-linux-gnu python3 lookbook-on/tools/verify.py https://kiyoung762-design.github.io/lookbook-on/
"""
import sys, os, re, json, time, threading, functools, urllib.request, urllib.parse
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
WS = os.path.abspath(os.path.join(ROOT, '..'))
SHOTS = os.path.join(WS, 'downloads')
os.makedirs(SHOTS, exist_ok=True)
LIVE = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].startswith('http') else None

CHECKS = []
def check(name, ok, detail=''):
    CHECKS.append({'name': name, 'ok': bool(ok), 'detail': str(detail)[:400]})
    print(('PASS ' if ok else 'FAIL ') + name + (('  — ' + str(detail)[:300]) if detail else ''), flush=True)

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def serve():
    handler = functools.partial(Quiet, directory=ROOT)
    ThreadingHTTPServer.allow_reuse_address = True
    httpd = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port

def http_status(url):
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 lookbook-on-verify'})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read()
        except Exception as e:
            last = e
            time.sleep(0.8 * (attempt + 1))
    return 0, str(last).encode()

LOOK_IDS = ['l%02d' % i for i in range(1, 105)]
CHAR_IDS = ['l%02d' % i for i in range(22, 32)] + ['l%02d' % i for i in range(42, 82)]
FASHION_NEW = ['l%02d' % i for i in range(82, 105)]
NEW_LOOK_IDS = ['l%02d' % i for i in range(32, 42)]

def attach(page, bag):
    page.on('pageerror', lambda e: bag['pageerror'].append(str(e)))
    page.on('console', lambda m: bag['console'].append(m.text) if m.type == 'error' else None)
    page.on('requestfailed', lambda r: bag['reqfail'].append(r.url[:160] + ' ' + str(r.failure)))
    page.on('response', lambda r: bag['bad'].append(f'{r.status} {r.url[:160]}') if r.status >= 400 else None)

def wait_show(page, sel):
    page.wait_for_selector(sel + '.show', timeout=5000)
    page.wait_for_timeout(300)

def wait_gone(page, sel):
    page.wait_for_selector(sel, state='hidden', timeout=5000)
    page.wait_for_timeout(120)

def feed_info(page):
    return page.evaluate('''() => {
      const cards = [...document.querySelectorAll('#masonry .card')];
      const live = cards.filter(c => c.style.display !== 'none');
      const cols = new Set(live.map(c => Math.round(c.getBoundingClientRect().left)));
      const imgs = [...document.querySelectorAll('#masonry img')];
      return {
        n: live.length, totalCards: cards.length, cols: cols.size,
        ids: live.slice(0, 6).map(c => c.dataset.id),
        broken: imgs.filter(i => i.complete && i.naturalWidth === 0).length,
        unloaded: imgs.filter(i => !(i.complete && i.naturalWidth > 0)).length,
        count: (document.querySelector('#resultCount') || {}).textContent || '',
        modes: [...document.querySelectorAll('.mode i')].map(x => x.textContent),
        overflow: document.documentElement.scrollWidth - window.innerWidth,
        forbidden: (document.body.innerText.match(/피클|pickle/ig) || []).length,
        more: document.querySelector('#moreWrap') ? !document.querySelector('#moreWrap').hidden : false,
        moreLeft: (document.querySelector('#moreLeft') || {}).textContent || '',
        strip: document.querySelector('#archStrip') ? !document.querySelector('#archStrip').hidden : false,
        stripTxt: (document.querySelector('#archSrcs') || {}).innerText || ''
      };
    }''')

def wait_img_settle(page, timeout=12000):
    try:
        page.wait_for_function("() => [...document.querySelectorAll('#masonry .card:not(.dead) img')].every(i => i.complete && i.naturalWidth > 0)", timeout=timeout)
    except Exception:
        pass

def main():
    httpd = None
    if LIVE:
        base = LIVE if LIVE.endswith('/') else LIVE + '/'
    else:
        httpd, port = serve()
        base = f'http://127.0.0.1:{port}/'
    origin = urllib.parse.urlparse(base).scheme + '://' + urllib.parse.urlparse(base).netloc
    print('BASE', base, flush=True)

    # ---------- 1. HTTP 200 checks ----------
    paths = ['', 'index.html', 'css/app.css', 'js/i18n.js', 'js/looks-data.js', 'js/archive.js', 'js/app.js',
             'manifest.json', 'sw.js', 'og-cover.jpg',
             'data/archive/manifest.json', 'data/archive/cma.json', 'data/archive/met.json',
             'icons/favicon-32.png', 'icons/favicon.png', 'icons/apple-touch-icon.png',
             'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-192-maskable.png', 'icons/icon-512-maskable.png']
    for lid in LOOK_IDS:
        paths.append(f'assets/looks/{lid}.webp')
        paths.append(f'assets/looks/t/{lid}.webp')
    bad = []; sw_body = b''
    for p in paths:
        st, body = http_status(base + p)
        if st != 200: bad.append(f'{p} -> {st}')
        if p == 'sw.js': sw_body = body
    check('모든 에셋 HTTP 200 (AI 104장 원본+썸네일 208 + 앱/데이터 20 = %d)' % len(paths), not bad, '; '.join(bad) or 'all 200')
    check('sw.js v2 캐시(lookbookon-shell-v2, 104장 루프)', b'lookbookon-shell-v2' in sw_body and b'<= 104' in sw_body, len(sw_body))

    with sync_playwright() as pw:
        browser = pw.chromium.launch()

        # ================= MOBILE 390×844 =================
        ctx = browser.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        try: ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=origin)
        except Exception as e: print('grant_permissions skipped:', e)
        # v1 시절 내 보드(localStorage)가 그대로 살아남는지 — 미리 심어 둔다
        ctx.add_init_script("try{ if(!localStorage.getItem('lookbookon.boards.v1')) localStorage.setItem('lookbookon.boards.v1', JSON.stringify([{id:'default',name:null,items:['l01','l05']}])); }catch(e){}")
        mbag = {'pageerror': [], 'console': [], 'reqfail': [], 'bad': []}
        pm = ctx.new_page()
        attach(pm, mbag)
        pm.goto(base, wait_until='networkidle')
        pm.wait_for_function("() => window.LB_ARCHIVE && window.LB_ARCHIVE.loaded === true", timeout=40000)
        pm.wait_for_timeout(700)
        wait_img_settle(pm)

        gi = feed_info(pm)
        check('모바일: AI 오리지널 104장 + 아카이브 16,671점 = 16,775점 로드', gi['modes'] == ['16,775', '104', '16,671'], gi['modes'])
        check('모바일: 첫 화면이 AI 오리지널부터 시작 (전체 탭)', gi['ids'][0] == 'l01' and gi['n'] == 24, (gi['ids'], gi['n']))
        check('모바일: 메이슨리 2열', gi['cols'] == 2, gi['cols'])
        check('모바일: 첫 화면 이미지 깨짐 0 · 미로드 0', gi['broken'] == 0 and gi['unloaded'] == 0, (gi['broken'], gi['unloaded']))
        check('모바일: 가로 오버플로 0', gi['overflow'] <= 0, gi['overflow'])
        check('모바일: 금지어(피클) 0', gi['forbidden'] == 0, gi['forbidden'])
        check('모바일: 결과 문구 16,775점의 화보', gi['count'].strip() == '16,775점의 화보', gi['count'])
        check('모바일: v1 내 보드(l01,l05) 마이그레이션 유지 (배지 2)', pm.locator('#boardCount').inner_text().strip() == '2', pm.locator('#boardCount').inner_text())

        # ---- 전체 탭 스크롤: AI 다음 아카이브로 자연스럽게 이어지는지 ----
        for _i in range(6):
            pm.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pm.wait_for_timeout(700)
        gi2 = feed_info(pm)
        ids_mid = pm.evaluate("() => [...document.querySelectorAll('#masonry .card')].map(c => c.dataset.id)")
        has_arch = any(not i.startswith('l') for i in ids_mid)
        check('전체 탭: 스크롤 시 카드 증가 + AI 뒤로 아카이브 카드 등장', gi2['n'] > gi['n'] and has_arch, (gi['n'], gi2['n'], ids_mid[-3:]))
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(500)

        # ---- AI 오리지널 탭 ----
        pm.click('.mode[data-tab="ai"]'); pm.wait_for_timeout(600)
        for _ in range(8):
            pm.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pm.wait_for_timeout(450)
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(300)
        wait_img_settle(pm)
        try: pm.wait_for_function("() => document.querySelectorAll('#masonry .card').length === 104", timeout=8000)
        except Exception: pass
        ai = feed_info(pm)
        check('AI 탭: 104장 모두 렌더 · 결과 문구 104장의 AI 오리지널', ai['n'] == 104 and ai['count'].strip() == '104장의 AI 오리지널', (ai['n'], ai['count']))
        check('AI 탭: 이미지 깨짐 0', ai['broken'] == 0, ai['broken'])
        ai_ids = pm.evaluate("() => [...document.querySelectorAll('#masonry .card')].map(c => c.dataset.id)")
        check('AI 탭: 자체 신작 20장(l22~l41) + 기영님 제공 63장(l42~l104) 포함', all(x in ai_ids for x in CHAR_IDS + NEW_LOOK_IDS + FASHION_NEW), [x for x in CHAR_IDS + NEW_LOOK_IDS + FASHION_NEW if x not in ai_ids])
        # 캐릭터·일러스트 필터
        pm.click('#catChips [data-cat="character"]'); pm.wait_for_timeout(700)
        for _i in range(4):
            pm.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pm.wait_for_timeout(500)
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(300)
        wait_img_settle(pm)
        ch = feed_info(pm)
        ch_ids = pm.evaluate("() => [...document.querySelectorAll('#masonry .card')].map(c => c.dataset.id)")
        check('AI 탭: 캐릭터·일러스트 필터 → 50장(l22~l31 + l42~l81)', ch['n'] == 50 and sorted(ch_ids) == CHAR_IDS and ch['count'].strip() == '50점 찾음', (ch['n'], ch_ids, ch['count']))
        check('AI 탭: 캐릭터 이미지 깨짐 0 · 미로드 0', ch['broken'] == 0 and ch['unloaded'] == 0, (ch['broken'], ch['unloaded']))
        # l42(기영님 제공 Gemini 일러스트)가 화면에 들어오도록 살짝 내려서 촬영
        pm.evaluate("() => { const c = document.querySelector('#masonry .card[data-id=\"l42\"]'); if (c) window.scrollTo(0, Math.max(0, c.getBoundingClientRect().top + window.scrollY - 470)); }")
        pm.wait_for_timeout(600); wait_img_settle(pm)
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_v2_ai_chars_m.png'))
        print('shot lookbook_v2_ai_chars_m.png')
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(300)

        # 캐릭터 신작 HTTP 200 (원본+썸네일)
        badc = []
        for lid in CHAR_IDS:
            for sub in ('assets/looks/%s.webp' % lid, 'assets/looks/t/%s.webp' % lid):
                st, _ = http_status(base + sub)
                if st != 200: badc.append(f'{sub}->{st}')
        check('캐릭터 50장(l22~l31·l42~l81) 원본·썸네일 HTTP 200', not badc, badc)
        # 캐릭터 상세 모달 (AI 오리지널 모달: 팔레트 보이고 아카이브 박스 숨김)
        pm.click('#masonry .card[data-id="l25"]'); wait_show(pm, '#detail')
        dm = pm.evaluate("""() => ({ t: document.querySelector('#dTitle').textContent, aiExtra: !document.querySelector('#dAiExtra').hidden,
            arch: !document.querySelector('#dArch').hidden, pal: document.querySelectorAll('#dPalette .sw').length,
            tags: document.querySelectorAll('#dTags span').length, sim: document.querySelectorAll('#simGrid .card').length,
            down: document.querySelector('#dDownTx').textContent, pageHidden: document.querySelector('#dPage').hidden })""")
        check('AI 상세: 팔레트 4색 · 태그 · 비슷한 무드 6 · 아카이브 박스 숨김', dm['aiExtra'] and not dm['arch'] and dm['pal'] == 4 and dm['tags'] >= 3 and dm['sim'] == 6 and dm['pageHidden'], dm)
        pm.keyboard.press('Escape'); wait_gone(pm, '#detail')
        pm.click('#resetBtn'); pm.wait_for_timeout(400)

        # ---- 세계 아카이브 탭 ----
        pm.click('.mode[data-tab="archive"]'); pm.wait_for_timeout(800)
        wait_img_settle(pm)
        ar = feed_info(pm)
        check('아카이브 탭: 결과 문구 16,671점의 세계 아카이브', ar['count'].strip() == '16,671점의 세계 아카이브', ar['count'])
        check('아카이브 탭: 출처 스트립 (메트 32 · 클리블랜드 16,639 · CC0)', ar['strip'] and '16,639' in ar['stripTxt'] and '32' in ar['stripTxt'] and 'CC0' in ar['stripTxt'], ar['stripTxt'].replace('\n', ' '))
        check('아카이브 탭: 1차 청크 24장 · 더 보기 (16,647점 남음)', ar['n'] == 24 and ar['more'] and '16,647' in ar['moreLeft'], (ar['n'], ar['moreLeft']))
        n1 = ar['n']
        for _ in range(4):
            pm.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pm.wait_for_timeout(700)
        n2 = feed_info(pm)['n']
        check('아카이브: 무한 스크롤(IntersectionObserver)로 자동 추가 로드', n2 >= n1 + 72, (n1, n2))
        pm.click('#moreBtn'); pm.wait_for_timeout(500)
        n3 = feed_info(pm)['n']
        check('아카이브: 「더 보기」 버튼으로 +24장', n3 == n2 + 24, (n2, n3))
        wait_img_settle(pm)
        ar2 = feed_info(pm)
        check('아카이브: 스크롤 후 깨진 이미지 0 (미술관 CDN 직결)', ar2['broken'] == 0, ar2['broken'])
        # 스크린샷: 아카이브 피드 중간 지점
        pm.evaluate("window.scrollTo(0, 900)"); pm.wait_for_timeout(700); wait_img_settle(pm)
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_v2_archive_m.png'))
        print('shot lookbook_v2_archive_m.png')
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(400)

        # 카테고리 필터
        pm.click('#catChips [data-cat="hanbok"]'); pm.wait_for_timeout(600)
        hb = feed_info(pm)
        hb_cats = pm.evaluate("() => [...document.querySelectorAll('#masonry .card')].slice(0,6).map(c => LB_ARCHIVE.get(c.dataset.id).cat)")
        check('아카이브 필터: 한복·동양 → 4,577점', hb['count'].strip() == '4,577점 찾음' and all(c == 'hanbok' for c in hb_cats), (hb['count'], hb_cats))
        pm.click('#catChips [data-cat="arch"]'); pm.wait_for_timeout(600)
        arch = feed_info(pm)
        arch_cats = pm.evaluate("() => [...document.querySelectorAll('#masonry .card')].slice(0,6).map(c => LB_ARCHIVE.get(c.dataset.id).cat)")
        check('아카이브 필터: 건축 → 404점', arch['count'].strip() == '404점 찾음' and all(c == 'arch' for c in arch_cats), (arch['count'], arch_cats))
        pm.click('#catChips [data-cat="street"]'); pm.wait_for_timeout(600)
        stn = feed_info(pm)
        check('아카이브 필터: 스트릿 → 658점', stn['count'].strip() == '658점 찾음', stn['count'])
        pm.click('#resetBtn'); pm.wait_for_timeout(500)

        # 검색 (아카이브)
        pm.fill('#q', 'Monet'); pm.wait_for_timeout(700)
        srch = feed_info(pm)
        srch_ids = pm.evaluate("() => [...document.querySelectorAll('#masonry .card')].map(c => c.dataset.id)")
        n_m = int(re.sub(r'[^0-9]', '', srch['count']) or 0)
        check('아카이브 검색: "Monet" → 5점 이상, 모두 아카이브 작품', n_m >= 5 and srch['count'].strip() == f'{n_m}점 찾음' and all(i.startswith('cma-') or i.startswith('met-') for i in srch_ids), (srch['count'], srch_ids))
        pm.click('#qClear'); pm.wait_for_timeout(500)

        # ---- 아카이브 상세 모달 (+ 내 보드 저장) ----
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(300)
        first_id = pm.evaluate("() => document.querySelector('#masonry .card').dataset.id")
        pm.click('#masonry .card'); wait_show(pm, '#detail')
        pm.wait_for_timeout(1200)
        det = pm.evaluate("""() => { const im = document.querySelector('#dImg'); return {
            id: firstId, t: document.querySelector('#dTitle').textContent, sub: document.querySelector('#dSub').textContent,
            cat: document.querySelector('#dCat').textContent, srcTag: document.querySelector('#dSeason').textContent,
            cc0: !document.querySelector('#dCc0').hidden, cc0t: document.querySelector('#dCc0').textContent,
            arch: !document.querySelector('#dArch').hidden, aiExtraHidden: document.querySelector('#dAiExtra').hidden,
            lic: document.querySelector('#dLic').textContent, src: document.querySelector('#dSrc').textContent,
            med: document.querySelector('#dMed').textContent, note: document.querySelector('#dArch .d-arch-note').textContent,
            page: document.querySelector('#dPage').href, pageHidden: document.querySelector('#dPage').hidden,
            downTx: document.querySelector('#dDownTx').textContent, downHref: document.querySelector('#dDown').href,
            sim: document.querySelectorAll('#simGrid .card').length, imgOk: im.complete && im.naturalWidth > 0, imgW: im.naturalWidth,
            pos: document.querySelector('#dPos').textContent, ratioHidden: document.querySelector('#dRatio').hidden,
            simBroken: [...document.querySelectorAll('#simGrid img')].filter(i => i.complete && i.naturalWidth === 0).length
          }; }""".replace('firstId', "'" + first_id + "'"))
        check('아카이브 상세: CC0 라이선스 박스 + 출처 + 원천 페이지 링크', det['arch'] and det['aiExtraHidden'] and 'CC0' in det['lic'] and ('클리블랜드' in det['src'] or '메트로폴리탄' in det['src']) and det['pageHidden'] is False and (det['page'].startswith('https://clevelandart.org/art/') or det['page'].startswith('https://www.metmuseum.org/art/collection/search/')), (det['lic'], det['src'], det['page']))
        check('아카이브 상세: 제목·작가/연도·카테고리·재료·태그·비슷한 작품 6', bool(det['t']) and bool(det['sub']) and det['cc0'] and det['cc0t'] == 'CC0' and bool(det['med']) and det['sim'] == 6, det)
        check('아카이브 상세: 고화질 원본 이미지 로드 · 원본 크기로 보기 버튼', det['imgOk'] and det['downTx'] == '원본 크기로 보기' and det['downHref'].startswith('https://'), (det['imgOk'], det['imgW'], det['downTx'], det['downHref'][:60]))
        check('아카이브 상세: 비슷한 작품 이미지 깨짐 0', det['simBroken'] == 0, det['simBroken'])
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_v2_detail_m.png'))
        print('shot lookbook_v2_detail_m.png')

        # 내 보드 저장
        pm.click('#dSave'); wait_show(pm, '#boardSheet')
        pm.click('#bsList .board-opt[data-board="default"]'); pm.wait_for_timeout(300)
        pm.click('#bsDone'); wait_gone(pm, '#boardSheet')
        boards = pm.evaluate("() => JSON.parse(localStorage.getItem('lookbookon.boards.v1'))")
        def_items = boards[0]['items']
        check('아카이브 작품 내 보드 저장 (localStorage, v1 보드 유지)', first_id in def_items and 'l01' in def_items and 'l05' in def_items and len(def_items) == 3, def_items)
        check('저장 후 보드 배지 3', pm.locator('#boardCount').inner_text().strip() == '3', pm.locator('#boardCount').inner_text())
        pm.keyboard.press('Escape'); wait_gone(pm, '#detail')

        # ---- 내 보드 뷰 ----
        pm.click('#boardBtn'); wait_show(pm, '#boardsView')
        pm.wait_for_timeout(600); wait_img_settle(pm, 6000)
        bv = pm.evaluate("() => ({ n: document.querySelectorAll('#bvGrid .card').length, ids: [...document.querySelectorAll('#bvGrid .card')].map(c => c.dataset.id), tabs: document.querySelector('#bvTabs').innerText.replace(/\\n/g,' ') })")
        check('내 보드 뷰: v1 핀 2 + 아카이브 핀 1 = 3장', bv['n'] == 3 and 'l01' in bv['ids'] and 'l05' in bv['ids'] and first_id in bv['ids'], bv)
        pm.click('#bvGrid .card[data-id="%s"] .pin.unpin' % first_id); pm.wait_for_timeout(400)
        bv2 = pm.evaluate("() => ({ n: document.querySelectorAll('#bvGrid .card').length, badge: document.querySelector('#boardCount').textContent })")
        check('내 보드: 아카이브 핀 해제 → 2장 · 배지 2', bv2['n'] == 2 and bv2['badge'] == '2', bv2)
        pm.click('#boardsView .ov-x.sm'); wait_gone(pm, '#boardsView')

        # ---- 슬라이드쇼 ----
        pm.click('#ssBtn'); pm.wait_for_selector('#slideshow', state='visible', timeout=5000)
        pm.wait_for_timeout(900)
        ss1 = pm.evaluate("() => ({ c: document.querySelector('#ssCount').textContent, t: document.querySelector('#ssTitle').textContent, cat: document.querySelector('#ssCat').textContent, imgOk: document.querySelector('#ssA').complete && document.querySelector('#ssA').naturalWidth > 0 })")
        check('슬라이드쇼: 아카이브 필터 목록(16,671)으로 시작', ss1['c'].startswith('1 / 16,671') and bool(ss1['t']) and 'CMA' in ss1['cat'], ss1)
        pm.click('#slideshow', position={'x': 20, 'y': 400}); pm.wait_for_timeout(1000)
        ss2 = pm.evaluate("() => document.querySelector('#ssCount').textContent")
        check('슬라이드쇼: 탭으로 다음 작품', ss2.startswith('2 / 16,671'), ss2)
        pm.click('#ssClose'); wait_gone(pm, '#slideshow')
        pm.wait_for_timeout(200)

        # ---- 테마 · 언어 ----
        pm.click('#themeBtn'); pm.wait_for_timeout(250)
        dark = pm.evaluate("() => document.documentElement.getAttribute('data-theme')")
        pm.click('#themeBtn'); pm.wait_for_timeout(250)
        light = pm.evaluate("() => document.documentElement.getAttribute('data-theme')")
        check('테마: 다크 ↔ 라이트 전환', dark == 'dark' and light == 'light', (dark, light))
        pm.click('.lang button[data-lang="en"]'); pm.wait_for_timeout(500)
        en = pm.evaluate("() => ({ rc: document.querySelector('#resultCount').textContent, tab: document.querySelector('.mode[data-tab=archive] .m-tx').textContent, cat: document.querySelector('#catChips [data-cat=character]').textContent })")
        check('언어 EN: 문구 전환', en['rc'] == '16,671 archive works' and en['tab'] == 'World Archive' and en['cat'] == 'Characters', en)
        pm.click('.lang button[data-lang="ja"]'); pm.wait_for_timeout(500)
        ja = pm.evaluate("() => ({ rc: document.querySelector('#resultCount').textContent, tab: document.querySelector('.mode[data-tab=archive] .m-tx').textContent })")
        check('언어 JA: 문구 전환', ja['rc'] == '16,671点の世界アーカイブ' and ja['tab'] == '世界アーカイブ', ja)
        pm.click('.lang button[data-lang="ko"]'); pm.wait_for_timeout(500)

        # ---- PWA ----
        pwa = pm.evaluate("() => ({ man: !!document.querySelector('link[rel=manifest]'), apple: !!document.querySelector('link[rel=apple-touch-icon]') })")
        check('PWA manifest · apple-touch-icon 링크', pwa['man'] and pwa['apple'], pwa)
        try:
            pm.wait_for_function("() => navigator.serviceWorker && navigator.serviceWorker.getRegistrations().then(r => r.length > 0)", timeout=100)
        except Exception:
            pass
        pm.wait_for_timeout(600)
        swc = pm.evaluate("async () => { if(!navigator.serviceWorker) return -1; const r = await navigator.serviceWorker.getRegistrations(); return r.length; }")
        check('서비스 워커 등록 (v2)', swc >= 1, swc)

        # ---- 최종 상태 ----
        fin = feed_info(pm)
        check('모바일 최종: 가로 오버플로 0 · 금지어 0', fin['overflow'] <= 0 and fin['forbidden'] == 0, (fin['overflow'], fin['forbidden']))
        check('모바일: pageerror 0', len(mbag['pageerror']) == 0, mbag['pageerror'][:3])
        check('모바일: 콘솔 에러 0', len(mbag['console']) == 0, mbag['console'][:3])
        check('모바일: 실패 요청 0 · 4xx/5xx 0', len(mbag['reqfail']) == 0 and len(mbag['bad']) == 0, (mbag['reqfail'][:3], mbag['bad'][:3]))
        ctx.close()

        # ================= DESKTOP 1280×720 =================
        dctx = browser.new_context(viewport={'width': 1280, 'height': 720}, device_scale_factor=1)
        dbag = {'pageerror': [], 'console': [], 'reqfail': [], 'bad': []}
        pd = dctx.new_page()
        attach(pd, dbag)
        pd.goto(base, wait_until='networkidle')
        pd.wait_for_function("() => window.LB_ARCHIVE && window.LB_ARCHIVE.loaded === true", timeout=40000)
        pd.wait_for_timeout(700)
        wait_img_settle(pd)
        # 스크롤로 2청크 이상 + 아카이브까지 보이게
        pd.evaluate("window.scrollTo(0, 1400)"); pd.wait_for_timeout(900)
        pd.evaluate("window.scrollTo(0, 0)"); pd.wait_for_timeout(700)
        wait_img_settle(pd)
        dg = feed_info(pd)
        check('데스크톱 1280: 4열 메이슨리', dg['cols'] == 4, dg['cols'])
        check('데스크톱: 16,775점 카운터 · 깨짐 0 · 오버플로 0', dg['modes'] == ['16,775', '104', '16,671'] and dg['broken'] == 0 and dg['overflow'] <= 0, (dg['modes'], dg['broken'], dg['overflow']))
        # AI 오리지널 뒤로 첫 아카이브 카드가 보이는 지점까지 내려서 '전체' 믹스 피드를 담는다
        pd.evaluate("() => { const a = document.querySelector('#masonry .card.is-arch'); if (a) window.scrollTo(0, Math.max(0, a.getBoundingClientRect().top + window.scrollY - 170)); }")
        pd.wait_for_timeout(900); wait_img_settle(pd)
        pd.screenshot(path=os.path.join(SHOTS, 'lookbook_v2_d.png'))
        print('shot lookbook_v2_d.png')
        # 데스크톱 아카이브 상세 (2단 레이아웃)
        pd.click('.mode[data-tab="archive"]'); pd.wait_for_timeout(700); wait_img_settle(pd)
        did = pd.evaluate("() => document.querySelector('#masonry .card').dataset.id")
        pd.click('#masonry .card'); wait_show(pd, '#detail'); pd.wait_for_timeout(900)
        dd = pd.evaluate("() => { const c = document.querySelector('.detail-card'); const cs = getComputedStyle(c); return { cols: cs.gridTemplateColumns.split(' ').length, arch: !document.querySelector('#dArch').hidden, lic: document.querySelector('#dLic').textContent, imgOk: document.querySelector('#dImg').naturalWidth > 0 }; }")
        check('데스크톱 아카이브 상세: 2단 레이아웃 · CC0 박스 · 원본 로드', dd['cols'] == 2 and dd['arch'] and 'CC0' in dd['lic'] and dd['imgOk'], dd)
        pd.keyboard.press('Escape'); wait_gone(pd, '#detail')
        check('데스크톱: pageerror 0 · 콘솔 에러 0 · 실패 요청 0', len(dbag['pageerror']) == 0 and len(dbag['console']) == 0 and len(dbag['reqfail']) == 0 and len(dbag['bad']) == 0, (dbag['pageerror'][:2], dbag['console'][:2], dbag['reqfail'][:2], dbag['bad'][:2]))
        dctx.close()
        browser.close()

    if httpd: httpd.shutdown()

    fails = [c for c in CHECKS if not c['ok']]
    print('\n==== SUMMARY: %d/%d passed ====' % (len(CHECKS) - len(fails), len(CHECKS)))
    for f in fails:
        print('FAILED:', f['name'], '—', f['detail'])
    with open(os.path.join(WS, 'tmp', 'lookbook_archive', 'verify_report.json'), 'w', encoding='utf-8') as fh:
        json.dump({'base': base, 'passed': len(CHECKS) - len(fails), 'total': len(CHECKS), 'checks': CHECKS}, fh, ensure_ascii=False, indent=1)
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
