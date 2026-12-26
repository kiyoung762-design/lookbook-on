# 룩북ON (LOOKBOOK ON) v3 — 실루엣 · 컬러 · 무드 레퍼런스

**패션·스타일 레퍼런스 무드보드** — AI 오리지널 104장 + Unsplash 인물·패션 화보 1,583장 + 세계 CC0 명화 16,671점을
핀터레스트처럼 흐르는 벽돌(메이슨리) 피드로 감상하는 웹앱입니다. (다온소프트)

- 라이브: https://kiyoung762-design.github.io/lookbook-on/
- 저장소: https://github.com/kiyoung762-design/lookbook-on

## 4대 분류 (상단 탭)

| 탭 | 내용 | 개수 | 출처 표기 |
|---|---|---|---|
| **전체** | 세 세계를 섞은 믹스 피드 (AI 오리지널 → 인물·패션 화보 → 세계 명화) | 18,358 | 카드 하단 캡션 줄 |
| **✨ AI 오리지널** | 자체 제작 41장 + 기영님 제공 Gemini AI Original 63장 | 104 | `✨ AI Original · 룩북ON` / `✦ Gemini AI Original` (원본 ✦ 표식 유지) |
| **📸 인물·패션 화보** | Unsplash 공식 API 고화질 인물·패션·스트릿 화보 | 1,583 | 카드 `📷 {작가} · Unsplash` · 상세 `Photo by {작가} on Unsplash` (작가 프로필 링크 + Unsplash 링크, utm) |
| **🏛️ 세계 명화** | The Met · Cleveland Museum of Art CC0 오픈 액세스 | 16,671 | 카드 `🏛 Cleveland Museum of Art · CC0 · {작가|작자 미상}` · 상세 라이선스/소장처/작가/원문 페이지 링크 |

### 보조 필터 (탭 아래 칩)

- 카테고리: `패션` · `스트릿` · `인물` · `뷰티` · `무드` · `캐릭터·일러스트` · `한복·전통` · `명화·아트` · `건축` (탭에 맞는 것만 표시)
- 실전 무드 태그: `미니멀` · `아우터·겨울` · `리조트·여름` (전체 · AI 오리지널 · 인물·패션 화보 탭)
- 시즌(봄/여름/가을/겨울/올시즌) · 컬러 도트 11색 — AI 오리지널 + Unsplash 화보에 적용
- 검색 · 셔플 · 슬라이드쇼 · 📌 내 보드 · KO/EN/JA · 라이트/다크 · PWA

## Unsplash 인물·패션 화보 (v3 신규)

- **공식 API**: `https://api.unsplash.com/search/photos` (Demo 한도 50회/시간, `per_page=30`).
- **핫링크**: 이미지는 저장소에 복사하지 않고 API가 준 `images.unsplash.com` CDN URL(`urls.small` 피드 / `urls.regular` 상세)을 `<img>`에 그대로 연결합니다.
- **출처 표기**: 상세 모달에 `Photo by {user.name} on Unsplash` 문구 + 작가 프로필 링크 + Unsplash 링크가 **모두** `utm_source=lookbook_on&utm_medium=referral`, `target="_blank"`, `rel="noopener noreferrer"`로 들어갑니다. 피드 카드 하단에도 `📷 {작가} · Unsplash` 캡션 줄이 항상 보입니다. `links.download_location`은 키 없이 호출하면 401이므로 정적 사이트에서 호출하지 않습니다(상세의 "↗ Unsplash 원본 보기" 외부 링크로 대체).
- **유료 제외**: `plus === true` / `premium === true` / URL에 `plus.unsplash.com`이 있는 사진은 전량 제외.
- **명품 브랜드 제외 필터**: 제목·설명·슬러그에 브랜드명(샤넬·구찌·루이비통·에르메스·프라다·디올·발렌시아가·버버리·펜디·셀린느·생로랑·롤렉스·까르띠에·나이키·아디다스 등)이 보이면 수집/병합 시 제외합니다. 1차 수집분에서 17장을 걸러냈고, UI에는 특정 브랜드명 대신 `미니멀` · `아우터·겨울` · `리조트·여름` 같은 일반 무드 표현만 씁니다.
- **분포 (1,583장)**: 패션 520 · 스트릿 345 · 인물 340 · 뷰티 215 · 무드 163.
  무드 태그(중복 허용): 미니멀 107 · 아우터·겨울 307 · 리조트·여름 335.
- **데이터 구조**: `data/unsplash_meta.json`(인덱스: 총수·샤드 목록·카테고리 분포·쿼리 커서) + `data/unsplash_001.json` ~ `data/unsplash_008.json`(200장 단위 샤드). 프론트엔드는 `js/unsplash.js`가 메타 → 샤드를 병렬 로드합니다. 이미지 핫링크 실패 시 상세용(regular)으로 한 번 자동 재시도합니다.

### 수집 스크립트 — 매일 새벽 자동 누적용

