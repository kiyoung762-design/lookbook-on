# 룩북ON (LOOKBOOK ON) v2

**AI 오리지널 화보 · 캐릭터 일러스트 104점 + 세계 CC0 아카이브 16,671점을 흐르는 핀 위에** — 다온소프트

패션 · 한복 · 스트릿 · 아트 · 건축에 **캐릭터·일러스트**를 더한 6개 카테고리,
**100% AI 오리지널 화보·일러스트 104장**과 **The Met · Cleveland Museum of Art가 CC0(퍼블릭 도메인)으로 공개한 16,671점**을
핀터레스트처럼 흐르는 벽돌(메이슨리) 피드로 감상하는 웹앱입니다.

- 라이브: https://kiyoung762-design.github.io/lookbook-on/
- 저장소: https://github.com/kiyoung762-design/lookbook-on

## v2의 핵심

- **세 가지 모드** — `전체`(AI 오리지널 → 세계 아카이브) · `✨ AI 오리지널`(104) · `🏛 세계 아카이브`(16,671)
- **이미지 1만 장을 저장소에 넣지 않는다** — 미술관 공식 오픈 액세스 API가 제공하는 이미지 CDN을 직접 불러오고,
  저장소에는 가벼운 메타데이터 인덱스 `data/archive/*.json`(약 2.8MB)만 둔다.
- **저작권 클린** — 아카이브는 `share_license_status = CC0` / `isPublicDomain = true` 작품만. 상세 모달에
  `Public Domain · CC0 1.0` 라이선스 배지, 출처 미술관, 원천 페이지 링크 표기.
- **무한 스크롤** — `IntersectionObserver`(1,500px 앞당김) + `더 보기` 버튼, 24장씩 추가 렌더.
- **깨진 이미지 0** — 로드 실패한 카드는 자동 숨김, 상세 이미지는 썸네일로 폴백.
- **AI 오리지널 104장** — 자체 제작 41장(기존 화보 21 + 신작 20: 캐릭터 일러스트 10·새 화보 10) + 기영님이 Gemini로 생성해 보내 주신 63장(l42~l104: 캐릭터 일러스트 40 + 리조트·서울 패션·스트릿 룩 23). 보내 주신 63장은 원본 JPG(`/workspace/assets/lookbook_raw/l42.jpg ~ l104.jpg`)와 webp 모두 ✦ 표식을 지우거나 크롭하지 않고 그대로 두었고, 제목·캡션·태그에 `Gemini AI Original` 출처를 투명하게 표기한다.
- 기존 기능 그대로 — 메이슨리, 카테고리/시즌/컬러/검색/셔플, 상세 모달(확대·이전/다음·비슷한 무드·저장),
  `📌 내 보드`(v1 localStorage `lookbookon.boards.v1` 그대로 호환, 아카이브 작품도 저장 가능), `▶ 슬라이드쇼`, KO/EN/JA, 라이트/다크, PWA(`sw.js` `lookbookon-shell-v2`).

## 아카이브 소스 (실측)

| 소스 | 라이선스 | 인덱스 점수 | 비고 |
|---|---|---|---|
| Cleveland Museum of Art (CMA) | CC0 1.0 | 16,639 | `openaccess-api.clevelandart.org` · `web`(748~1250px) / `print`(원본) |
| The Metropolitan Museum of Art (The Met) | CC0 1.0 | 32 | `collectionapi.metmuseum.org` v1.1 + objects · Costume Institute 중심 |
| **합계** | | **16,671** | |

카테고리 분포(아카이브): 명화·아트 5,087 · 한복·동양 4,577 · 캐릭터·일러스트 4,428 · 패션 1,485(+메트 32) · 스트릿 658 · 건축 404.

> 제작 메모: Art Institute of Chicago(AIC) API는 CC0 6,621점의 메타데이터를 확보했으나,
> `www.artic.edu` IIIF 이미지가 Cloudflare 봇 챌린지로 크로스오리진 `<img>` 임베드를 차단해
> (`ERR_BLOCKED_BY_RESPONSE` / 챌린지 페이지) 엑박 없음 원칙에 따라 연동에서 제외했습니다.
> The Met Open Access API는 `v1/search`가 2026-10-01 폐지되어 `v1.1/search`(departmentId·offset·limit)를 사용하며,
> 짧은 시간에 대량 호출하면 Incapsula가 403으로 차단해 32점만 확보했습니다. (자세한 내용은 `tmp/lookbook_archive/build_archive.py`)

## 구조

