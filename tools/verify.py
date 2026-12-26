#!/usr/bin/env python3
"""룩북ON — 로컬 서버 + Playwright 전 기능 검증 (모바일 390×844 · 데스크톱 1280×720).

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
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 lookbook-on-verify'})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read()
    except Exception as e:
        return 0, str(e).encode()

EXPECTED_IDS = ['l01', 'l02', 'l03', 'l04', 'l05', 'l06', 'l07', 'l08', 'l09', 'l10', 'l11',
                'l12', 'l13', 'l14', 'l15', 'l16', 'l17', 'l18', 'l19', 'l20', 'l21']

def grid_info(page):
    return page.evaluate('''() => {
      const cards = [...document.querySelectorAll('#masonry .card')];
      const cols = new Set(cards.map(c => Math.round(c.getBoundingClientRect().left)));
      const imgs = [...document.querySelectorAll('#masonry img')];
      return {
        n: cards.length,
        cols: cols.size,
        ids: cards.map(c => c.dataset.id),
        broken: imgs.filter(i => i.complete && i.naturalWidth === 0).length,
        unloaded: imgs.filter(i => !(i.complete && i.naturalWidth > 0)).length,
        count: (document.querySelector('#resultCount') || {}).textContent || '',
        overflow: document.documentElement.scrollWidth - window.innerWidth,
        forbidden: (document.body.innerText.match(/피클|pickle/ig) || []).length
      };
    }''')

def scroll_all(page):
    page.evaluate('''async () => {
      const step = Math.round(window.innerHeight * 0.8);
      for (let y = 0; y < document.body.scrollHeight; y += step) {
        window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120));
      }
      window.scrollTo(0, 0); await new Promise(r => setTimeout(r, 150));
    }''')
    try:
        page.wait_for_function("() => [...document.querySelectorAll('#masonry img')].every(i => i.complete && i.naturalWidth > 0)", timeout=8000)
    except Exception:
        pass
    page.wait_for_timeout(250)

def wait_show(page, sel):
    page.wait_for_selector(sel + '.show', timeout=4000)
    page.wait_for_timeout(320)

def wait_gone(page, sel):
    page.wait_for_selector(sel, state='hidden', timeout=4000)
    page.wait_for_timeout(150)

def attach(page, bag):
    page.on('pageerror', lambda e: bag['pageerror'].append(str(e)))
    page.on('console', lambda m: bag['console'].append(m.text) if m.type == 'error' else None)
    page.on('requestfailed', lambda r: bag['reqfail'].append(r.url + ' ' + str(r.failure)))
    page.on('response', lambda r: bag['bad'].append(f'{r.status} {r.url}') if r.status >= 400 else None)

def main():
    httpd = None
    if LIVE:
        base = LIVE if LIVE.endswith('/') else LIVE + '/'
    else:
        httpd, port = serve()
        base = f'http://127.0.0.1:{port}/'
    origin = urllib.parse.urlparse(base).scheme + '://' + urllib.parse.urlparse(base).netloc

    # ---------- 1. HTTP 200 checks for every asset ----------
    paths = ['', 'index.html', 'css/app.css', 'js/i18n.js', 'js/looks-data.js', 'js/app.js',
             'manifest.json', 'sw.js', 'og-cover.jpg',
             'icons/icon-16.png', 'icons/favicon-32.png', 'icons/favicon.png', 'icons/apple-touch-icon.png',
             'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-192-maskable.png', 'icons/icon-512-maskable.png']
    for lid in EXPECTED_IDS:
        paths.append(f'assets/looks/{lid}.webp')
        paths.append(f'assets/looks/t/{lid}.webp')
    bad = []
    sw_body = b''
    for p in paths:
        st, body = http_status(base + p)
        if st != 200:
            bad.append(f'{p} -> {st}')
        if p == 'sw.js':
            sw_body = body
    check('모든 에셋 HTTP 200 (화보 42장 + 앱 17종 = %d)' % len(paths), not bad, '; '.join(bad) or 'all 200')
    check('sw.js 서비스워커 제공 + 캐시 규칙 포함', b'lookbookon-shell' in sw_body and b'addAll' in sw_body, len(sw_body))

    with sync_playwright() as pw:
        browser = pw.chromium.launch()

        # ================= MOBILE 390×844 =================
        ctx = browser.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        try:
            ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=origin)
        except Exception as e:
            print('grant_permissions skipped:', e)
        mbag = {'pageerror': [], 'console': [], 'reqfail': [], 'bad': []}
        pm = ctx.new_page()
        attach(pm, mbag)
        pm.goto(base, wait_until='networkidle')
        pm.wait_for_timeout(900)
        scroll_all(pm)

        gi = grid_info(pm)
        check('모바일: 화보 카드 21장 렌더', gi['n'] == 21, gi['n'])
        check('모바일: 메이슨리 2열 배치', gi['cols'] == 2, gi['cols'])
        check('모바일: 이미지 깨짐 0 · 미로드 0', gi['broken'] == 0 and gi['unloaded'] == 0, gi)
        check('모바일: 가로 오버플로 0', gi['overflow'] <= 0, gi['overflow'])
        check('모바일: 결과 문구 21장의 화보', gi['count'].strip() == '21장의 화보', gi['count'])
        check('모바일: 금지어 0', gi['forbidden'] == 0, gi['forbidden'])
        check('모바일: PWA manifest/아이콘 링크', pm.evaluate("() => !!document.querySelector('link[rel=manifest]') && !!document.querySelector('link[rel=apple-touch-icon]')"))

        pm.evaluate("() => window.scrollTo(0,0)")
        pm.wait_for_timeout(350)
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_on_m.png'))
        print('shot lookbook_on_m.png')

        def ids():
            return pm.evaluate("() => [...document.querySelectorAll('#masonry .card')].map(c=>c.dataset.id)")
        def cnt():
            return pm.locator('#resultCount').inner_text().strip()

        # --- category filter ---
        pm.click('#catChips [data-cat="fashion"]')
        pm.wait_for_timeout(350)
        check('필터: 카테고리 패션 → 4장', ids() == ['l01', 'l02', 'l03', 'l04'] and cnt() == '4장의 화보', (ids(), cnt()))
        pm.click('#catChips [data-cat="hanbok"]'); pm.wait_for_timeout(250)
        pm.click('#seasonChips [data-season="winter"]'); pm.wait_for_timeout(350)
        check('필터: 한복 + 겨울 조합 → 2장', sorted(ids()) == ['l06', 'l08'], ids())
        pm.click('#resetBtn'); pm.wait_for_timeout(350)
        check('필터 초기화 → 21장', len(ids()) == 21 and pm.locator('#resetBtn').is_hidden(), len(ids()))
        # --- season filter (toggle) ---
        pm.click('#seasonChips [data-season="winter"]'); pm.wait_for_timeout(350)
        check('필터: 시즌 겨울 → 5장', sorted(ids()) == ['l01', 'l06', 'l08', 'l09', 'l14'] and cnt() == '5장의 화보', ids())
        pm.click('#seasonChips [data-season="winter"]'); pm.wait_for_timeout(350)
        check('시즌 칩 재클릭 → 해제(21장)', len(ids()) == 21, len(ids()))
        # --- color filter ---
        pm.click('#colorChips [data-color="navy"]'); pm.wait_for_timeout(350)
        check('필터: 컬러 네이비 → 3장', sorted(ids()) == ['l05', 'l08', 'l10'], ids())
        pm.click('#colorChips [data-color="navy"]'); pm.wait_for_timeout(300)
        # --- search ---
        pm.fill('#q', '파리'); pm.wait_for_timeout(400)
        check('검색 "파리" → 1장(l01)', ids() == ['l01'], ids())
        check('검색어 지우기 버튼 표시', pm.locator('#qClear').is_visible())
        pm.click('#qClear'); pm.wait_for_timeout(350)
        check('검색 지우기 → 21장', len(ids()) == 21 and pm.locator('#q').input_value() == '', len(ids()))
        pm.fill('#q', '한복'); pm.wait_for_timeout(400)
        check('검색 "한복" → 한복 화보 4장', len(ids()) == 4 and 'l05' in ids(), ids())
        pm.fill('#q', 'zzzz-nothing'); pm.wait_for_timeout(350)
        check('검색 결과 없음 → 빈 상태 표시', pm.locator('#empty').is_visible() and len(ids()) == 0)
        pm.click('#emptyReset'); pm.wait_for_timeout(350)
        # --- shuffle ---
        before = ids()
        pm.click('#shuffleBtn'); pm.wait_for_timeout(400)
        after = ids()
        check('셔플 → 21장 유지 · 같은 구성', sorted(after) == sorted(before) and len(after) == 21, (before[:3], after[:3]))
        # reset shuffle order (re-click 전체 resets order)
        pm.click('#catChips [data-cat="all"]')
        pm.wait_for_timeout(300)

        # --- detail modal ---
        pm.evaluate("() => window.scrollTo(0,0)")
        pm.wait_for_timeout(200)
        pm.locator('#masonry .card[data-id="l01"]').click()
        wait_show(pm, '#detail')
        d = pm.evaluate('''() => {
          const q = s => document.querySelector(s);
          return {
            title: q('#dTitle').textContent, cat: q('#dCat').textContent, season: q('#dSeason').textContent,
            ratio: q('#dRatio').textContent, pos: q('#dPos').textContent,
            pal: [...document.querySelectorAll('#dPalette .sw')].map(b => b.dataset.hex),
            tags: [...document.querySelectorAll('#dTags span')].map(s => s.textContent),
            sim: [...document.querySelectorAll('#simGrid .card')].map(c => c.dataset.id),
            simImgs: document.querySelectorAll('#simGrid img').length,
            down: q('#dDown').getAttribute('href'), downName: q('#dDown').getAttribute('download'),
            imgSrc: q('#dImg').getAttribute('src'), imgW: q('#dImg').naturalWidth,
            saveTxt: q('#dSave').textContent.trim()
          };
        }''')
        check('상세: 제목/카테고리/시즌/비율 표시', d['title'] == '파리 새벽, 아이보리 코트' and d['cat'] == '패션' and d['season'] == '겨울' and d['ratio'] == '3:4', d)
        check('상세: 고화질 원본 이미지 로드', d['imgSrc'].endswith('assets/looks/l01.webp') and d['imgW'] > 0, (d['imgSrc'], d['imgW']))
        check('상세: 컬러 팔레트 4색 HEX', len(d['pal']) == 4 and all(re.match(r'^#[0-9A-F]{6}$', h) for h in d['pal']), d['pal'])
        check('상세: 스타일 키워드 태그 ≥3', len(d['tags']) >= 3, d['tags'])
        check('상세: 비슷한 무드 화보 6장', len(d['sim']) == 6 and 'l01' not in d['sim'], d['sim'])
        check('상세: 위치 표시 1 / 21', d['pos'].strip() == '1 / 21', d['pos'])
        check('상세: 고화질 이미지 저장 링크', d['down'].endswith('assets/looks/l01.webp') and d['downName'].endswith('.webp'), (d['down'], d['downName']))

        # similar recompute check: similar to l01 (fashion/winter/ivory black beige) should include other fashion/ivory looks
        check('비슷한 무드: 같은 카테고리·색상 우선 추천', d['sim'][0] in ('l02', 'l03', 'l04'), d['sim'])

        # palette copy
        pm.click('#dPalette .sw')
        pm.wait_for_timeout(350)
        toast_txt = pm.locator('#toast').inner_text()
        clip = ''
        try:
            clip = pm.evaluate("() => navigator.clipboard.readText()")
        except Exception as e:
            clip = 'ERR ' + str(e)
        check('컬러 HEX 탭 → 복사 + 토스트', '복사됨' in toast_txt and clip == d['pal'][0], (toast_txt, clip))

        # zoom toggle
        pm.click('#dZoomBtn'); pm.wait_for_timeout(200)
        z1 = pm.evaluate("() => document.querySelector('#dZoom').classList.contains('zoomed')")
        pm.click('#dZoomBtn'); pm.wait_for_timeout(200)
        z2 = pm.evaluate("() => document.querySelector('#dZoom').classList.contains('zoomed')")
        check('확대 보기 토글', z1 is True and z2 is False, (z1, z2))

        # prev / next
        pm.click('#dNext'); pm.wait_for_timeout(450)
        t2 = pm.locator('#dTitle').inner_text()
        pos2 = pm.locator('#dPos').inner_text().strip()
        check('다음 화보(›) → l02', t2 == '모노크롬 수트의 정석' and pos2 == '2 / 21', (t2, pos2))
        pm.click('#dPrev'); pm.wait_for_timeout(450)
        check('이전 화보(‹) → l01', pm.locator('#dTitle').inner_text() == '파리 새벽, 아이보리 코트')

        # download
        try:
            with pm.expect_download(timeout=5000) as dl:
                pm.click('#dDown')
            fname = dl.value.suggested_filename
            check('고화질 이미지 저장 다운로드 이벤트', fname.startswith('lookbook-on-l01-') and fname.endswith('.webp'), fname)
        except Exception as e:
            check('고화질 이미지 저장 다운로드 이벤트', False, e)

        # save to new custom board
        pm.click('#dSave')
        wait_show(pm, '#boardSheet')
        n0 = pm.locator('#bsList .board-opt').count()
        pm.fill('#bsName', '겨울 코디')
        pm.click('#bsForm button[type="submit"]')
        pm.wait_for_timeout(400)
        n1 = pm.locator('#bsList .board-opt').count()
        on_new = pm.evaluate("() => [...document.querySelectorAll('#bsList .board-opt')].find(b => b.textContent.includes('겨울 코디')).classList.contains('on')")
        check('보드 시트: 새 보드 "겨울 코디" 생성 + 자동 저장', n0 == 1 and n1 == 2 and on_new, (n0, n1, on_new))
        save_txt = pm.locator('#dSave').inner_text()
        inb = pm.locator('#dInBoards').inner_text()
        check('상세: 저장 상태 반영 (버튼 + 저장된 보드 칩)', '보드에 저장됨' in save_txt and '겨울 코디' in inb, (save_txt, inb))
        # toggle default board on/off
        pm.click('#bsList .board-opt[data-board="default"]'); pm.wait_for_timeout(250)
        pm.click('#bsList .board-opt[data-board="default"]'); pm.wait_for_timeout(250)
        check('보드 시트: 기본 보드 토글 on/off', pm.evaluate("() => !document.querySelector('#bsList .board-opt[data-board=default]').classList.contains('on')"))
        # duplicate name guard
        pm.fill('#bsName', '겨울 코디'); pm.click('#bsForm button[type="submit"]'); pm.wait_for_timeout(300)
        dup_ok = pm.locator('#bsList .board-opt').count() == 2 and '이미' in pm.locator('#toast').inner_text()
        check('같은 이름 보드 중복 생성 차단', dup_ok, pm.locator('#toast').inner_text())
        pm.fill('#bsName', '')
        pm.click('#bsDone')
        wait_gone(pm, '#boardSheet')
        check('보드 시트 닫기', True)

        # hide toast + scroll detail for screenshot (photo bottom + title + palette + similar)
        pm.evaluate("() => document.querySelector('#toast').classList.remove('show')")
        pm.evaluate('''() => {
          const card = document.querySelector('.detail-card');
          const title = document.querySelector('#dTitle');
          card.scrollTop += title.getBoundingClientRect().top - 140;
        }''')
        pm.wait_for_timeout(600)
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_on_detail_m.png'))
        print('shot lookbook_on_detail_m.png')
        pm.click('#dClose')
        wait_gone(pm, '#detail')

        # --- pin from feed card (l05 → new board 한옥 감성) ---
        pm.evaluate("() => window.scrollTo(0,0)")
        pm.wait_for_timeout(200)
        pm.locator('#masonry .card[data-id="l05"] .pin').click()
        wait_show(pm, '#boardSheet')
        pm.fill('#bsName', '한옥 감성')
        pm.click('#bsForm button[type="submit"]'); pm.wait_for_timeout(400)
        pm.click('#bsDone'); wait_gone(pm, '#boardSheet')
        # --- add l08, l09 into 겨울 코디 via card pin ---
        for lid in ('l08', 'l09'):
            pm.locator('#masonry .card[data-id="' + lid + '"] .pin').click()
            wait_show(pm, '#boardSheet')
            pm.evaluate('''() => { const b=[...document.querySelectorAll('#bsList .board-opt')].find(x=>x.textContent.includes('겨울 코디')); b.click(); }''')
            pm.wait_for_timeout(300)
            pm.click('#bsDone'); wait_gone(pm, '#boardSheet')
        badge = pm.locator('#boardCount').inner_text().strip()
        check('피드 카드 📌 저장 → 내 보드 카운트 4', badge == '4', badge)
        # pin button saved state
        pin_on = pm.evaluate("() => document.querySelector('#masonry .card[data-id=\"l05\"] .pin').classList.contains('on')")
        check('저장된 카드 핀 상태 표시', pin_on is True)

        # --- boards view ---
        pm.click('#boardBtn')
        wait_show(pm, '#boardsView')
        bv = pm.evaluate('''() => ({
          tabs: [...document.querySelectorAll('#bvTabs .bv-tab')].map(t => t.textContent.trim()),
          active: (document.querySelector('#bvTabs .bv-tab.on') || {}).textContent || '',
          grid: [...document.querySelectorAll('#bvGrid .card')].map(c => c.dataset.id),
          title: document.querySelector('#bvTitle').textContent.trim(),
          empty: !document.querySelector('#bvEmpty').hidden
        })''')
        check('내 보드 뷰: 보드 탭 3개(기본·겨울 코디·한옥 감성)', len(bv['tabs']) == 3 and any('겨울 코디' in t for t in bv['tabs']) and any('한옥 감성' in t for t in bv['tabs']), bv['tabs'])
        check('내 보드 뷰: 핀 많은 보드 자동 선택 + 화보 3장', '겨울 코디' in bv['active'] and bv['grid'] == ['l01', 'l08', 'l09'], (bv['active'], bv['grid']))
        # wait images
        try:
            pm.wait_for_function("() => [...document.querySelectorAll('#bvGrid img')].every(i => i.complete && i.naturalWidth > 0)", timeout=5000)
        except Exception:
            pass
        pm.evaluate("() => document.querySelector('#toast').classList.remove('show')")
        pm.wait_for_timeout(600)
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_on_board_m.png'))
        print('shot lookbook_on_board_m.png')

        # unpin from board view
        pm.locator('#bvGrid .card[data-id="l08"] .pin.unpin').click()
        pm.wait_for_timeout(450)
        g_after = pm.evaluate("() => [...document.querySelectorAll('#bvGrid .card')].map(c => c.dataset.id)")
        check('내 보드: 핀 삭제(✕) → l08 제거', g_after == ['l01', 'l09'], g_after)
        # switch tab to 한옥 감성
        pm.evaluate('''() => { const t=[...document.querySelectorAll('#bvTabs .bv-tab')].find(x=>x.textContent.includes('한옥 감성')); t.click(); }''')
        pm.wait_for_timeout(500)
        g2 = pm.evaluate("() => [...document.querySelectorAll('#bvGrid .card')].map(c => c.dataset.id)")
        del_visible = pm.locator('#bvDel').is_visible()
        check('내 보드: 보드 탭 전환 → 한옥 감성 l05 · 삭제 버튼 표시', g2 == ['l05'] and del_visible, (g2, del_visible))
        # delete board 한옥 감성
        pm.click('#bvDel'); pm.wait_for_timeout(450)
        tabs_after = pm.evaluate("() => [...document.querySelectorAll('#bvTabs .bv-tab')].map(t => t.textContent.trim())")
        check('내 보드: 커스텀 보드 삭제 → 탭 2개', len(tabs_after) == 2 and not any('한옥 감성' in t for t in tabs_after), tabs_after)
        # default board tab → delete button hidden
        pm.evaluate('''() => { const t=[...document.querySelectorAll('#bvTabs .bv-tab')].find(x=>x.dataset.board==='default'); t.click(); }''')
        pm.wait_for_timeout(350)
        check('기본 보드: 삭제 버튼 숨김 · 빈 상태 문구', pm.locator('#bvDel').is_hidden() and pm.locator('#bvEmpty').is_visible())
        pm.click('#boardsView .ov-x.sm')
        wait_gone(pm, '#boardsView')

        # --- persistence after reload ---
        pm.reload(wait_until='networkidle'); pm.wait_for_timeout(800)
        badge2 = pm.locator('#boardCount').inner_text().strip()
        ls = pm.evaluate("() => JSON.parse(localStorage.getItem('lookbookon.boards.v1') || 'null')")
        names = [(b.get('name') or 'default', b['items']) for b in (ls or [])]
        check('새로고침 후 내 보드 유지 (localStorage)', badge2 == '2' and any(n == '겨울 코디' and it == ['l01', 'l09'] for n, it in names), (badge2, names))
        pm.locator('#masonry .card[data-id="l01"] .pin').click()
        wait_show(pm, '#boardSheet')
        sheet_saved = pm.evaluate("() => [...document.querySelectorAll('#bsList .board-opt.on')].map(b=>b.textContent)")
        check('새로고침 후 카드 핀 상태 복원', len(sheet_saved) == 1 and '겨울 코디' in sheet_saved[0], sheet_saved)
        pm.click('#bsDone'); wait_gone(pm, '#boardSheet')

        # --- slideshow ---
        pm.click('#ssBtn'); pm.wait_for_timeout(700)
        ss1 = pm.evaluate('''() => ({
          hidden: document.querySelector('#slideshow').hidden,
          count: document.querySelector('#ssCount').textContent, title: document.querySelector('#ssTitle').textContent,
          cap: document.querySelector('#ssCap').textContent,
          imgW: document.querySelector('#ssA').naturalWidth || document.querySelector('#ssB').naturalWidth
        })''')
        check('슬라이드쇼 시작: 1 / 21 · 이미지·캡션 표시', (not ss1['hidden']) and ss1['count'] == '1 / 21' and ss1['imgW'] > 0 and len(ss1['cap']) > 10, ss1)
        pm.wait_for_timeout(4900)
        c2 = pm.locator('#ssCount').inner_text()
        check('슬라이드쇼 자동 진행 (4.5초) → 2 / 21', c2.strip() == '2 / 21', c2)
        pm.click('#ssPause'); pm.wait_for_timeout(300)
        paused_cls = pm.evaluate("() => document.querySelector('#slideshow').classList.contains('ss-paused')")
        pm.wait_for_timeout(1500)
        c3 = pm.locator('#ssCount').inner_text()
        check('슬라이드쇼 일시정지 → 카운터 정지', paused_cls and c3.strip() == '2 / 21', (paused_cls, c3))
        pm.click('#ssPause'); pm.wait_for_timeout(300)
        check('슬라이드쇼 재생 재개', not pm.evaluate("() => document.querySelector('#slideshow').classList.contains('ss-paused')"))
        pm.click('#ssClose'); pm.wait_for_timeout(300)
        check('슬라이드쇼 닫기', pm.evaluate("() => document.querySelector('#slideshow').hidden"))

        # --- i18n EN / JA ---
        pm.click('.lang button[data-lang="en"]'); pm.wait_for_timeout(500)
        en = pm.evaluate('''() => ({
          lang: document.documentElement.lang, count: document.querySelector('#resultCount').textContent,
          chips: [...document.querySelectorAll('#catChips .chip')].map(c=>c.textContent),
          tagline: document.querySelector('.tagline').textContent, title: document.title,
          ph: document.querySelector('#q').placeholder
        })''')
        check('EN 전환: 언어·문구·카운트', en['lang'] == 'en' and en['count'] == '21 editorials' and 'Fashion' in en['chips'] and 'One-of-a-kind' in en['tagline'], en)
        pm.locator('#masonry .card[data-id="l01"]').click(); wait_show(pm, '#detail')
        en_d = pm.locator('#dTitle').inner_text()
        en_cap = pm.locator('#dCap').inner_text()
        check('EN 전환: 상세 제목·캡션 영어', en_d == 'Ivory Coat at Dawn, Paris' and 'cobblestones' in en_cap, (en_d, en_cap[:60]))
        pm.click('#dClose'); wait_gone(pm, '#detail')

        pm.click('.lang button[data-lang="ja"]'); pm.wait_for_timeout(500)
        ja = pm.evaluate('''() => ({
          lang: document.documentElement.lang, count: document.querySelector('#resultCount').textContent,
          chips: [...document.querySelectorAll('#catChips .chip')].map(c=>c.textContent),
          tagline: document.querySelector('.tagline').textContent, title: document.title
        })''')
        check('JA 전환: 언어·문구·카운트', ja['lang'] == 'ja' and ja['count'] == '21枚の写真' and 'ファッション' in ja['chips'], ja)
        pm.locator('#masonry .card[data-id="l01"]').click(); wait_show(pm, '#detail')
        ja_d = pm.locator('#dTitle').inner_text()
        check('JA 전환: 상세 제목 일본어', ja_d == 'パリの夜明け、アイボリーコート', ja_d)
        pm.click('#dClose'); wait_gone(pm, '#detail')
        pm.click('.lang button[data-lang="ko"]'); pm.wait_for_timeout(450)
        check('KO 복귀', pm.locator('#resultCount').inner_text().strip() == '21장의 화보' and pm.evaluate("() => document.documentElement.lang") == 'ko')

        # --- theme toggle ---
        bg0 = pm.evaluate("() => getComputedStyle(document.body).backgroundColor")
        pm.click('#themeBtn'); pm.wait_for_timeout(400)
        th = pm.evaluate('''() => ({theme: document.documentElement.getAttribute('data-theme'),
          bg: getComputedStyle(document.body).backgroundColor,
          meta: document.querySelector('meta[name=theme-color]').content,
          ls: JSON.parse(localStorage.getItem('lookbookon.theme') || 'null')})''')
        check('다크 모드 전환 + 테마컬러', th['theme'] == 'dark' and th['bg'] == 'rgb(18, 17, 16)' and th['ls'] == 'dark', th)
        pm.screenshot(path=os.path.join(SHOTS, '_extra_dark_m.png'))
        pm.click('#themeBtn'); pm.wait_for_timeout(400)
        bg1 = pm.evaluate("() => getComputedStyle(document.body).backgroundColor")
        check('라이트 모드 복귀', pm.evaluate("() => document.documentElement.getAttribute('data-theme')") == 'light' and bg1 == 'rgb(247, 244, 238)', (bg0, bg1))

        # final forbidden check
        forb = pm.evaluate("() => (document.body.innerText.match(/피클|pickle/ig) || []).length")
        check('모바일: 최종 금지어 0', forb == 0, forb)

        # error collectors (mobile)
        check('모바일: pageerror 0', len(mbag['pageerror']) == 0, mbag['pageerror'][:3])
        check('모바일: 콘솔 에러 0', len(mbag['console']) == 0, mbag['console'][:3])
        check('모바일: 4xx/5xx 응답 0', len(mbag['bad']) == 0, mbag['bad'][:3])
        check('모바일: 요청 실패 0', len(mbag['reqfail']) == 0, mbag['reqfail'][:3])
        ctx.close()

        # ================= DESKTOP 1280×720 =================
        dbag = {'pageerror': [], 'console': [], 'reqfail': [], 'bad': []}
        dctx = browser.new_context(viewport={'width': 1280, 'height': 720}, device_scale_factor=1)
        pd = dctx.new_page()
        attach(pd, dbag)
        pd.goto(base, wait_until='networkidle')
        pd.wait_for_timeout(900)
        scroll_all(pd)
        gd = grid_info(pd)
        check('데스크톱: 카드 21장 · 4열 메이슨리', gd['n'] == 21 and gd['cols'] == 4, (gd['n'], gd['cols']))
        check('데스크톱: 이미지 깨짐 0 · 가로 오버플로 0', gd['broken'] == 0 and gd['unloaded'] == 0 and gd['overflow'] <= 0, gd)
        pd.evaluate("() => window.scrollTo(0,0)")
        pd.wait_for_timeout(450)
        pd.screenshot(path=os.path.join(SHOTS, 'lookbook_on_d.png'))
        print('shot lookbook_on_d.png')

        # hover reveals info + pin
        pd.hover('#masonry .card[data-id="l01"]')
        pd.wait_for_timeout(450)
        hov = pd.evaluate('''() => {
          const c = document.querySelector('#masonry .card[data-id="l01"]');
          return { info: getComputedStyle(c.querySelector('.c-info')).opacity, grad: getComputedStyle(c.querySelector('.ov-grad')).opacity,
                   pin: getComputedStyle(c.querySelector('.pin')).opacity, title: c.querySelector('.c-info h3').textContent };
        }''')
        check('데스크톱: 카드 호버 → 제목·저장 버튼 노출', hov['info'] == '1' and hov['pin'] == '1' and hov['title'] == '파리 새벽, 아이보리 코트', hov)

        # detail 2-column layout
        pd.locator('#masonry .card[data-id="l03"]').click(); wait_show(pd, '#detail')
        lay = pd.evaluate('''() => {
          const m = document.querySelector('.d-media').getBoundingClientRect();
          const i = document.querySelector('.d-info').getBoundingClientRect();
          return { mw: Math.round(m.width), mh: Math.round(m.height), ix: Math.round(i.left), ir: Math.round(i.right),
                   my: Math.round(m.top), iy: Math.round(i.top), iw: Math.round(i.width),
                   sim: document.querySelectorAll('#simGrid .card').length,
                   simImgsOk: [...document.querySelectorAll('#simGrid img')].every(im => im.complete && im.naturalWidth > 0) };
        }''')
        check('데스크톱: 상세 모달 2단(좌 이미지 · 우 정보) + 비슷한 화보 6장', lay['ix'] >= lay['mw'] - 2 and lay['iw'] > 300 and lay['sim'] == 6, lay)
        pd.wait_for_timeout(400)
        pd.screenshot(path=os.path.join(SHOTS, '_extra_detail_d.png'))
        pd.keyboard.press('Escape'); wait_gone(pd, '#detail')
        check('데스크톱: ESC로 상세 닫기', True)

        # desktop slideshow quick check
        pd.click('#ssBtn'); pd.wait_for_timeout(600)
        check('데스크톱: 슬라이드쇼 열림', not pd.evaluate("() => document.querySelector('#slideshow').hidden"))
        pd.screenshot(path=os.path.join(SHOTS, '_extra_slideshow_d.png'))
        pd.keyboard.press('Escape'); pd.wait_for_timeout(300)
        check('데스크톱: ESC로 슬라이드쇼 닫기', pd.evaluate("() => document.querySelector('#slideshow').hidden"))

        check('데스크톱: pageerror 0', len(dbag['pageerror']) == 0, dbag['pageerror'][:3])
        check('데스크톱: 콘솔 에러 0', len(dbag['console']) == 0, dbag['console'][:3])
        check('데스크톱: 4xx/5xx 응답 0', len(dbag['bad']) == 0, dbag['bad'][:3])
        dctx.close()
        browser.close()

    if httpd:
        httpd.shutdown()

    # forbidden words in source tree
    hits = []
    for dirpath, _, files in os.walk(ROOT):
        if '.git' in dirpath:
            continue
        for fn in files:
            if fn.endswith(('.html', '.js', '.css', '.json', '.md', '.webmanifest')):
                p = os.path.join(dirpath, fn)
                try:
                    txt = open(p, encoding='utf-8', errors='ignore').read()
                except Exception:
                    continue
                if re.search(r'피클|pickle', txt, re.I) and 'tools/' not in p.replace('\\', '/'):
                    hits.append(os.path.relpath(p, ROOT))
    check('소스 전체 금지어 0 (피클/pickle)', not hits, hits)

    passed = sum(1 for c in CHECKS if c['ok'])
    failed = [c for c in CHECKS if not c['ok']]
    print('\n==== %d passed / %d failed ====' % (passed, len(failed)))
    for c in failed:
        print('  FAIL:', c['name'], '—', c['detail'])
    with open(os.path.join(HERE, 'verify_report.json'), 'w', encoding='utf-8') as f:
        json.dump({'passed': passed, 'failed': len(failed), 'checks': CHECKS}, f, ensure_ascii=False, indent=1)
    sys.exit(1 if failed else 0)

if __name__ == '__main__':
    main()