```bash
# 금고의 UNSPLASH_ACCESS_KEY 를 환경변수로 받아 실행 (키는 출력·저장하지 않음)
UNSPLASH_ACCESS_KEY="$UNSPLASH_ACCESS_KEY" python3 lookbook-on/scripts/fetch_unsplash.py
#   기본값: --max-calls 42 --per-page 30 --min-remaining 5
#   X-Ratelimit-Remaining 이 5 이하가 되면 즉시 중단한다.

python3 lookbook-on/scripts/fetch_unsplash.py --summary       # API 호출 없이 현황만
python3 lookbook-on/scripts/fetch_unsplash.py --purge-brands  # 기존 데이터에 브랜드 필터 재적용
```

- 재실행할 때마다 기존 샤드 ID를 불러와 **중복을 제거하고 병합**하며, 쿼리별 페이지 커서(`meta.queries[].page`)가 남아 다음 페이지부터 이어서 누적합니다.
- 새 사진은 같은 브랜드 필터 · 유료 제외 · `styles`(미니멀/아우터/리조트) 태그 · 4색 팔레트 · 컬러 키 매핑을 거쳐 샤드에 다시 쓰입니다.
- 쿼리 56개(패션·스트릿·인물·뷰티·무드)를 페이지 커서가 작은 순서대로 라운드로빈 호출합니다.

## AI 오리지널 104장 (v2 유지)

- 자체 제작 41장 + 기영님이 Gemini로 생성해 보내 주신 63장(l42~l104).
- 상세 모달에 `✨ AI Original · 룩북ON` 또는 `✦ Gemini AI Original` 출처 표기가 들어가며, 이미지의 ✦ 표식은 지우거나 크롭하지 않았습니다.

## 세계 명화 16,671점 (CC0)

| 소스 | 라이선스 | 점수 | 비고 |
|---|---|---|---|
| Cleveland Museum of Art (CMA) | CC0 1.0 | 16,639 | `openaccess-api.clevelandart.org` |
| The Metropolitan Museum of Art (The Met) | CC0 1.0 | 32 | `collectionapi.metmuseum.org` |
| **합계** | | **16,671** | |

- 피드 카드: `🏛 Cleveland Museum of Art · CC0 · {작가}` (작가 미상은 `작자 미상`), 소장처는 원문 페이지로 링크.
- 상세 모달: 라이선스(`Public Domain · CC0 1.0`) · 출처(소장처 + CC0) · 작가 · 재료·분류 · `🏛 원문 페이지 보기` 링크.

## 구조

```
index.html            앱 셸 (4대 분류 탭 · 보조 필터 · Unsplash 스트립 · 상세 출처 박스)
css/app.css           웜 아이보리 매거진 테마 + v3 출처 캡션/상세 스타일
js/looks-data.js      AI 오리지널 104장 메타데이터 (제목·캡션·태그 KO/EN/JA, 팔레트, 카테고리·시즌·컬러·비율)
js/archive.js         세계 CC0 명화 로더 (manifest → 미리보기 90 → 소스 인덱스)
js/unsplash.js        Unsplash 화보 로더 (meta → 샤드 병렬 로드)
js/i18n.js            KO / EN / JA 문구
js/app.js             4탭 · 필터(카테고리/무드/시즌/컬러) · 메이슨리 · 무한 스크롤 · 출처 캡션 · 상세 모달 · 내 보드 · 슬라이드쇼
data/archive/         manifest.json · cma.json · met.json (메타데이터만, 이미지 URL은 템플릿 조립)
data/unsplash_*.json  Unsplash 화보 메타데이터 샤드 + meta 인덱스 (이미지 미포함)
scripts/fetch_unsplash.py  Unsplash 수집·병합·브랜드 필터·스타일 태그 스크립트 (환경변수 UNSPLASH_ACCESS_KEY)
assets/looks/         AI 오리지널 원본 webp 104장 (l01~l104) · t/ 썸네일(가로 560)
icons/                PWA·파비콘 아이콘 8종
manifest.json · sw.js sw.js v3: lookbookon-shell-v3 (앱 껍데기 + AI 104장, 아카이브·Unsplash JSON은 네트워크 우선)
tools/verify.py       Playwright 전 기능 검증 (모바일 390×844 · 데스크톱 1280×720) + 스크린샷
```

## 로컬 실행

```bash
python3 -m http.server 8000 --directory lookbook-on
# http://localhost:8000
```

## 검증 (Playwright)

```bash
LD_LIBRARY_PATH=$PWD/.sysroot/root/usr/lib/x86_64-linux-gnu python3 lookbook-on/tools/verify.py
# 라이브 검증
LD_LIBRARY_PATH=$PWD/.sysroot/root/usr/lib/x86_64-linux-gnu python3 lookbook-on/tools/verify.py https://kiyoung762-design.github.io/lookbook-on/
```

검증 항목에는 4대 분류 탭 · Unsplash 1,583장 무한 스크롤 · 명품 브랜드명 0건 · 세 분류 각각의 카드/상세 출처 텍스트와 외부 링크(href·`utm_source=lookbook_on`·`rel="noopener noreferrer"`) ·
팔레트 HEX 원클릭 복사 · 내 보드 저장 · 모바일/데스크톱 콘솔·페이지 에러 0 · 오버플로 0 · 저장소 전체 API 키 문자열 0건이 포함됩니다.

검증 스크린샷: `downloads/lookbook_v3_unsplash_m.png` · `lookbook_v3_detail_m.png` · `lookbook_v3_d.png`

배포: `main` 소스 → `gh-pages` 브랜치 → GitHub Pages.