```
index.html            앱 셸 (모드 탭 · 아카이브 스트립 · 더 보기 · 상세 아카이브 박스)
css/app.css           웜 아이보리 매거진 테마 + v2 스타일
js/looks-data.js      AI 오리지널 104장 메타데이터 (제목·캡션·태그 KO/EN/JA, 팔레트, 카테고리·시즌·컬러·비율)
js/archive.js         세계 CC0 아카이브 로더 (manifest → 미리보기 90 → 소스 인덱스 2종)
js/i18n.js            KO / EN / JA 문구
js/app.js             모드·필터·메이슨리·무한 스크롤·상세 모달·비슷한 작품·내 보드·슬라이드쇼
data/archive/         manifest.json · cma.json · met.json (메타데이터만, 이미지 URL은 템플릿 조립)
assets/looks/         AI 오리지널 원본 webp 104장 (l01~l104) · t/ 썸네일(가로 560)
icons/                PWA·파비콘 아이콘 8종
og-cover.jpg          1200×630 OG 커버
manifest.json · sw.js sw.js v2: lookbookon-shell-v2 (앱 껍데기 + AI 104장, 아카이브 JSON은 네트워크 우선)
tools/verify.py       Playwright 전 기능 검증 (모바일 390×844 · 데스크톱 1280×720) + 스크린샷 4장
```

원본 PNG는 저장소 밖 `/workspace/assets/lookbook_raw/l22.png ~ l41.png`에 보관.

## AI 오리지널 104장

| 카테고리 | 장수 | 작품 |
|---|---|---|
| 캐릭터·일러스트 (character) | 50 | l22~l31 자체 신작 10 (달빛 정원의 수채화 소녀 · 봄 한복 소녀 · 창가의 카페 · 별빛 요정 마법사 · 숲속 동물 친구들 · 은행나무 가을 길 · 눈 내리는 소나무 숲 · 여름 바다 · 책방의 독서 소녀 · 안개 숲의 수채화 정령) + l42~l81 기영님 제공 Gemini 작품 40 (여름 밤축제의 불꽃놀이 · 창가의 오후 고전 독서 · LP 방의 통기타 오후 · 비 오는 파리 빨간 베레모 · 심해의 해파리 왈츠 · 눈 오는 한옥의 등불 · 유리 돔 온실의 식물학자 · 크루아상의 아침 · 노을 해변 서핑보드 · 햇살 아틀리에의 화가 · 핑크 니트와 아기 고양이 · 딸기 케이크 카페 · 들길 자전거 · 빗속 수국과 개구리 우산 · 놀이공원 솜사탕 · 딸기 우유 피크닉 · 다꾸 책상과 고양이 · 단풍 숲 곰돌이 귀마개 · 별밤 캠핑 · 눈 오는 밤 붕어빵 · 초록 숲 비눗방울 · 햇살 온실의 작은 정원 · 곰인형과 잠든 고양이 · 눈 오는 밤 아이스링크 · 꽃 들판 시냇가 스케치 · 파스텔 풍선 해변 산책 · 야시장 어묵과 떡볶이 · 크리스마스 진저브레드 · 단풍 창가의 서재 · 벚꽃 고궁 봄밤 한복 · 여름 바캉스 10종) |
| 패션 (fashion) | 25 | l01~l04 + l32·l33 자체 신작 + l82~l96 리조트 패션 15 + l98·l99·l101·l104 서울 데일리·오피스·루프탑 룩 4 (모두 Gemini AI Original) |
| 한복 (hanbok) | 6 | l05~l08 + l34 단청 아래 봄 한복 · l35 연못가 부채, 여름 한복 |
| 스트릿 (street) | 10 | l09~l12 + l36 비 오는 골목 레인코트 · l37 뮤럴 벽 데님 + l97 성수 차콜 블레이저 · l100 DDP 브라운 레더 · l102 한강 노을 데님 · l103 을지로 스웨이드 (l97~l103은 Gemini AI Original) |
| 아트 (art) | 6 | l13~l16 + l38 금빛 흐름, 울트라마린 · l39 조각과 그림자의 갤러리 |
| 건축 (arch) | 7 | l17~l21 + l40 사막의 흰 파빌리온 · l41 붉은 벽돌 아케이드 |

모든 AI 화보·일러스트는 이미지 생성 모델로 새로 만든 오리지널이며 기존 캐릭터·작품을 모방하지 않았습니다.
모든 이미지는 건전한 패션·아트·건축·일러스트 에디토리얼입니다.

## 로컬 실행

```bash
python3 -m http.server 8000 --directory lookbook-on
# http://localhost:8000
```

## 검증 (Playwright 51개 체크)

```bash
LD_LIBRARY_PATH=$PWD/.sysroot/root/usr/lib/x86_64-linux-gnu python3 lookbook-on/tools/verify.py
# 라이브 검증
LD_LIBRARY_PATH=$PWD/.sysroot/root/usr/lib/x86_64-linux-gnu python3 lookbook-on/tools/verify.py https://kiyoung762-design.github.io/lookbook-on/
```

검증 스크린샷: `downloads/lookbook_v2_ai_chars_m.png` · `lookbook_v2_archive_m.png` · `lookbook_v2_detail_m.png` · `lookbook_v2_d.png`

배포: `main` 소스 → `gh-pages` 브랜치 → GitHub Pages.
