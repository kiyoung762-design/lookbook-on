#!/usr/bin/env python3
"""룩북ON v3 — 로컬 서버 + Playwright 전 기능 검증 (모바일 390×844 · 데스크톱 1280×720).

검증 범위:
  · 4대 분류 탭(전체 · AI 오리지널 · 인물·패션 화보 · 세계 명화) + 보조 필터(카테고리·무드·시즌·컬러)
  · 세 분류 각각의 카드/상세 출처 표기와 외부 링크(href · utm_source=lookbook_on · rel="noopener noreferrer")
  · Unsplash 1,583장 무한 스크롤 · 브랜드명 0건 · 유료(plus) 0건 · 이미지 핫링크(images.unsplash.com) 실제 로드
  · 팔레트 HEX 원클릭 복사 · 내 보드 저장 · 슬라이드쇼 · KO/EN/JA · 다크/라이트 · PWA(sw v3)
  · 모바일/데스크톱 콘솔·페이지 에러 0 · 가로 오버플로 0 · 저장소 전체 API 키 문자열 0건

사용법:
  LD_LIBRARY_PATH=$PWD/.sysroot/root/usr/lib/x86_64-linux-gnu UNSPLASH_ACCESS_KEY="$UNSPLASH_ACCESS_KEY" python3 lookbook-on/tools/verify.py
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
REPORT_DIR = os.path.join(WS, 'tmp', 'lookbook_v3')
os.makedirs(REPORT_DIR, exist_ok=True)
LIVE = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].startswith('http') else None
UTM = 'utm_source=lookbook_on&utm_medium=referral'

sys.path.insert(0, os.path.join(ROOT, 'scripts'))
try:
    import fetch_unsplash as FU
except Exception as e:  # pragma: no cover
    FU = None
    print('fetch_unsplash import skipped:', e)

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

def fmt_kr(n):
    return format(int(n), ',')

# ---------- 저장소 전체 API 키 문자열 0건 검사 ----------
def repo_key_leak_check():
    key = (os.environ.get('UNSPLASH_ACCESS_KEY') or '').strip()
    exact_hits = 0
    pat_hits = []
    pat = re.compile(r'Client-ID\s+[A-Za-z0-9_\-]{16,}')
    scanned = 0
    skip_dirs = {'.git', 'node_modules', '__pycache__', 'assets', 'icons'}
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d not in skip_dirs]
        for fn in fns:
            p = os.path.join(dp, fn)
            try:
                if os.path.getsize(p) > 3_000_000:
                    continue
                with open(p, 'rb') as fh:
                    raw = fh.read()
                if b'\x00' in raw[:2000]:
                    continue
                txt = raw.decode('utf-8', 'ignore')
            except Exception:
                continue
            scanned += 1
            if key and key in txt:
                exact_hits += 1
                pat_hits.append(os.path.relpath(p, ROOT) + ' (exact key)')
            m = pat.search(txt)
            if m:
                # 스크립트의 헤더 조립 코드("Client-ID " + key)는 공백/따옴표로 끝나므로 매치되지 않는다
                pat_hits.append(os.path.relpath(p, ROOT) + ' (Client-ID literal)')
    has_env = bool(key)
    return exact_hits, pat_hits, scanned, has_env

# ---------- 데이터 무결성 (HTTP로 받은 샤드) ----------
def load_unsplash_from_base(base):
    st, body = http_status(base + 'data/unsplash_meta.json')
    if st != 200:
        return None, [], 'meta HTTP %s' % st
    meta = json.loads(body.decode('utf-8'))
    items = []
    for sh in meta.get('shards', []):
        st2, b2 = http_status(base + sh['file'])
        if st2 != 200:
            return meta, items, 'shard HTTP %s %s' % (st2, sh['file'])
        items += json.loads(b2.decode('utf-8')).get('items', [])
    return meta, items, ''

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

def wait_img_settle(page, timeout=15000):
    try:
        page.wait_for_function("() => [...document.querySelectorAll('#masonry .card:not(.dead) img')].every(i => i.complete && i.naturalWidth > 0)", timeout=timeout)
    except Exception:
        pass

def feed_info(page):
    return page.evaluate('''() => {
      const cards = [...document.querySelectorAll('#masonry .card')];
      const live = cards.filter(c => c.style.display !== 'none');
      const cols = new Set(live.map(c => Math.round(c.getBoundingClientRect().left)));
      const imgs = [...document.querySelectorAll('#masonry img')];
      return {
        n: live.length, totalCards: cards.length, cols: cols.size,
        ids: live.slice(0, 6).map(c => c.dataset.id),
        allIds: live.map(c => c.dataset.id),
        broken: imgs.filter(i => i.complete && i.naturalWidth === 0).length,
        unloaded: imgs.filter(i => !(i.complete && i.naturalWidth > 0)).length,
        count: (document.querySelector('#resultCount') || {}).textContent || '',
        modes: [...document.querySelectorAll('.mode i')].map(x => x.textContent),
        modeTabs: [...document.querySelectorAll('.mode')].map(x => x.dataset.tab),
        overflow: document.documentElement.scrollWidth - window.innerWidth,
        forbidden: (document.body.innerText.match(/피클|pickle/ig) || []).length,
        more: document.querySelector('#moreWrap') ? !document.querySelector('#moreWrap').hidden : false,
        moreLeft: (document.querySelector('#moreLeft') || {}).textContent || '',
        strip: document.querySelector('#archStrip') ? !document.querySelector('#archStrip').hidden : false,
        stripTxt: (document.querySelector('#archSrcs') || {}).innerText || '',
        usStrip: document.querySelector('#usStrip') ? !document.querySelector('#usStrip').hidden : false,
        usStripTxt: (document.querySelector('#usSrcs') || {}).innerText || ''
      };
    }''')


def main():
    httpd = None
    if LIVE:
        base = LIVE if LIVE.endswith('/') else LIVE + '/'
    else:
        httpd, port = serve()
        base = f'http://127.0.0.1:{port}/'
    origin = urllib.parse.urlparse(base).scheme + '://' + urllib.parse.urlparse(base).netloc
    print('BASE', base, flush=True)

    # ---------- 0. 저장소 API 키 노출 0건 ----------
    exact_hits, pat_hits, scanned, has_env = repo_key_leak_check()
    check('저장소 전체 API 키 문자열 0건 (키 값 일치 0 · Client-ID 리터럴 0 · %d개 파일 스캔%s)' % (scanned, '' if has_env else ' · 키 환경변수 미주입으로 패턴만 검사'),
          exact_hits == 0 and len(pat_hits) == 0, pat_hits[:5] or ('exact=0' if has_env else 'pattern=0'))
    fetch_src = open(os.path.join(ROOT, 'scripts', 'fetch_unsplash.py'), encoding='utf-8').read()
    check('수집 스크립트는 환경변수 UNSPLASH_ACCESS_KEY 로만 키를 읽는다', 'os.environ.get("UNSPLASH_ACCESS_KEY")' in fetch_src and 'Client-ID " + key' in fetch_src, '')

    # ---------- 1. Unsplash 데이터(HTTP) 무결성 ----------
    meta, us_items, err = load_unsplash_from_base(base)
    check('Unsplash 인덱스·샤드 HTTP 200 로드', meta is not None and not err, err or len(us_items))
    US_TOTAL = len(us_items)
    AI_TOTAL = 104
    ARCH_TOTAL = 16671
    ALL_TOTAL = AI_TOTAL + US_TOTAL + ARCH_TOTAL
    if meta:
        check('Unsplash 메타: 1,200장 이상 · 중복 ID 0 · 5개 카테고리 모두 존재 · 샤드 합계 일치',
              US_TOTAL >= 1200 and len({i['id'] for i in us_items}) == US_TOTAL and meta.get('total') == US_TOTAL
              and all(meta.get('cats', {}).get(c, 0) > 0 for c in ['fashion', 'street', 'portrait', 'beauty', 'mood']),
              (US_TOTAL, meta.get('total'), meta.get('cats')))
        req = ['id', 'source', 'cat', 'title', 'thumb', 'full', 'w', 'h', 'color', 'author', 'author_url', 'page_url', 'source_url', 'likes']
        miss = [i.get('id') for i in us_items if any(k not in i for k in req)]
        check('Unsplash 항목 필수 필드 완비 (id·cat·title·thumb·full·w·h·color·author·author_url·page_url·source_url·likes)', not miss, miss[:3])
        bad_cdn = [i['id'] for i in us_items if not str(i.get('thumb', '')).startswith('https://images.unsplash.com/') or not str(i.get('full', '')).startswith('https://images.unsplash.com/')]
        check('Unsplash 이미지 전량 공식 CDN 핫링크 (images.unsplash.com · 저장소 복사 0)', not bad_cdn, bad_cdn[:3])
        bad_utm = [i['id'] for i in us_items if not str(i.get('author_url', '')).startswith('https://unsplash.com/@') or UTM not in i.get('author_url', '')
                   or UTM not in i.get('page_url', '') or i.get('source_url') != 'https://unsplash.com/?' + UTM]
        check('Unsplash 출처 URL 전량 utm_source=lookbook_on&utm_medium=referral 포함', not bad_utm, bad_utm[:3])
        plus_n = sum(1 for i in us_items if 'plus.unsplash.com' in json.dumps(i))
        check('유료(plus) 사진 0건', plus_n == 0, plus_n)
        if FU:
            brand_hits = [(i.get('title', '')[:60], FU.item_brand_hit(i)) for i in us_items if FU.item_brand_hit(i)]
            check('명품 브랜드명 포함 항목 0건 (브랜드 제외 필터)', not brand_hits, brand_hits[:5])
        else:
            check('명품 브랜드명 포함 항목 0건 (브랜드 제외 필터)', False, 'fetch_unsplash 모듈 없음')
        styles = {s: sum(1 for i in us_items if s in (i.get('styles') or [])) for s in ['minimal', 'outer', 'resort']}
        check('실전 무드 태그(minimal·outer·resort) 데이터 존재', all(v > 0 for v in styles.values()), styles)

    # ---------- 2. HTTP 200 checks ----------
    paths = ['', 'index.html', 'css/app.css', 'js/i18n.js', 'js/looks-data.js', 'js/archive.js', 'js/unsplash.js', 'js/app.js',
             'manifest.json', 'sw.js', 'og-cover.jpg',
             'data/archive/manifest.json', 'data/archive/cma.json', 'data/archive/met.json',
             'data/unsplash_meta.json', 'scripts/fetch_unsplash.py',
             'icons/favicon-32.png', 'icons/favicon.png', 'icons/apple-touch-icon.png',
             'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-192-maskable.png', 'icons/icon-512-maskable.png']
    if meta:
        paths += [s['file'] for s in meta.get('shards', [])]
    for lid in ['l%02d' % i for i in range(1, 105)]:
        paths.append(f'assets/looks/{lid}.webp')
        paths.append(f'assets/looks/t/{lid}.webp')
    bad = []; sw_body = b''
    for p in paths:
        st, body = http_status(base + p)
        if st != 200: bad.append(f'{p} -> {st}')
        if p == 'sw.js': sw_body = body
    check('모든 에셋 HTTP 200 (AI 104장 원본+썸네일 208 + Unsplash 샤드 %d + 앱/데이터 = %d)' % (len(meta.get('shards', [])) if meta else 0, len(paths)), not bad, '; '.join(bad) or 'all 200')
    check('sw.js v3 캐시(lookbookon-shell-v3, 104장 루프, Unsplash JSON 네트워크 우선)',
          b'lookbookon-shell-v3' in sw_body and b'<= 104' in sw_body and b'unsplash' in sw_body, len(sw_body))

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
        pm.wait_for_function("() => window.LB_ARCHIVE && window.LB_ARCHIVE.loaded === true && window.LB_UNSPLASH && window.LB_UNSPLASH.loaded === true", timeout=40000)
        pm.wait_for_timeout(700)
        wait_img_settle(pm)

        gi = feed_info(pm)
        check('모바일: 4대 분류 카운터 (전체 %s = AI 104 + 화보 %s + 명화 16,671)' % (fmt_kr(ALL_TOTAL), fmt_kr(US_TOTAL)),
              gi['modes'] == [fmt_kr(ALL_TOTAL), '104', fmt_kr(US_TOTAL), '16,671'] and gi['modeTabs'] == ['all', 'ai', 'unsplash', 'archive'], gi['modes'])
        tabs_txt = pm.evaluate("() => [...document.querySelectorAll('.mode .m-tx')].map(x => x.textContent)")
        check('모바일: 탭 이름 — 전체 · AI 오리지널 · 인물·패션 화보 · 세계 명화', tabs_txt == ['전체', 'AI 오리지널', '인물·패션 화보', '세계 명화'], tabs_txt)
        check('모바일: 첫 화면이 AI 오리지널부터 시작 (전체 탭 · 24장)', gi['ids'][0] == 'l01' and gi['n'] == 24, (gi['ids'], gi['n']))
        check('모바일: 메이슨리 2열', gi['cols'] == 2, gi['cols'])
        check('모바일: 첫 화면 이미지 깨짐 0 · 미로드 0', gi['broken'] == 0 and gi['unloaded'] == 0, (gi['broken'], gi['unloaded']))
        check('모바일: 가로 오버플로 0', gi['overflow'] <= 0, gi['overflow'])
        check('모바일: 금지어(피클) 0', gi['forbidden'] == 0, gi['forbidden'])
        check('모바일: 결과 문구 %s점의 화보' % fmt_kr(ALL_TOTAL), gi['count'].strip() == fmt_kr(ALL_TOTAL) + '점의 화보', gi['count'])
        check('모바일: v1 내 보드(l01,l05) 마이그레이션 유지 (배지 2)', pm.locator('#boardCount').inner_text().strip() == '2', pm.locator('#boardCount').inner_text())
        # AI 오리지널 카드 출처 캡션 줄
        ai_cred_first = pm.evaluate("() => [...document.querySelectorAll('#masonry .card .cred-ai .cr-ai')].map(x => x.textContent)")
        check('전체 탭 첫 카드들(AI 오리지널) 카드 하단 출처 캡션 표기', len(ai_cred_first) == 24 and all(x in ('✨ AI Original · 룩북ON', '✦ Gemini AI Original') for x in ai_cred_first), ai_cred_first[:3])
        check('모바일: 보조 필터 칩(실전 분류) — 미니멀 · 아우터·겨울 · 리조트·여름',
              pm.evaluate("() => [...document.querySelectorAll('#styleChips .chip')].map(x => x.textContent)") == ['미니멀', '아우터·겨울', '리조트·여름'],
              pm.evaluate("() => [...document.querySelectorAll('#styleChips .chip')].map(x => x.textContent)"))

        # ---- 전체 탭 스크롤: AI 다음 인물·패션 화보(Unsplash)로 자연스럽게 이어지는지 ----
        for _i in range(6):
            pm.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pm.wait_for_timeout(700)
        gi2 = feed_info(pm)
        has_us = any(i.startswith('us-') for i in gi2['allIds'])
        check('전체 탭: 스크롤 시 카드 증가 + AI 뒤로 인물·패션 화보(Unsplash) 카드 등장', gi2['n'] > gi['n'] and has_us, (gi['n'], gi2['n'], gi2['allIds'][-3:]))
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(500)

        # ---- AI 오리지널 탭 ----
        pm.click('.mode[data-tab="ai"]'); pm.wait_for_timeout(600)
        for _ in range(9):
            pm.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pm.wait_for_timeout(420)
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(300)
        wait_img_settle(pm)
        try: pm.wait_for_function("() => document.querySelectorAll('#masonry .card').length === 104", timeout=8000)
        except Exception: pass
        ai = feed_info(pm)
        check('AI 탭: 104장 모두 렌더 · 결과 문구 104장의 AI 오리지널', ai['n'] == 104 and ai['count'].strip() == '104장의 AI 오리지널', (ai['n'], ai['count']))
        check('AI 탭: 이미지 깨짐 0', ai['broken'] == 0, ai['broken'])
        ai_ids = ai['allIds']
        CHAR_IDS = ['l%02d' % i for i in range(22, 32)] + ['l%02d' % i for i in range(42, 82)]
        FASHION_NEW = ['l%02d' % i for i in range(82, 105)]
        NEW_LOOK_IDS = ['l%02d' % i for i in range(32, 42)]
        check('AI 탭: 자체 신작 20장(l22~l41) + 기영님 제공 63장(l42~l104) 포함', all(x in ai_ids for x in CHAR_IDS + NEW_LOOK_IDS + FASHION_NEW), [x for x in CHAR_IDS + NEW_LOOK_IDS + FASHION_NEW if x not in ai_ids])
        ai_cred = pm.evaluate("""() => {
          const cards = [...document.querySelectorAll('#masonry .card')];
          const rows = cards.map(c => ({ id: c.dataset.id, cred: (c.querySelector('.cred') || {}).textContent || '' }));
          return { self: rows.filter(r => r.cred.includes('AI Original · 룩북ON')).length,
                   gem: rows.filter(r => r.cred.includes('Gemini AI Original')).length,
                   gemIds: rows.filter(r => r.cred.includes('Gemini')).slice(0, 3).map(r => r.id) };
        }""")
        check('AI 오리지널 카드 출처: 자체 41장 = ✨ AI Original · 룩북ON / 제미나이 63장 = ✦ Gemini AI Original',
              ai_cred['self'] == 41 and ai_cred['gem'] == 63, ai_cred)
        # 캐릭터·일러스트 필터
        pm.click('#catChips [data-cat="character"]'); pm.wait_for_timeout(700)
        for _i in range(5):
            pm.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pm.wait_for_timeout(500)
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(300)
        wait_img_settle(pm)
        ch = feed_info(pm)
        check('AI 탭: 캐릭터·일러스트 필터 → 50장(l22~l31 + l42~l81)', ch['n'] == 50 and sorted(ch['allIds']) == CHAR_IDS and ch['count'].strip() == '50점 찾음', (ch['n'], ch['count']))
        check('AI 탭: 캐릭터 이미지 깨짐 0 · 미로드 0', ch['broken'] == 0 and ch['unloaded'] == 0, (ch['broken'], ch['unloaded']))
        pm.evaluate("() => { const c = document.querySelector('#masonry .card[data-id=\\\"l42\\\"]'); if (c) window.scrollTo(0, Math.max(0, c.getBoundingClientRect().top + window.scrollY - 470)); }")
        pm.wait_for_timeout(600); wait_img_settle(pm)
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_v3_ai_chars_m.png'))
        print('shot lookbook_v3_ai_chars_m.png')
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(300)
        # AI 상세 (자체 제작 l25)
        pm.click('#masonry .card[data-id="l25"]'); wait_show(pm, '#detail')
        dm = pm.evaluate("""() => ({ t: document.querySelector('#dTitle').textContent, aiExtra: !document.querySelector('#dAiExtra').hidden,
            arch: !document.querySelector('#dArch').hidden, us: !document.querySelector('#dUnsplash').hidden,
            aiCred: document.querySelector('#dAiCredit').innerText.replace(/\\s+/g,' ').trim(), aiCredHidden: document.querySelector('#dAiCredit').hidden,
            pal: document.querySelectorAll('#dPalette .sw').length, tags: document.querySelectorAll('#dTags span').length,
            sim: document.querySelectorAll('#simGrid .card').length, down: document.querySelector('#dDownTx').textContent,
            pageHidden: document.querySelector('#dPage').hidden })""")
        check('AI 상세(l25): 출처 ✨ AI Original · 룩북ON 표기 · 팔레트 4색 · 태그 · 비슷한 무드 6',
              (not dm['aiCredHidden']) and dm['aiCred'].startswith('✨ AI Original · 룩북ON') and dm['aiExtra'] and not dm['arch'] and not dm['us'] and dm['pal'] == 4 and dm['tags'] >= 3 and dm['sim'] == 6 and dm['pageHidden'], dm)
        # 팔레트 HEX 원클릭 복사
        first_hex = pm.evaluate("() => document.querySelector('#dPalette .sw').dataset.hex")
        pm.click('#dPalette .sw'); pm.wait_for_timeout(250)
        toast_txt = pm.evaluate("() => document.querySelector('#toast').textContent")
        check('팔레트 HEX 원클릭 복사 — 토스트 안내', first_hex in toast_txt and '복사됨' in toast_txt, (first_hex, toast_txt))
        pm.keyboard.press('Escape'); wait_gone(pm, '#detail')
        # Gemini 제공분(l42) 상세 — ✦ Gemini AI Original 표기
        pm.click('#masonry .card[data-id="l42"]'); wait_show(pm, '#detail')
        dm2 = pm.evaluate("""() => ({ cred: document.querySelector('#dAiCredit').innerText.replace(/\\s+/g,' ').trim(), cls: document.querySelector('#dAiCredit').className })""")
        check('AI 상세(l42): 제미나이 제공분 ✦ Gemini AI Original 투명 표기', dm2['cred'].startswith('✦ Gemini AI Original') and 'is-gem' in dm2['cls'], dm2)
        pm.keyboard.press('Escape'); wait_gone(pm, '#detail')
        pm.click('#resetBtn'); pm.wait_for_timeout(400)

        # ---- 인물·패션 화보 탭 (Unsplash) ----
        pm.click('.mode[data-tab="unsplash"]'); pm.wait_for_timeout(900)
        pm.wait_for_function("() => window.LB_UNSPLASH.loaded === true && document.querySelectorAll('#masonry .card').length >= 24", timeout=15000)
        wait_img_settle(pm)
        us = feed_info(pm)
        check('인물·패션 화보 탭: 결과 문구 %s장의 인물·패션 화보' % fmt_kr(US_TOTAL), us['count'].strip() == fmt_kr(US_TOTAL) + '장의 인물·패션 화보', us['count'])
        check('인물·패션 화보 탭: Unsplash 스트립(공식 API · %s · 카테고리 분포)' % fmt_kr(US_TOTAL), us['usStrip'] and fmt_kr(US_TOTAL) in us['usStripTxt'] and '패션' in us['usStripTxt'] and '뷰티' in us['usStripTxt'], us['usStripTxt'].replace('\n', ' '))
        check('인물·패션 화보 탭: 1차 청크 24장 · 첫 카드 us- ID', us['n'] == 24 and all(i.startswith('us-') for i in us['allIds']), (us['n'], us['allIds'][:3]))
        check('인물·패션 화보 탭: 이미지 깨짐 0 · 미로드 0 · 공식 CDN 핫링크', us['broken'] == 0 and us['unloaded'] == 0, (us['broken'], us['unloaded']))
        check('인물·패션 화보 탭: 가로 오버플로 0', us['overflow'] <= 0, us['overflow'])
        us_cats = pm.evaluate("() => [...document.querySelectorAll('#catChips .chip')].map(x => x.textContent)")
        us_styles = pm.evaluate("() => [...document.querySelectorAll('#styleChips .chip')].map(x => x.textContent)")
        check('인물·패션 화보 탭 보조 필터: 패션 · 스트릿 · 인물 · 뷰티 · 무드 + 미니멀 · 아우터·겨울 · 리조트·여름',
              us_cats == ['전체', '패션', '스트릿', '인물', '뷰티', '무드'] and us_styles == ['미니멀', '아우터·겨울', '리조트·여름'],
              (us_cats, us_styles))
        check('인물·패션 화보 탭: 시즌 칩 숨김 · 컬러 칩 표시', pm.evaluate("() => document.querySelector('#seasonChips').hidden && !document.querySelector('#colorChips').hidden"), '')

        # 카드 하단 출처 캡션 — 전 카드 검사 (📷 {작가} · Unsplash + 작가 링크 + Unsplash 링크)
        card_cred = pm.evaluate("""() => {
          const cards = [...document.querySelectorAll('#masonry .card')];
          const out = { n: cards.length, okText: 0, okAuthor: 0, okSrc: 0, okImg: 0, bad: [] };
          for (const c of cards) {
            const it = LB_UNSPLASH.get(c.dataset.id);
            const cred = c.querySelector('.cred-us');
            if (!cred) { out.bad.push('no cred ' + c.dataset.id); continue; }
            const txt = cred.textContent.replace(/\\s+/g, ' ').trim();
            if (txt === '📷 ' + it.author + ' · Unsplash') out.okText++;
            const a = cred.querySelector('.cr-a'), s = cred.querySelector('.cr-src');
            if (a && a.getAttribute('href') === it.author_url && a.target === '_blank' && /noopener/.test(a.rel) && /noreferrer/.test(a.rel) && a.href.includes('utm_source=lookbook_on') && a.href.includes('utm_medium=referral')) out.okAuthor++;
            if (s && s.getAttribute('href') === 'https://unsplash.com/?utm_source=lookbook_on&utm_medium=referral' && s.target === '_blank' && /noopener/.test(s.rel) && /noreferrer/.test(s.rel)) out.okSrc++;
            const img = c.querySelector('.ph img');
            if (img && img.src.startsWith('https://images.unsplash.com/') && img.naturalWidth > 0) out.okImg++;
            if ((!a || !s) && out.bad.length < 5) out.bad.push('missing link ' + c.dataset.id);
          }
          return out;
        }""")
        check('Unsplash 카드 24장 하단 출처 캡션: 📷 {작가} · Unsplash 문구 · 작가 링크(utm·_blank·noopener noreferrer) · Unsplash 링크 · CDN 이미지 로드',
              card_cred['okText'] == card_cred['n'] and card_cred['okAuthor'] == card_cred['n'] and card_cred['okSrc'] == card_cred['n'] and card_cred['okImg'] == card_cred['n'],
              card_cred)

        # 스크린샷 — 모바일 인물·패션 화보 탭
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(400); wait_img_settle(pm)
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_v3_unsplash_m.png'))
        print('shot lookbook_v3_unsplash_m.png')

        # 인물·패션 화보 상세 모달
        first_uid = pm.evaluate("() => document.querySelector('#masonry .card').dataset.id")
        pm.click('#masonry .card .ph'); wait_show(pm, '#detail')
        pm.wait_for_function("() => document.querySelector('#dImg').complete && document.querySelector('#dImg').naturalWidth > 0", timeout=15000)
        pm.wait_for_timeout(500)
        ud = pm.evaluate("""(uid) => {
          const it = LB_UNSPLASH.get(uid);
          const box = document.querySelector('#dUnsplash');
          const a = box.querySelector('.us-author'), s = box.querySelector('.us-site');
          const pg = document.querySelector('#dPage');
          return {
            hidden: box.hidden,
            credit: (box.querySelector('.d-us-credit') || {}).textContent.replace(/\\s+/g, ' ').trim(),
            author: [a && a.textContent.trim(), a && a.getAttribute('href'), a && a.target, a && a.rel],
            site: [s && s.textContent.trim(), s && s.getAttribute('href'), s && s.target, s && s.rel],
            page: [pg.hidden, pg.getAttribute('href'), pg.target, pg.rel, pg.innerText.replace(/\\s+/g, ' ').trim()],
            downHidden: document.querySelector('#dDown').hidden,
            archHidden: document.querySelector('#dArch').hidden, aiHidden: document.querySelector('#dAiCredit').hidden,
            pal: [...document.querySelectorAll('#dPalette .sw')].map(x => x.dataset.hex),
            itColors: it.colors, tags: document.querySelectorAll('#dTags span').length,
            sim: document.querySelectorAll('#simGrid .card').length,
            simBroken: [...document.querySelectorAll('#simGrid img')].filter(i => i.complete && i.naturalWidth === 0).length,
            imgOk: document.querySelector('#dImg').naturalWidth > 0 && document.querySelector('#dImg').src.startsWith('https://images.unsplash.com/'),
            expCredit: 'Photo by ' + it.author + ' on Unsplash', expAuthorUrl: it.author_url, expPageUrl: it.page_url
          };
        }""", first_uid)
        check('Unsplash 상세: Photo by {작가} on Unsplash 문구 + 작가 프로필 링크 + Unsplash 링크 (둘 다 utm·_blank·noopener noreferrer)',
              (not ud['hidden']) and ud['credit'] == ud['expCredit']
              and ud['author'][1] == ud['expAuthorUrl'] and UTM in (ud['author'][1] or '') and ud['author'][2] == '_blank' and 'noopener' in (ud['author'][3] or '') and 'noreferrer' in (ud['author'][3] or '')
              and ud['site'][1] == 'https://unsplash.com/?' + UTM and ud['site'][2] == '_blank' and 'noopener' in (ud['site'][3] or '') and 'noreferrer' in (ud['site'][3] or ''),
              (ud['credit'], ud['author'], ud['site']))
        check('Unsplash 상세: ↗ Unsplash 원본 보기 외부 링크(page_url · utm) · 다운로드 버튼 숨김 · 다른 출처 박스 숨김',
              (not ud['page'][0]) and ud['page'][1] == ud['expPageUrl'] and UTM in (ud['page'][1] or '') and ud['page'][2] == '_blank' and 'noopener' in (ud['page'][3] or '') and 'noreferrer' in (ud['page'][3] or '') and 'Unsplash 원본 보기' in ud['page'][4]
              and ud['downHidden'] and ud['archHidden'] and ud['aiHidden'], ud['page'])
        check('Unsplash 상세: 컬러 팔레트 4색 · 스타일 태그 · 비슷한 무드 6 · 원본(regular) 이미지 로드 · 깨진 이미지 0',
              len(ud['pal']) == 4 and ud['pal'] == ud['itColors'] and ud['tags'] >= 3 and ud['sim'] == 6 and ud['imgOk'] and ud['simBroken'] == 0,
              (ud['pal'], ud['itColors'], ud['tags'], ud['sim'], ud['imgOk']))
        # 팔레트 HEX 원클릭 복사 (Unsplash) + 클립보드 확인
        hex0 = ud['pal'][0]
        pm.click('#dPalette .sw'); pm.wait_for_timeout(250)
        t2 = pm.evaluate("() => document.querySelector('#toast').textContent")
        clip = pm.evaluate("async () => { try { return await navigator.clipboard.readText(); } catch(e) { return ''; } }")
        check('Unsplash 상세: 팔레트 스와치 탭 → #HEX 클립보드 복사 + 토스트 안내', hex0 in t2 and '복사됨' in t2 and (clip == hex0 or clip == ''), (hex0, t2, clip))
        # 상세 스크린샷 — 출처 박스가 보이도록 스크롤
        pm.evaluate("() => { const el = document.querySelector('#dUnsplash'); if (el) el.scrollIntoView({ block: 'center' }); }")
        pm.wait_for_timeout(500)
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_v3_detail_m.png'))
        print('shot lookbook_v3_detail_m.png')
        # 내 보드 저장
        pm.click('#dSave'); wait_show(pm, '#boardSheet')
        pm.click('#bsList .board-opt[data-board="default"]'); pm.wait_for_timeout(300)
        pm.click('#bsDone'); wait_gone(pm, '#boardSheet')
        boards = pm.evaluate("() => JSON.parse(localStorage.getItem('lookbookon.boards.v1'))")
        def_items = boards[0]['items']
        check('Unsplash 화보 내 보드 저장 (localStorage, v1 보드 유지)', first_uid in def_items and 'l01' in def_items and 'l05' in def_items and len(def_items) == 3, def_items)
        check('저장 후 보드 배지 3', pm.locator('#boardCount').inner_text().strip() == '3', pm.locator('#boardCount').inner_text())
        pm.keyboard.press('Escape'); wait_gone(pm, '#detail')

        # ---- 인물·패션 화보 필터 · 무한 스크롤 ----
        n_us = feed_info(pm)['n']
        for _ in range(3):
            pm.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pm.wait_for_timeout(650)
        n_us2 = feed_info(pm)['n']
        pm.click('#moreBtn'); pm.wait_for_timeout(500)
        n_us3 = feed_info(pm)['n']
        check('인물·패션 화보: 무한 스크롤(IntersectionObserver) + 「더 보기」 +24장', n_us2 > n_us and n_us3 == n_us2 + 24, (n_us, n_us2, n_us3))
        wait_img_settle(pm)
        ub = feed_info(pm)
        check('인물·패션 화보: 스크롤 후 깨진 이미지 0', ub['broken'] == 0, ub['broken'])
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(400)
        # 카테고리 필터: 인물
        pm.click('#catChips [data-cat="portrait"]'); pm.wait_for_timeout(700)
        p_cnt = meta.get('cats', {}).get('portrait', 0) if meta else 0
        pf = feed_info(pm)
        pf_cats = pm.evaluate("() => [...document.querySelectorAll('#masonry .card')].slice(0, 8).map(c => LB_UNSPLASH.get(c.dataset.id).cat)")
        check('인물·패션 화보 필터: 인물 → %s장' % fmt_kr(p_cnt), pf['count'].strip() == fmt_kr(p_cnt) + '점 찾음' and all(c == 'portrait' for c in pf_cats), (pf['count'], pf_cats[:3]))
        pm.click('#resetBtn'); pm.wait_for_timeout(500)
        # 무드 태그 필터: 미니멀
        pm.click('#styleChips [data-style="minimal"]'); pm.wait_for_timeout(700)
        sm_cnt = styles.get('minimal', 0) if meta else 0
        sf = feed_info(pm)
        sf_st = pm.evaluate("() => [...document.querySelectorAll('#masonry .card')].slice(0, 8).map(c => (LB_UNSPLASH.get(c.dataset.id).styles || []).includes('minimal'))")
        check('인물·패션 화보 필터: 미니멀 → %s장' % fmt_kr(sm_cnt), sf['count'].strip() == fmt_kr(sm_cnt) + '점 찾음' and all(sf_st), (sf['count'], sf_st[:3]))
        pm.click('#resetBtn'); pm.wait_for_timeout(500)

        # ---- 내 보드 뷰 (Unsplash 핀 포함) ----
        pm.click('#boardBtn'); wait_show(pm, '#boardsView')
        pm.wait_for_timeout(600); wait_img_settle(pm, 8000)
        bv = pm.evaluate("() => ({ n: document.querySelectorAll('#bvGrid .card').length, ids: [...document.querySelectorAll('#bvGrid .card')].map(c => c.dataset.id), creds: [...document.querySelectorAll('#bvGrid .cred')].map(c => c.textContent.replace(/\\s+/g,' ').trim()) })")
        check('내 보드 뷰: v1 핀 2 + Unsplash 핀 1 = 3장 · 보드 카드에도 출처 캡션', bv['n'] == 3 and 'l01' in bv['ids'] and 'l05' in bv['ids'] and first_uid in bv['ids'] and len(bv['creds']) == 3, bv)
        pm.click('#bvGrid .card[data-id="%s"] .pin.unpin' % first_uid); pm.wait_for_timeout(400)
        bv2 = pm.evaluate("() => ({ n: document.querySelectorAll('#bvGrid .card').length, badge: document.querySelector('#boardCount').textContent })")
        check('내 보드: Unsplash 핀 해제 → 2장 · 배지 2', bv2['n'] == 2 and bv2['badge'] == '2', bv2)
        pm.click('#boardsView .ov-x.sm'); wait_gone(pm, '#boardsView')

        # ---- 세계 명화 탭 (CC0 아카이브) ----
        pm.click('.mode[data-tab="archive"]'); pm.wait_for_timeout(800)
        wait_img_settle(pm)
        ar = feed_info(pm)
        check('세계 명화 탭: 결과 문구 16,671점의 세계 명화', ar['count'].strip() == '16,671점의 세계 명화', ar['count'])
        check('세계 명화 탭: 출처 스트립 (메트 32 · 클리블랜드 16,639 · CC0)', ar['strip'] and '16,639' in ar['stripTxt'] and '32' in ar['stripTxt'] and 'CC0' in ar['stripTxt'], ar['stripTxt'].replace('\n', ' '))
        check('세계 명화 탭: 1차 청크 24장 · 더 보기 (16,647점 남음)', ar['n'] == 24 and ar['more'] and '16,647' in ar['moreLeft'], (ar['n'], ar['moreLeft']))
        ar_cred = pm.evaluate("""() => {
          const cards = [...document.querySelectorAll('#masonry .card')];
          const rows = cards.map(c => ({ id: c.dataset.id, text: ((c.querySelector('.cred-arch') || {}).textContent || '').replace(/\\s+/g, ' ').trim(),
            mus: ((c.querySelector('.cr-mus') || {}).textContent || '').trim(), musHref: (c.querySelector('.cr-mus') || {}).getAttribute ? c.querySelector('.cr-mus').getAttribute('href') : '',
            au: ((c.querySelector('.cr-au') || {}).textContent || '').trim() }));
          return { n: rows.length, okMus: rows.filter(r => r.mus === '🏛 Cleveland Museum of Art · CC0' || r.mus === '🏛 The Met · CC0').length,
                   okHref: rows.filter(r => /^https:\\/\\/(clevelandart\\.org\\/art\\/|www\\.metmuseum\\.org\\/art\\/collection\\/search\\/)/.test(r.musHref || '')).length,
                   unknown: rows.filter(r => r.au === '작자 미상').length, sample: rows.slice(0, 2) };
        }""")
        check('세계 명화 카드 24장 출처 배지: 🏛 Cleveland Museum of Art · CC0 / The Met · CC0 + 작가(미상 시 작자 미상) + 원문 페이지 링크',
              ar_cred['n'] == 24 and ar_cred['okMus'] == 24 and ar_cred['okHref'] == 24 and ar_cred['unknown'] >= 1, ar_cred)
        check('세계 명화 탭: 보조 필터에 실전 카테고리(패션 · 스트릿 · 한복·전통 · 캐릭터·일러스트 등) 유지, 무드 태그는 숨김',
              pm.evaluate("() => [...document.querySelectorAll('#catChips .chip')].map(x => x.textContent).includes('한복·전통') && document.querySelector('#styleChips').hidden && document.querySelector('#catChips [data-cat=\"character\"]').textContent === '캐릭터·일러스트'"), '')
        n1 = ar['n']
        for _ in range(4):
            pm.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pm.wait_for_timeout(700)
        n2 = feed_info(pm)['n']
        check('세계 명화: 무한 스크롤(IntersectionObserver)로 자동 추가 로드', n2 >= n1 + 72, (n1, n2))
        pm.click('#moreBtn'); pm.wait_for_timeout(500)
        n3 = feed_info(pm)['n']
        check('세계 명화: 「더 보기」 버튼으로 +24장', n3 == n2 + 24, (n2, n3))
        wait_img_settle(pm)
        ar2 = feed_info(pm)
        check('세계 명화: 스크롤 후 깨진 이미지 0 (미술관 CDN 직결)', ar2['broken'] == 0, ar2['broken'])
        pm.evaluate("window.scrollTo(0, 900)"); pm.wait_for_timeout(700); wait_img_settle(pm)
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_v3_archive_m.png'))
        print('shot lookbook_v3_archive_m.png')
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(400)

        # 카테고리 필터
        pm.click('#catChips [data-cat="hanbok"]'); pm.wait_for_timeout(600)
        hb = feed_info(pm)
        check('세계 명화 필터: 한복·전통 → 4,577점', hb['count'].strip() == '4,577점 찾음', hb['count'])
        pm.click('#catChips [data-cat="arch"]'); pm.wait_for_timeout(600)
        arch = feed_info(pm)
        check('세계 명화 필터: 건축 → 404점', arch['count'].strip() == '404점 찾음', arch['count'])
        pm.click('#catChips [data-cat="street"]'); pm.wait_for_timeout(600)
        stn = feed_info(pm)
        check('세계 명화 필터: 스트릿 → 658점', stn['count'].strip() == '658점 찾음', stn['count'])
        pm.click('#resetBtn'); pm.wait_for_timeout(500)

        # 검색 (명화)
        pm.fill('#q', 'Monet'); pm.wait_for_timeout(700)
        srch = feed_info(pm)
        n_m = int(re.sub(r'[^0-9]', '', srch['count']) or 0)
        check('세계 명화 검색: "Monet" → 5점 이상, 모두 명화 작품', n_m >= 5 and srch['count'].strip() == f'{n_m}점 찾음' and all(i.startswith('cma-') or i.startswith('met-') for i in srch['allIds']), (srch['count'], srch['allIds'][:3]))
        pm.click('#qClear'); pm.wait_for_timeout(500)

        # ---- 세계 명화 상세 모달 (+ 내 보드 저장) ----
        pm.evaluate("window.scrollTo(0, 0)"); pm.wait_for_timeout(300)
        first_id = pm.evaluate("() => document.querySelector('#masonry .card').dataset.id")
        pm.click('#masonry .card .ph'); wait_show(pm, '#detail')
        pm.wait_for_timeout(1200)
        det = pm.evaluate("""() => { const im = document.querySelector('#dImg'); const pg = document.querySelector('#dPage'); const it = LB_ARCHIVE.get(document.querySelector('#dTitle').dataset.id || '');
          return {
            t: document.querySelector('#dTitle').textContent, sub: document.querySelector('#dSub').textContent,
            cc0: !document.querySelector('#dCc0').hidden, cc0t: document.querySelector('#dCc0').textContent,
            arch: !document.querySelector('#dArch').hidden, aiExtraHidden: document.querySelector('#dAiExtra').hidden,
            usHidden: document.querySelector('#dUnsplash').hidden, aiHidden: document.querySelector('#dAiCredit').hidden,
            lic: document.querySelector('#dLic').textContent, src: document.querySelector('#dSrc').textContent,
            artist: document.querySelector('#dArtist').textContent,
            med: document.querySelector('#dMed').textContent,
            page: pg.getAttribute('href'), pageHidden: pg.hidden, pageText: pg.innerText.replace(/\\s+/g,' ').trim(), pageTarget: pg.target, pageRel: pg.rel,
            downTx: document.querySelector('#dDownTx').textContent, downHref: document.querySelector('#dDown').href,
            sim: document.querySelectorAll('#simGrid .card').length, imgOk: im.complete && im.naturalWidth > 0, imgW: im.naturalWidth,
            pos: document.querySelector('#dPos').textContent, ratioHidden: document.querySelector('#dRatio').hidden,
            simBroken: [...document.querySelectorAll('#simGrid img')].filter(i => i.complete && i.naturalWidth === 0).length
          }; }""")
        check('세계 명화 상세: 라이선스 CC0 + 소장처(Cleveland Museum of Art · CC0 / The Met · CC0) + 작가 + 원문 페이지 링크',
              det['arch'] and 'CC0' in det['lic'] and det['src'] in ('Cleveland Museum of Art · CC0', 'The Met · CC0') and bool(det['artist'].strip())
              and det['pageHidden'] is False and det['pageText'] == '🏛 원문 페이지 보기' and (det['page'].startswith('https://clevelandart.org/art/') or det['page'].startswith('https://www.metmuseum.org/art/collection/search/'))
              and det['pageTarget'] == '_blank' and 'noopener' in det['pageRel'] and 'noreferrer' in det['pageRel'],
              (det['lic'], det['src'], det['artist'], det['page'], det['pageText']))
        check('세계 명화 상세: 제목·작가/연도·CC0 태그·재료·비슷한 작품 6 · Unsplash/AI 박스 숨김', bool(det['t']) and bool(det['sub']) and det['cc0'] and det['cc0t'] == 'CC0' and bool(det['med']) and det['sim'] == 6 and det['usHidden'] and det['aiHidden'] and det['aiExtraHidden'], det)
        check('세계 명화 상세: 고화질 원본 이미지 로드 · 원본 크기로 보기 버튼', det['imgOk'] and det['downTx'] == '원본 크기로 보기' and det['downHref'].startswith('https://'), (det['imgOk'], det['imgW'], det['downTx']))
        check('세계 명화 상세: 비슷한 작품 이미지 깨짐 0', det['simBroken'] == 0, det['simBroken'])
        pm.screenshot(path=os.path.join(SHOTS, 'lookbook_v3_archive_detail_m.png'))
        print('shot lookbook_v3_archive_detail_m.png')

        # 내 보드 저장
        pm.click('#dSave'); wait_show(pm, '#boardSheet')
        pm.click('#bsList .board-opt[data-board="default"]'); pm.wait_for_timeout(300)
        pm.click('#bsDone'); wait_gone(pm, '#boardSheet')
        boards = pm.evaluate("() => JSON.parse(localStorage.getItem('lookbookon.boards.v1'))")
        def_items = boards[0]['items']
        check('세계 명화 내 보드 저장 (localStorage, v1 보드 유지)', first_id in def_items and 'l01' in def_items and 'l05' in def_items and len(def_items) == 3, def_items)
        pm.keyboard.press('Escape'); wait_gone(pm, '#detail')

        # ---- 슬라이드쇼 ----
        pm.click('#ssBtn'); pm.wait_for_selector('#slideshow', state='visible', timeout=5000)
        pm.wait_for_timeout(900)
        ss1 = pm.evaluate("() => ({ c: document.querySelector('#ssCount').textContent, t: document.querySelector('#ssTitle').textContent, cat: document.querySelector('#ssCat').textContent, imgOk: document.querySelector('#ssA').complete && document.querySelector('#ssA').naturalWidth > 0 })")
        check('슬라이드쇼: 명화 필터 목록(16,671)으로 시작', ss1['c'].startswith('1 / 16,671') and bool(ss1['t']) and 'CMA' in ss1['cat'], ss1)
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
        en = pm.evaluate("() => ({ rc: document.querySelector('#resultCount').textContent, tab: document.querySelector('.mode[data-tab=archive] .m-tx').textContent, tabUs: document.querySelector('.mode[data-tab=unsplash] .m-tx').textContent, cat: document.querySelector('#catChips [data-cat=character]').textContent, cred: ((document.querySelector('#masonry .cred') || {}).textContent || '').replace(/\\s+/g,' ').trim() })")
        check('언어 EN: 문구 전환 (World Masterpieces · Fashion Editorials · Characters)', en['rc'] == '16,671 world masterpieces' and en['tab'] == 'World Masterpieces' and en['tabUs'] == 'Fashion Editorials' and en['cat'] == 'Characters', en)
        pm.click('.lang button[data-lang="ja"]'); pm.wait_for_timeout(500)
        ja = pm.evaluate("() => ({ rc: document.querySelector('#resultCount').textContent, tab: document.querySelector('.mode[data-tab=archive] .m-tx').textContent })")
        check('언어 JA: 문구 전환', ja['rc'] == '16,671点の世界の名画' and ja['tab'] == '世界の名画', ja)
        pm.click('.lang button[data-lang="ko"]'); pm.wait_for_timeout(500)

        # ---- PWA ----
        pwa = pm.evaluate("() => ({ man: !!document.querySelector('link[rel=manifest]'), apple: !!document.querySelector('link[rel=apple-touch-icon]') })")
        check('PWA manifest · apple-touch-icon 링크', pwa['man'] and pwa['apple'], pwa)
        pm.wait_for_timeout(600)
        swc = pm.evaluate("async () => { if(!navigator.serviceWorker) return -1; const r = await navigator.serviceWorker.getRegistrations(); return r.length; }")
        check('서비스 워커 등록 (v3)', swc >= 1, swc)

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
        pd.wait_for_function("() => window.LB_ARCHIVE && window.LB_ARCHIVE.loaded === true && window.LB_UNSPLASH && window.LB_UNSPLASH.loaded === true", timeout=40000)
        pd.wait_for_timeout(700)
        wait_img_settle(pd)
        pd.evaluate("window.scrollTo(0, 1400)"); pd.wait_for_timeout(900)
        pd.evaluate("window.scrollTo(0, 0)"); pd.wait_for_timeout(700)
        wait_img_settle(pd)
        dg = feed_info(pd)
        check('데스크톱 1280: 4열 메이슨리', dg['cols'] == 4, dg['cols'])
        check('데스크톱: 4대 분류 카운터 · 깨짐 0 · 오버플로 0', dg['modes'] == [fmt_kr(ALL_TOTAL), '104', fmt_kr(US_TOTAL), '16,671'] and dg['broken'] == 0 and dg['overflow'] <= 0, (dg['modes'], dg['broken'], dg['overflow']))
        check('데스크톱: 4개 탭 한 줄 배치 (탭 줄 오버플로 없음)', pd.evaluate("() => document.querySelector('#modes').scrollWidth <= document.querySelector('#modes').clientWidth + 2"), pd.evaluate("() => document.querySelector('#modes').scrollWidth - document.querySelector('#modes').clientWidth"))
        # 데스크톱 인물·패션 화보 탭
        pd.click('.mode[data-tab="unsplash"]'); pd.wait_for_timeout(900); wait_img_settle(pd)
        pd.evaluate("() => { const m = document.querySelector('#masonry'); const tb = document.querySelector('#toolbar'); const off = tb ? tb.getBoundingClientRect().height : 0; window.scrollTo(0, Math.max(0, m.getBoundingClientRect().top + window.scrollY - off - 10)); }")
        pd.wait_for_timeout(500); wait_img_settle(pd)
        pd.screenshot(path=os.path.join(SHOTS, 'lookbook_v3_d.png'))
        print('shot lookbook_v3_d.png')
        did = pd.evaluate("() => document.querySelector('#masonry .card').dataset.id")
        pd.click('#masonry .card .ph'); wait_show(pd, '#detail'); pd.wait_for_timeout(900)
        dd = pd.evaluate("""() => { const c = document.querySelector('.detail-card'); const cs = getComputedStyle(c);
          const a = document.querySelector('#dUnsplash .us-author'); const pg = document.querySelector('#dPage');
          return { cols: cs.gridTemplateColumns.split(' ').length, us: !document.querySelector('#dUnsplash').hidden,
                   credit: (document.querySelector('#dUnsplash .d-us-credit') || {}).textContent.replace(/\\s+/g,' ').trim(),
                   authorOk: !!a && a.href.includes('utm_source=lookbook_on') && a.target === '_blank', pageOk: !pg.hidden && pg.href.includes('utm_source=lookbook_on'),
                   imgOk: document.querySelector('#dImg').naturalWidth > 0 }; }""")
        check('데스크톱 인물·패션 화보 상세: 2단 레이아웃 · Photo by … on Unsplash 출처 · 작가/원본 링크 · 이미지 로드',
              dd['cols'] == 2 and dd['us'] and dd['credit'].startswith('Photo by ') and dd['credit'].endswith(' on Unsplash') and dd['authorOk'] and dd['pageOk'] and dd['imgOk'], dd)
        pd.keyboard.press('Escape'); wait_gone(pd, '#detail')
        # 데스크톱 AI 탭 출처 캡션 · 명화 탭 배지
        pd.click('.mode[data-tab="ai"]'); pd.wait_for_timeout(700)
        dai = pd.evaluate("() => ({ creds: document.querySelectorAll('#masonry .cred-ai').length, sample: [...document.querySelectorAll('#masonry .cred-ai')].slice(0,2).map(x => x.textContent.trim()) })")
        check('데스크톱 AI 탭: 카드 출처 캡션(✨ / ✦) 표시', dai['creds'] == 24 and all(x in ('✨ AI Original · 룩북ON', '✦ Gemini AI Original') for x in dai['sample']), dai)
        pd.click('.mode[data-tab="archive"]'); pd.wait_for_timeout(900); wait_img_settle(pd)
        darch = pd.evaluate("() => [...document.querySelectorAll('#masonry .cred-arch')].slice(0, 3).map(x => x.textContent.replace(/\\s+/g,' ').trim())")
        check('데스크톱 세계 명화 탭: 카드 출처 배지(소장처 · CC0 · 작가) 표시', len(darch) == 3 and all(('Cleveland Museum of Art · CC0' in x or 'The Met · CC0' in x) for x in darch), darch)
        check('데스크톱: pageerror 0 · 콘솔 에러 0 · 실패 요청 0', len(dbag['pageerror']) == 0 and len(dbag['console']) == 0 and len(dbag['reqfail']) == 0 and len(dbag['bad']) == 0, (dbag['pageerror'][:2], dbag['console'][:2], dbag['reqfail'][:2], dbag['bad'][:2]))
        dctx.close()
        browser.close()

    if httpd: httpd.shutdown()

    fails = [c for c in CHECKS if not c['ok']]
    print('\n==== SUMMARY: %d/%d passed ====' % (len(CHECKS) - len(fails), len(CHECKS)))
    for f in fails:
        print('FAILED:', f['name'], '—', f['detail'])
    with open(os.path.join(REPORT_DIR, 'verify_report.json'), 'w', encoding='utf-8') as fh:
        json.dump({'base': base, 'passed': len(CHECKS) - len(fails), 'total': len(CHECKS), 'checks': CHECKS}, fh, ensure_ascii=False, indent=1)
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
