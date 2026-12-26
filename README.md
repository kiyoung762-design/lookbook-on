# 룩북ON (LOOKBOOK ON)

**핀터레스트식 AI 오리지널 화보 매거진** — 다온소프트

패션 · 한복 · 스트릿 · 아트 · 건축 5개 카테고리의 **100% AI 오리지널 에디토리얼 화보 21장**을
흐르는 벽돌(메이슨리) 피드로 감상하는 웹앱입니다.

- 라이브: https://kiyoung762-design.github.io/lookbook-on/
- 저장소: https://github.com/kiyoung762-design/lookbook-on

## 핵심 기능

- **메이슨리 피드** — 모바일 2열 · 태블릿 3열 · 데스크톱 4~5열, 3:4·2:3·1:1·4:3 비율이 맞물려 흐르는 핀터레스트 레이아웃
- **필터 & 검색** — 카테고리(전체·패션·한복·스트릿·아트·건축), 시즌(봄·여름·가을·겨울·올시즌), 컬러 도트 11종, 키워드 검색(제목·캡션·태그), 🎲 셔플
- **화보 상세 모달** — 고화질 원본, 확대 보기(🔍), 에디토리얼 캡션, 컬러 팔레트 4색(HEX 탭 → 복사), 스타일 키워드, 이전/다음 화보
- **비슷한 무드 화보** — 같은 카테고리·시즌·컬러·태그 유사도 점수로 추천 6장
- **📌 내 보드** — 커스텀 보드 생성, 여러 보드에 핀 저장, 보드별 모아 보기·핀 삭제·보드 삭제, `localStorage` 영구 저장
- **⬇ 고화질 이미지 저장** — 원본 webp 다운로드
- **▶ 슬라이드쇼** — 4.5초 자동 전환, 크로스페이드, 진행 바, 일시정지/닫기, 탭으로 다음 화보
- **KO / EN / JA** 언어 전환 · **라이트(웜 아이보리) / 다크** 테마 전환
- **PWA** — `manifest.json`, `sw.js`(오프라인 캐시), 아이콘 8종, OG 커버(`og-cover.jpg`)

## 구조

```
index.html          앱 셸
css/app.css         웜 아이보리 매거진 테마 (라이트/다크 · 반응형)
js/looks-data.js    화보 21장 메타데이터 (제목·캡션·태그 KO/EN/JA, 팔레트, 카테고리·시즌·컬러·비율)
js/i18n.js          KO / EN / JA 문구
js/app.js           필터·메이슨리·상세 모달·비슷한 화보·내 보드·슬라이드쇼
assets/looks/       화보 원본 webp 21장 (l01~l21)
assets/looks/t/     메이슨리용 썸네일 webp 21장 (가로 560)
icons/              PWA·파비콘 아이콘 8종
og-cover.jpg        1200×630 OG 커버
manifest.json · sw.js
tools/verify.py     Playwright 전 기능 검증 (모바일 390×844 · 데스크톱 1280×720)
```

## 화보 구성 (21장)

| 카테고리 | 장수 | 작품 |
|---|---|---|
| 패션 (fashion) | 4 | l01 아이보리 코트 · l02 모노크롬 수트 · l03 카멜 코트 · l04 블러시 스튜디오 |
| 한복 (hanbok) | 4 | l05 한옥 골든아워 · l06 처마 그림자 · l07 달항아리 · l08 궁궐 블루아워 |
| 스트릿 (street) | 4 | l09 성수 크림 니트 · l10 도쿄 네온비 · l11 가을 트렌치 · l12 지중해 린넨 |
| 아트 (art) | 4 | l13 파스텔 거울 · l14 빛의 비 · l15 접힌 유리 · l16 소금호수 문 |
| 건축 (arch) | 5 | l17 콘크리트 · l18 유리 아트리움 · l19 서재 카페 · l20 나선 계단 · l21 베드룸 |

비율: 3:4 ×5 · 2:3 ×5 · 1:1 ×5 · 4:3 ×5 · 2:3(l21 3:4) — 시즌: 봄 4 · 여름 3 · 가을 5 · 겨울 5 · 올시즌 4.

모든 화보는 이미지 생성 모델로 새로 만든 오리지널 결과물이며 외부 사진·저작물을 사용하지 않았습니다.
모든 이미지는 건전한 패션·아트·건축 에디토리얼입니다.

## 로컬 실행

```bash
python3 -m http.server 8000 --directory lookbook-on
# http://localhost:8000
```

## 검증

```bash
LD_LIBRARY_PATH=$PWD/.sysroot/root/usr/lib/x86_64-linux-gnu python3 lookbook-on/tools/verify.py
# 라이브 검증
LD_LIBRARY_PATH=$PWD/.sysroot/root/usr/lib/x86_64-linux-gnu python3 lookbook-on/tools/verify.py https://kiyoung762-design.github.io/lookbook-on/
```

배포: `main` 소스 → `gh-pages` 브랜치 → GitHub Pages.
