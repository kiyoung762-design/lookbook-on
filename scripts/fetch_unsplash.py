#!/usr/bin/env python3
"""룩북ON — Unsplash 인물·패션·스트릿 화보 수집 스크립트 (매일 자동 누적용).

· Unsplash 공식 API(Demo)에서 인물·패션·스트릿 중심의 고화질 화보를 검색해
  data/unsplash_001.json ~ data/unsplash_NNN.json (샤드) 과 data/unsplash_meta.json (인덱스)로 저장한다.
· 이미지는 저장소에 복사하지 않는다(핫링크 필수). API가 준 images.unsplash.com CDN URL을 그대로 쓴다.
· plus(free가 아닌 Unsplash+) 사진은 전량 제외한다.
· API 키는 환경변수 UNSPLASH_ACCESS_KEY 에서만 읽는다. (금고에서 명령 실행 시 자동 주입)
  키 값은 절대 출력·저장하지 않는다.

사용법(저장소 루트에서):
  UNSPLASH_ACCESS_KEY="$UNSPLASH_ACCESS_KEY" python3 lookbook-on/scripts/fetch_unsplash.py
  python3 lookbook-on/scripts/fetch_unsplash.py --max-calls 42 --min-remaining 5
  python3 lookbook-on/scripts/fetch_unsplash.py --preset korean --max-calls 45 --min-remaining 5   # 한국 여성·서울 스트릿·K-패션 전용 쿼리만
  python3 lookbook-on/scripts/fetch_unsplash.py --summary      # API 호출 없이 현황만

재실행하면:
  · 기존 샤드의 ID를 모두 불러와 중복을 제거하고 병합한다.
  · 쿼리별 페이지 커서(page)가 meta에 남아 있어, 다음 실행은 다음 페이지부터 이어서 누적한다.
  · 시간당 한도(50회)를 넘지 않게 호출 수를 제한하고 X-Ratelimit-Remaining 이 <= --min-remaining 이면 멈춘다.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://api.unsplash.com/search/photos"
UTM = "utm_source=lookbook_on&utm_medium=referral"
SOURCE_URL = "https://unsplash.com/?" + UTM
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
DATA = os.path.join(ROOT, "data")
META_PATH = os.path.join(DATA, "unsplash_meta.json")
SHARD_SIZE = 200
KST = timezone(timedelta(hours=9))

# 룩북ON 고유 컬러 키(js/looks-data.js의 colors와 동일) — 색 필터가 Unsplash 화보에도 통하도록 매핑
COLOR_KEYS = [
    ("black", "#1B1B1C"), ("ivory", "#EFE8DC"), ("beige", "#C9B79C"), ("grey", "#8F8F8D"),
    ("navy", "#1F2B45"), ("brown", "#7A5236"), ("red", "#B5522F"), ("pink", "#E6B4BE"),
    ("green", "#4E7A4F"), ("blue", "#6E9FC4"), ("gold", "#D4A441"),
]

# (쿼리, 카테고리, orientation) — 카테고리: fashion / street / portrait / beauty / mood
QUERIES = [
    # fashion
    ("editorial fashion model", "fashion", "portrait"),
    ("minimalist fashion lookbook", "fashion", "portrait"),
    ("summer resort fashion", "fashion", "portrait"),
    ("autumn knitwear fashion", "fashion", "portrait"),
    ("elegant evening gown", "fashion", "portrait"),
    ("tailored suit fashion", "fashion", "portrait"),
    ("trench coat outfit", "fashion", "portrait"),
    ("vintage fashion editorial", "fashion", "portrait"),
    ("denim outfit fashion", "fashion", "portrait"),
    ("pastel spring fashion", "fashion", "portrait"),
    ("dark academia fashion", "fashion", "portrait"),
    ("monochrome fashion look", "fashion", "portrait"),
    ("luxury fashion model", "fashion", "portrait"),
    ("bohemian summer dress", "fashion", "portrait"),
    ("tennis core fashion", "fashion", "portrait"),
    ("white shirt fashion", "fashion", "portrait"),
    ("black dress fashion", "fashion", "portrait"),
    ("aviation jacket outfit", "fashion", "portrait"),
    # street
    ("street style outfit", "street", "portrait"),
    ("tokyo street fashion", "street", "portrait"),
    ("paris street style", "street", "portrait"),
    ("seoul street fashion", "street", "portrait"),
    ("new york street style", "street", "portrait"),
    ("urban streetwear look", "street", "portrait"),
    ("leather jacket street style", "street", "portrait"),
    ("sneakers street fashion", "street", "portrait"),
    ("rainy day street outfit", "street", "portrait"),
    ("neon night street portrait", "street", "portrait"),
    ("london street style", "street", "portrait"),
    ("korean street style", "street", "portrait"),
    # portrait
    ("studio portrait lighting", "portrait", "portrait"),
    ("vintage film portrait", "portrait", "portrait"),
    ("cinematic portrait mood", "portrait", "portrait"),
    ("natural light portrait", "portrait", "portrait"),
    ("korean fashion portrait", "portrait", "portrait"),
    ("menswear portrait", "portrait", "portrait"),
    ("moody portrait shadow", "portrait", "portrait"),
    ("golden hour outdoor portrait", "portrait", "portrait"),
    ("black and white portrait", "portrait", "portrait"),
    ("stylish woman portrait", "portrait", "portrait"),
    ("street photography portrait", "portrait", "portrait"),
    ("window light portrait", "portrait", "portrait"),
    # beauty
    ("beauty makeup portrait", "beauty", "portrait"),
    ("glossy editorial makeup", "beauty", "portrait"),
    ("natural makeup beauty", "beauty", "portrait"),
    ("beauty skincare glow", "beauty", "portrait"),
    ("bold lipstick beauty", "beauty", "portrait"),
    ("hairstyle beauty editorial", "beauty", "portrait"),
    ("perfume editorial beauty", "beauty", "portrait"),
    ("soft glam makeup", "beauty", "portrait"),
    # mood
    ("dreamy film photography", "mood", "portrait"),
    ("minimalist aesthetic mood", "mood", "portrait"),
    ("vintage aesthetic atmosphere", "mood", "portrait"),
    ("fashion mood editorial", "mood", "portrait"),
    ("quiet atmosphere photography", "mood", "portrait"),
    ("soft light aesthetic", "mood", "portrait"),
]

# 한국 여성 · 서울 스트릿 · K-패션 전용 쿼리 (기영님 2026-12-27 "한국여자 2000장") — --preset korean 으로 우선 수집
# 형식은 QUERIES와 동일 (쿼리, 카테고리, orientation). 기존 QUERIES와 같은 문자열은 넣지 않는다.
KOREAN_QUERIES = [
    # fashion — K-패션 룩·코디
    ("korean woman fashion", "fashion", "portrait"),
    ("korean woman daily outfit", "fashion", "portrait"),
    ("k-fashion lookbook", "fashion", "portrait"),
    ("korean outfit woman", "fashion", "portrait"),
    ("korean winter coat woman", "fashion", "portrait"),
    ("korean summer fashion woman", "fashion", "portrait"),
    ("korean minimalist fashion", "fashion", "portrait"),
    ("korean denim outfit woman", "fashion", "portrait"),
    ("korean blazer outfit", "fashion", "portrait"),
    ("korean woman long coat", "fashion", "portrait"),
    ("korean cardigan look", "fashion", "portrait"),
    ("korean dress lookbook", "fashion", "portrait"),
    ("korean autumn fashion woman", "fashion", "portrait"),
    ("korean spring dress woman", "fashion", "portrait"),
    ("korean casual outfit", "fashion", "portrait"),
    ("korean chic style", "fashion", "portrait"),
    ("korean fashion editorial", "fashion", "portrait"),
    ("korean woman outfit idea", "fashion", "portrait"),
    ("korean woman trench coat", "fashion", "portrait"),
    ("korean woman sweater outfit", "fashion", "portrait"),
    ("korean woman skirt outfit", "fashion", "portrait"),
    ("korean woman jeans outfit", "fashion", "portrait"),
    ("korean woman autumn outfit", "fashion", "portrait"),
    ("korean woman winter jacket", "fashion", "portrait"),
    ("korean woman ootd", "fashion", "portrait"),
    ("east asian woman fashion", "fashion", "portrait"),
    # street — 서울 스트릿
    ("korean street fashion woman", "street", "portrait"),
    ("seoul street fashion woman", "street", "portrait"),
    ("korean woman street style", "street", "portrait"),
    ("seongsu street style", "street", "portrait"),
    ("seoul night street style", "street", "portrait"),
    ("seoul street portrait", "street", "portrait"),
    ("asian woman street style", "street", "portrait"),
    ("korean woman city street", "street", "portrait"),
    ("seoul street style", "street", "portrait"),
    # portrait — 한국 여성 인물
    ("korean woman portrait", "portrait", "portrait"),
    ("korean beauty portrait woman", "portrait", "portrait"),
    ("korean woman cafe portrait", "portrait", "portrait"),
    ("korean girl portrait", "portrait", "portrait"),
    ("korean woman natural light", "portrait", "portrait"),
    ("korean woman long hair portrait", "portrait", "portrait"),
    ("korean woman coffee shop", "portrait", "portrait"),
    ("korean woman hanbok modern", "portrait", "portrait"),
    ("korean woman closeup portrait", "portrait", "portrait"),
    # beauty — K-뷰티
    ("korean makeup portrait", "beauty", "portrait"),
    ("korean woman glowing skin", "beauty", "portrait"),
    ("korean makeup woman", "beauty", "portrait"),
    ("korean hair style woman", "beauty", "portrait"),
    ("korean beauty editorial", "beauty", "portrait"),
    ("korean woman makeup look", "beauty", "portrait"),
    ("korean woman makeup closeup", "beauty", "portrait"),
]

CAT_ORDER = ["fashion", "street", "portrait", "beauty", "mood"]


def all_queries():
    """기본(QUERIES) + 한국 여성 전용(KOREAN_QUERIES) 전체 목록. 쿼리 문자열 중복은 한 번만."""
    out, seen = [], set()
    for preset, lst in (("base", QUERIES), ("korean", KOREAN_QUERIES)):
        for q, cat, ori in lst:
            if q in seen:
                continue
            seen.add(q)
            out.append({"q": q, "cat": cat, "orientation": ori, "preset": preset})
    return out

# 명품·브랜드 로고 강조 사진 제외 필터 (기영님 지시 "빼고가자") — 제목·설명·슬러그에 아래 브랜드명이 보이면 수집/병합하지 않는다.
# UI에는 특정 브랜드명을 쓰지 않고 '럭셔리 무드 · 클래식 룩 · 스트릿 패션' 같은 일반 표현만 쓴다.
BRAND_TERMS = [
    # steering list
    "chanel", "gucci", "louis vuitton", "louisvuitton", "hermes", "hermès", "prada", "dior", "balenciaga", "burberry",
    "fendi", "celine", "céline", "saint laurent", "ysl", "bottega", "bottega veneta", "rolex", "cartier", "tiffany",
    "versace", "valentino", "givenchy", "moncler", "supreme", "off-white", "off white", "nike", "adidas", "lv",
    # common luxury / designer / sneaker / fast-fashion marks (conservative additions)
    "loewe", "jacquemus", "miu miu", "balmain", "maison margiela", "comme des garcons", "comme des garçons", "issey miyake",
    "yohji yamamoto", "armani", "dolce & gabbana", "dolce gabbana", "ralph lauren", "calvin klein", "tommy hilfiger",
    "vivienne westwood", "alexander mcqueen", "stella mccartney", "michael kors", "longchamp", "patek philippe", "audemars",
    "tag heuer", "omega", "new balance", "converse", "jordan", "puma", "reebok", "zara", "uniqlo", "h&m", "chloe", "chloé",
    # 한국어 표기
    "샤넬", "구찌", "루이비통", "루이뷔통", "에르메스", "프라다", "디올", "발렌시아가", "버버리", "펜디", "셀린느", "생로랑",
    "입생로랑", "롤렉스", "까르띠에", "티파니", "베르사체", "발렌티노", "지방시", "몽클레르", "슈프림", "오프화이트", "나이키",
    "아디다스", "보테가", "끌로에", "루이 비통",
]

# 실전 참고(동대문 MD·디자이너)용 무드 스타일 태그 — 기존 데이터와 맞는 선에서
STYLE_ORDER = ["minimal", "outer", "resort"]
STYLE_RULES = {
    "minimal": ["minimal", "monochrome", "neutral", "simple", "clean", "beige", "normcore", "white shirt", "black dress"],
    "outer": ["coat", "trench", "jacket", "leather", "knit", "sweater", "wool", "parka", "puffer", "blazer", "suit", "winter",
              "autumn", "fall", "scarf", "boot", "layered", "cardigan", "hoodie", "turtleneck", "tailored"],
    "resort": ["summer", "resort", "beach", "swim", "dress", "linen", "tropical", "vacation", "holiday", "pastel", "floral",
               "spring", "bohemian", "sun", "tennis", "sundress", "sandal"],
}


def _brand_patterns():
    pats = []
    for term in BRAND_TERMS:
        t = term.strip().lower()
        if not t:
            continue
        if all(ord(ch) < 128 for ch in t):
            pats.append(re.compile(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", re.I))
        else:
            pats.append(re.compile(re.escape(t), re.I))
    return pats


_BRAND_PATS = _brand_patterns()
_STYLE_PATS = {k: re.compile(r"\b(?:" + "|".join(re.escape(w) for w in ws) + r")", re.I) for k, ws in STYLE_RULES.items()}


def brand_hit(text):
    s = str(text or "")
    if not s:
        return None
    for p in _BRAND_PATS:
        m = p.search(s)
        if m:
            return m.group(0)
    return None


def item_brand_hit(it):
    txt = " ".join(str(it.get(k) or "") for k in ("title", "alt", "description", "page_url"))
    txt = txt.replace("-", " ").replace("_", " ").replace("%20", " ").replace("%2D", " ")
    return brand_hit(txt)


def styles_for(text):
    s = str(text or "").lower()
    return [k for k in STYLE_ORDER if _STYLE_PATS[k].search(s)]


def log(*a):
    print(*a, flush=True)


def utm(url):
    if not url:
        return SOURCE_URL
    sep = "&" if "?" in url else "?"
    if UTM in url:
        return url
    return url + sep + UTM


def hex_to_rgb(h):
    h = (h or "").strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        return (136, 136, 136)
    try:
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
    except ValueError:
        return (136, 136, 136)


def rgb_to_hex(rgb):
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(round(v)))) for v in rgb)


def norm_hex(h):
    return rgb_to_hex(hex_to_rgb(h))


def mix(rgb, target, t):
    return tuple(rgb[i] + (target[i] - rgb[i]) * t for i in range(3))


def palette_from_color(base_hex):
    """대표색(Unsplash color)에서 4색 팔레트를 만든다: 원색 + 밝은 톤 2 + 어두운 톤 1."""
    rgb = hex_to_rgb(base_hex)
    white = (255, 250, 244)
    black = (16, 15, 14)
    out = [norm_hex(base_hex)]
    for cand in (mix(rgb, white, 0.34), mix(rgb, white, 0.62), mix(rgb, black, 0.32)):
        hx = rgb_to_hex(cand)
        if hx not in out:
            out.append(hx)
    # 자리가 비면 보색 계열을 채우지 않고, 중간 톤을 하나 더 만든다
    while len(out) < 4:
        out.append(rgb_to_hex(mix(rgb, white, 0.14 + 0.1 * len(out))))
    return out[:4]


def nearest_color_key(base_hex):
    rgb = hex_to_rgb(base_hex)
    best, bd = "grey", 1e9
    for k, hx in COLOR_KEYS:
        c = hex_to_rgb(hx)
        d = sum((rgb[i] - c[i]) ** 2 for i in range(3))
        if d < bd:
            best, bd = k, d
    return best


def clean_title(s):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    if not s:
        return ""
    s = s[0].upper() + s[1:]
    if len(s) > 110:
        s = s[:108].rstrip() + "…"
    return s


def is_plus(p):
    """유료(Unsplash+) 사진은 제외한다."""
    if p.get("plus") is True or p.get("premium") is True:
        return True
    urls = p.get("urls") or {}
    for v in urls.values():
        if isinstance(v, str) and "plus.unsplash.com" in v:
            return True
    if "plus.unsplash.com" in str(p.get("links", {})):
        return True
    return False


def to_item(p, cat, orientation, added):
    """Unsplash API 사진 객체 → 룩북ON 공통 아이템."""
    if not p or is_plus(p):
        return None
    pid = p.get("id")
    urls = p.get("urls") or {}
    small, regular = urls.get("small"), urls.get("regular")
    user = p.get("user") or {}
    links = p.get("links") or {}
    if not pid or not small or not regular or not user.get("name") or not links.get("html"):
        return None
    author = re.sub(r"\s+", " ", str(user.get("name"))).strip() or "Unsplash Photographer"
    color = norm_hex(p.get("color") or "#8F8F8D")
    title = clean_title(p.get("alt_description") or p.get("description"))
    if not title:
        title = f"{cat.capitalize()} editorial by {author}"
    return {
        "id": "us-" + str(pid),
        "source": "unsplash",
        "cat": cat,
        "title": title,
        "thumb": small,
        "full": regular,
        "w": int(p.get("width") or 0),
        "h": int(p.get("height") or 0),
        "color": color,
        "author": author,
        "author_url": utm((user.get("links") or {}).get("html") or ("https://unsplash.com/@" + str(user.get("username") or ""))),
        "page_url": utm(links["html"]),
        "source_url": SOURCE_URL,
        "likes": int(p.get("likes") or 0),
        "colors": palette_from_color(color),
        "color_key": nearest_color_key(color),
        "orientation": orientation,
        "added": added,
    }


# ---------------- 저장소(샤드 + 메타) ----------------

def load_state():
    if not os.path.exists(META_PATH):
        fresh = [{"q": e["q"], "cat": e["cat"], "orientation": e["orientation"], "preset": e["preset"],
                  "page": 1, "done": False, "last_run": ""} for e in all_queries()]
        return None, [], fresh
    with open(META_PATH, encoding="utf-8") as fh:
        meta = json.load(fh)
    items, seen = [], set()
    for sh in meta.get("shards", []):
        path = os.path.join(ROOT, sh["file"])
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            d = json.load(fh)
        for it in d.get("items", []):
            if it.get("id") and it["id"] not in seen:
                seen.add(it["id"])
                items.append(it)
    # meta의 쿼리 커서를 현재 QUERIES 목록과 맞춘다
    old = {q["q"]: q for q in meta.get("queries", [])}
    queries = []
    for e in all_queries():
        prev = old.get(e["q"]) or {}
        queries.append({
            "q": e["q"], "cat": e["cat"], "orientation": e["orientation"], "preset": e["preset"],
            "page": int(prev.get("page") or 1),
            "done": bool(prev.get("done") or False),
            "last_run": prev.get("last_run") or "",
        })
    meta["queries"] = queries
    return meta, items, queries


def save_state(meta, items, extra=None):
    os.makedirs(DATA, exist_ok=True)
    # 쿼리 순서를 카테고리 라운드로빈이 되도록 정렬할 필요는 없고, 수집 순서 그대로 샤드에 담는다
    cats = {c: 0 for c in CAT_ORDER}
    for it in items:
        cats[it.get("cat", "mood")] = cats.get(it.get("cat", "mood"), 0) + 1
    shards = []
    n_shards = (len(items) + SHARD_SIZE - 1) // SHARD_SIZE
    for i in range(n_shards):
        chunk = items[i * SHARD_SIZE:(i + 1) * SHARD_SIZE]
        rel = "data/unsplash_%03d.json" % (i + 1)
        with open(os.path.join(ROOT, rel), "w", encoding="utf-8") as fh:
            json.dump({"shard": i + 1, "count": len(chunk), "items": chunk}, fh, ensure_ascii=False, separators=(",", ":"))
        shards.append({"file": rel, "count": len(chunk)})
    # 남은 옛 샤드 정리
    for fn in os.listdir(DATA):
        m = re.match(r"^unsplash_(\d{3})\.json$", fn)
        if m and int(m.group(1)) > n_shards:
            os.remove(os.path.join(DATA, fn))
    out = {
        "version": 1,
        "source": "Unsplash",
        "source_url": SOURCE_URL,
        "license": "Unsplash License",
        "license_url": "https://unsplash.com/license",
        "updated_at": datetime.now(KST).isoformat(timespec="seconds"),
        "total": len(items),
        "shard_size": SHARD_SIZE,
        "shards": shards,
        "cats": cats,
        "cat_order": CAT_ORDER,
    }
    if extra:
        out.update(extra)
    out["queries"] = meta.get("queries", [])
    with open(META_PATH, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    return out


# ---------------- Unsplash API ----------------

def api_search(key, query, page, per_page, orientation, timeout=30):
    params = urllib.parse.urlencode({
        "query": query, "per_page": per_page, "page": page,
        "orientation": orientation, "content_filter": "high", "lang": "en",
    })
    req = urllib.request.Request(API + "?" + params, method="GET", headers={
        "Authorization": "Client-ID " + key,
        "Accept-Version": "v1",
        "User-Agent": "lookbook-on-collector/1.0",
        "Accept": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            rem = r.headers.get("X-Ratelimit-Remaining")
            lim = r.headers.get("X-Ratelimit-Limit")
            data = json.loads(r.read().decode("utf-8"))
            return {"ok": True, "status": r.status,
                    "remaining": int(rem) if rem is not None else None,
                    "limit": int(lim) if lim is not None else None, "data": data}
    except urllib.error.HTTPError as e:
        rem = e.headers.get("X-Ratelimit-Remaining") if e.headers else None
        body = ""
        try:
            body = e.read().decode("utf-8", "replace")[:200]
        except Exception:
            pass
        return {"ok": False, "status": e.code, "remaining": int(rem) if rem is not None else None,
                "error": body}
    except Exception as e:  # 네트워크 오류
        return {"ok": False, "status": 0, "remaining": None, "error": type(e).__name__ + ": " + str(e)[:200]}


def pick_query(queries, preset="all"):
    """아직 안 끝난 쿼리 중 페이지 커서가 가장 작은 것(같으면 앞 순서)을 고른다 → 라운드로빈 누적.
    preset: all(전체) / korean(한국 여성 전용만) / base(기존 쿼리만)."""
    best = None
    for i, q in enumerate(queries):
        if q.get("done"):
            continue
        if preset != "all" and q.get("preset") != preset:
            continue
        if best is None or q["page"] < queries[best]["page"]:
            best = i
    return best


def summarize(meta, items):
    cats = {}
    styles = {k: 0 for k in STYLE_ORDER}
    for it in items:
        cats[it["cat"]] = cats.get(it["cat"], 0) + 1
        for st in (it.get("styles") or []):
            styles[st] = styles.get(st, 0) + 1
    log("총 %d장 · %s" % (len(items), " · ".join("%s %d" % (c, cats.get(c, 0)) for c in CAT_ORDER)))
    log("스타일 태그: %s" % " · ".join("%s %d" % (k, v) for k, v in styles.items()))
    if meta:
        log("남은 한도(마지막 응답): %s · 업데이트 %s" % (meta.get("last_ratelimit_remaining"), meta.get("updated_at")))
        pages = {}
        for q in meta.get("queries", []):
            pages.setdefault(q["page"], 0)
            pages[q["page"]] += 1
        log("쿼리 커서: " + ", ".join("page %d × %d개" % (k, v) for k, v in sorted(pages.items())))


def main():
    ap = argparse.ArgumentParser(description="룩북ON Unsplash 화보 수집 (누적)")
    ap.add_argument("--max-calls", type=int, default=42, help="이번 실행에서 API를 호출할 최대 횟수 (Demo 한도 50/시간)")
    ap.add_argument("--per-page", type=int, default=30, help="쿼리당 사진 수 (최대 30)")
    ap.add_argument("--min-remaining", type=int, default=5, help="X-Ratelimit-Remaining 이 이 값 이하가 되면 즉시 중단")
    ap.add_argument("--sleep", type=float, default=0.7, help="호출 사이 대기(초)")
    ap.add_argument("--summary", action="store_true", help="API 호출 없이 현재 저장 현황만 출력")
    ap.add_argument("--purge-brands", action="store_true", help="이미 수집된 데이터에서 브랜드명이 보이는 항목을 걸러내고 샤드를 다시 쓴다")
    ap.add_argument("--preset", choices=["all", "korean", "base"], default="all",
                    help="all=전체 쿼리 · korean=한국 여성·서울 스트릿·K-패션 전용 쿼리만 우선 수집 · base=기존 쿼리만")
    args = ap.parse_args()
    per_page = max(1, min(30, args.per_page))

    meta, items, queries = load_state()
    seen = {it["id"] for it in items}
    if args.purge_brands:
        kept, removed = [], 0
        for it in items:
            if item_brand_hit(it):
                removed += 1
                continue
            if not it.get("styles"):
                it["styles"] = styles_for(it.get("title", ""))
            kept.append(it)
        items = kept
        out = save_state(meta or {"queries": queries}, items, {
            "per_page": 30,
            "last_ratelimit_remaining": (meta or {}).get("last_ratelimit_remaining"),
            "last_ratelimit_limit": (meta or {}).get("last_ratelimit_limit"),
            "brand_filtered": int((meta or {}).get("brand_filtered") or 0) + removed,
        })
        log("브랜드 필터 정리: 제외 %d장 · 남은 %d장" % (removed, len(items)))
        summarize(out, items)
        return 0
    if args.summary:
        summarize(meta, items)
        return 0

    key = (os.environ.get("UNSPLASH_ACCESS_KEY") or "").strip()
    if not key:
        log("오류: 환경변수 UNSPLASH_ACCESS_KEY 가 없습니다. 금고의 UNSPLASH_ACCESS_KEY 를 환경변수로 받아 실행하세요.")
        log("  예) UNSPLASH_ACCESS_KEY=\"$UNSPLASH_ACCESS_KEY\" python3 lookbook-on/scripts/fetch_unsplash.py")
        return 2
    if meta is None:
        meta = {"queries": queries}
    items = list(items)

    added_today = datetime.now(KST).strftime("%Y-%m-%d")
    calls, new_total, plus_skipped, dup_skipped, remaining, limit = 0, 0, 0, 0, None, None
    brand_skipped = 0
    stop_reason = ""

    for _ in range(args.max_calls):
        qi = pick_query(queries, args.preset)
        if qi is None:
            stop_reason = ("모든 쿼리 소진" if args.preset == "all" else "%s 프리셋 쿼리 소진" % args.preset)
            break
        q = queries[qi]
        res = api_search(key, q["q"], q["page"], per_page, q["orientation"])
        calls += 1
        if res.get("remaining") is not None:
            remaining = res["remaining"]
        if res.get("limit") is not None:
            limit = res["limit"]
        if not res["ok"]:
            if res["status"] in (401, 403, 429):
                stop_reason = "HTTP %d — %s" % (res["status"], ("한도 초과" if res["status"] == 429 or "rate" in (res.get("error") or "").lower() else "인증/차단 응답"))
                if res["status"] == 401:
                    stop_reason = "HTTP 401 — 키가 유효하지 않습니다(금고의 UNSPLASH_ACCESS_KEY 확인 필요)"
                log("중단:", stop_reason)
                break
            log("호출 실패 HTTP %s (%s) — 다음 실행에서 재시도" % (res["status"], (res.get("error") or "")[:120]))
            stop_reason = "network"
            break

        data = res["data"]
        results = data.get("results") or []
        new_here = 0
        for p in results:
            if is_plus(p):
                plus_skipped += 1
                continue
            raw_text = " ".join([
                str(p.get("alt_description") or ""), str(p.get("description") or ""),
                str((p.get("links") or {}).get("html") or "").replace("-", " ").replace("_", " ").replace("%20", " "),
            ])
            if brand_hit(raw_text):
                brand_skipped += 1
                continue
            it = to_item(p, q["cat"], q["orientation"], added_today)
            if not it:
                continue
            if item_brand_hit(it):
                brand_skipped += 1
                continue
            if it["id"] in seen:
                dup_skipped += 1
                continue
            it["styles"] = styles_for(q["q"] + " " + it["title"])
            seen.add(it["id"])
            items.append(it)
            new_here += 1
        new_total += new_here

        total_pages = int(data.get("total_pages") or 0)
        q["last_run"] = added_today
        q["page"] = int(q["page"]) + 1
        if not results or (total_pages and q["page"] > total_pages) or q["page"] > 100:
            q["done"] = True
        log("[%d/%d] %-34s p%d → %d건 중 새로 %d (누적 %d) · 남은 한도 %s" % (
            calls, args.max_calls, q["q"], q["page"] - 1, len(results), new_here, len(items), remaining))

        save_state(meta, items, {"per_page": per_page, "last_ratelimit_remaining": remaining, "last_ratelimit_limit": limit,
                                  "brand_filtered": int(meta.get("brand_filtered") or 0) + brand_skipped})

        if remaining is not None and remaining <= args.min_remaining:
            stop_reason = "남은 한도 %d (<= %d) 보호" % (remaining, args.min_remaining)
            break
        if calls < args.max_calls:
            time.sleep(args.sleep)

    out = save_state(meta, items, {"per_page": per_page, "last_ratelimit_remaining": remaining, "last_ratelimit_limit": limit,
                                  "brand_filtered": int(meta.get("brand_filtered") or 0) + brand_skipped})
    log("—" * 50)
    log("완료: 호출 %d회 · 새 사진 %d장 · plus 제외 %d · 브랜드 제외 %d · 중복 제외 %d · 이번 총 %d장" % (calls, new_total, plus_skipped, brand_skipped, dup_skipped, len(items)))
    log("남은 한도(X-Ratelimit-Remaining): %s / %s%s" % (remaining, limit, (" · " + stop_reason) if stop_reason else ""))
    summarize(out, items)
    return 0


if __name__ == "__main__":
    sys.exit(main())
