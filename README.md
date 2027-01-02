# 룩북ON (LOOKBOOK ON) v45 — 실루엣 · 컬러 · 무드 레퍼런스

**인물 · 일러스트 · 패션 화보 레퍼런스 무드보드** — AI 오리지널 1745장 + Unsplash 인물·패션 화보 19,004장(합계 20,749장)을
핀터레스트처럼 흐르는 벽돌(메이슨리) 피드로 감상하는 웹앱입니다. (다온소프트)

- 라이브: https://kiyoung762-design.github.io/lookbook-on/
- 저장소: https://github.com/kiyoung762-design/lookbook-on

> v4(2026-12-27): v3까지 함께 있던 16,671점의 외부 오픈 컬렉션 데이터와 전용 로더·스크립트를 전부 삭제하고,
> 인물·일러스트·패션 화보만 남기는 3탭 구조로 정리했습니다.
>
> v5(2026-12-27): "사진이 안 나온다" 제보를 근본 수정했습니다 — 서비스 워커 v5(`lookbookon-shell-v5`):
> 앱 껍데기만 프리캐시(이미지 226장 27MB addAll 루프 제거 → 약 0.1초 설치) · activate 때 옛 캐시(v1~v4) 전부 삭제 +
> 구버전 캐시가 있던 기기는 새 껍데기로 자동 새로고침 · HTML/JS/CSS/JSON 네트워크 우선(`ignoreSearch` 제거) ·
> `assets/looks/*` 캐시 우선 · 외부 CDN(images.unsplash.com 등) 직접 로드. 자산 `?v=5`, 첫 화면 상위 12장은 `loading="eager"` 즉시 로드.
>
> v6(2026-12-27): **`[산이]` 메일 200장 + 채팅 대기 Gemini 57장 = 257장 일괄 수록** — `AI 오리지널` 113 → **370장**, 전체 3,321 → **3,578장**.
> 사진은 원본 864×1152 그대로 `webp`(평균 140KB) + 썸네일 560px(평균 64KB)로만 변환했고 크롭·워터마크 제거는 하지 않았습니다.
> 출처 표기는 3종: `✨ AI Original · 룩북ON`(자체 41) / `✦ Gemini AI Original`(기존 72 + 채팅 57 = 129) / `✦ AI Original · 산이`(메일 200 — 메일 본문에 생성 모델 표기가 없어 제공처만 표기).
> `sw.js` 캐시 `lookbookon-shell-v6`, 자산 `?v=6`.
>
> 2026-12-27 한국 여성 화보: 1차(10시) **+687장** → 2차(12시) **+650장** → 3차(14시 45회 **+525장** + 15시 리셋 후 12회 **+184장**) — 누적 **+2,046장**(2,000장 목표 달성) · Unsplash 2,521 → **4,567장**, 전체 3,578 → **4,947장**.
>
> v7(2026-12-27): **`멋진 남성 일러스트 10장` 메일 10장 추가** — `AI 오리지널` 370 → **380장**, 전체 4,228 → **4,238장**.
> 메일(`1a2b57b5ea6cf5c6`, 12:11)의 첨부 10장을 원본 864×1152 그대로 `webp` + 썸네일 560px로만 변환해 `l371~l380`(`character`)에 추가했습니다. SHA-256/dHash 중복 0 · 크롭·표식 제거 0(우하단 ✦ 표식 유지).
> 메일 본문에 생성 모델 표기가 없어 `✦ AI Original · 산이`로 투명하게 표기합니다. `sw.js` 캐시 `lookbookon-shell-v7`, 자산 `?v=7`. (→ v8에서 `✨ AI Original · 룩북ON`으로 통일)
>
> v8(2026-12-27): **AI 오리지널 표기 통일** — 「산이」로 표기하던 메일 유래 210장(l114~l313 + l371~l380)을 자체 제작 41장과 같은 `✨ AI Original · 룩북ON`으로 일괄 통일했습니다(기영님 "산이도 내 AI라 룩북이라고 바꿔줘"). 표기는 2종: `✨ AI Original · 룩북ON`(251 = 자체 41 + 메일 유래 210) / `✦ Gemini AI Original`(129) = 380장. `sw.js` 캐시 `lookbookon-shell-v8`, 자산 `?v=8`.
>
> v9(2026-12-27): **스크롤 내리고 다른 것 고르면 자동 맨 위부터** — 기영님 실기기 피드백 "룩북 스크롤 내리고다른거선택하면 자동 위부터 보이게". 메인 탭(전체 / AI 오리지널 / 인물·패션 화보) · 카테고리 · 무드 · 시즌 · 컬러 · 검색 입력/확정/지우기 · 필터 초기화 · 셔플 · 내 보드 열기/닫기 · 로고(홈) · 언어 전환에서 `window.scrollTo({ top: 0, behavior: 'instant' })`(구형 폴백 `window.scrollTo(0, 0)`)로 CSS `scroll-behavior:smooth` 애니메이션 없이 즉시 맨 위로. 상세 모달 열기·닫기, 핀 저장, 「더 보기」·무한 스크롤 추가 로드는 스크롤 위치를 그대로 둡니다. `sw.js` 캐시 `lookbookon-shell-v9`, 자산 `?v=9`.
>
> v10(2026-12-27): **`[산이] 멋진 남자 일러스트 1~10번` 메일 10장 추가** — `AI 오리지널` 380 → **390장**, 전체 4,947 → **4,957장**.
> 메일(`1a2b68bc756121ea`, 17:09)의 첨부 10장을 원본 864×1152 그대로 `webp` + 썸네일 560px로만 변환해 `l381~l390`(`character`)에 추가했습니다. SHA-256/dHash 중복 0 · 크롭·표식 제거 0. 제작 표기는 통일 규칙대로 모두 `✨ AI Original · 룩북ON`(「산이」 표기 없음). `sw.js` 캐시 `lookbookon-shell-v10`, 자산 `?v=10`.
>
> 2026-12-28 06:10 매일 자동 수집 1회차: 42회 호출 **+1,117장**(중복 135 제외 · 브랜드 8 제외 · plus 0) — Unsplash 4,567 → **5,684장**, 전체 4,957 → **6,074장**. 남은 한도 8/50.
>
> 2026-12-28 07:15 매일 자동 수집 2회차: 42회 호출 **+980장**(중복 267 제외 · 브랜드 13 제외 · plus 0) — Unsplash 5,684 → **6,664장**, 전체 6,074 → **7,054장**. 남은 한도 8/50.
>
> v11(2026-12-28): **4×5 일러스트 그리드(20명) → 개별 20장 정밀 크롭·고화질 업스케일 추가** — `AI 오리지널` 390 → **410장**, 전체 7,054 → **7,074장**.
> 원본 `copyImage-fc762d1646bc4ae2b0263b300d99b455.jpg`(864×1152)의 흰색 그리드 구분선을 픽셀 단위로 감지해 4열×5행 **20패널**(212~213×226~227 · 흰 줄 0px)로 크롭하고, 각 패널을 **4× LANCZOS 업스케일 + UnsharpMask(2.4px·95%·threshold 2)** 로 선명하게 키워 **848~852×904~908**(가로 768px 이상)로 저장했습니다. 원본은 **무손실 WebP(lossless)**(평균 485KB) + 썸네일 560px(평균 37KB), `l391~l410`(`character` 20). 제작 표기 `✨ AI Original · 룩북ON`(「산이」·명품·실존 인물 표기 0). `sw.js` 캐시 `lookbookon-shell-v11`, 자산 `?v=11`.

> v12(2026-12-28): **오늘 밤 메일 5통(55장) 고화질 그대로 추가** — `AI 오리지널` 410 → **465장**, 전체 7,074 → **7,129장**.
> · `단발머리 여자 캐릭터 일러스트 모음 (1/2)·(2/2)` 12+11장 → `l411~l433` (원본 864×1152 그대로 **무손실 WebP** + 썸네일 560px)
> · `여성 연필 스케치 대표 시안 2종` + `추가 제작본 10종` → `l434~l445` (원본 864×1152 그대로 무손실 WebP + 썸네일 560px)
> · `여자 캐릭터 일러스트 스케치 20종 (웹툰용 흑백 선화)` 시트(1152×864) → 테두리 픽셀 감지로 **20패널**(206~207×176~177) 정밀 크롭 + **4× LANCZOS + UnsharpMask(2.4px·95%·threshold 2)** 업스케일(824~828×704~708) · 무손실 WebP → `l446~l465` (시트 라벨 01~20 순서)
> 전부 `character` · 표기 `✨ AI Original · 룩북ON`(「산이」 표기 0) · 중복 0(SHA-256·dHash 대조, 기존 410장 최소 거리 7 — 다른 그림) · 크롭·표식 제거 없음(우하단 ✦ 표식 유지). `sw.js` 캐시 `lookbookon-shell-v12`, 자산 `?v=12`.

> v13(2026-12-29): **매일 새벽 AI 오리지널 20장 추가** — `AI 오리지널` 465 → **485장**, 전체 7,129 → **7,149장**.
> · 캐릭터 일러스트 10장(`character`, l466~l475): 눈 내린 숲 등불 소녀(수채화) · 벚꽃 궁궐 한복 소녀 · 비 오는 카페 창가 · 여름 해안도로 자전거와 수국 · 은방울꽃 들판 수채화 · 가을 숲 동물 친구들 · 눈 오는 창가 서재(고양이) · 별 보는 옥상 망원경 소녀 · 벚꽃 아래 봄 소풍(코기) · 여름밤 반딧불이 들판 — 3:4 6장 · 1:1 1장 · 4:3 2장 · 2:3 1장
> · 화보 10장(l476~l485): `fashion` 2(밀라노 새벽 아이보리 실크 트렌치 3:4 · 스튜디오 모노크롬 블랙 터틀넥과 카멜 코트 1:1) · `hanbok` 2(황혼 궁궐 에메랄드 한복 2:3 · 봄날 담장 아래 벚꽃과 한복 3:4) · `street` 2(비 오는 서울 골목 차콜 블레이저 3:4 · 도쿄 뒷골목 레더 재킷과 데님 4:3) · `art` 2(빛과 유리 세 개의 화병 1:1 · 붉은 실크의 파도 4:3) · `arch` 2(빛과 그림자의 콘크리트 안뜰 4:3 · 유리 천장 아래 나선 계단 2:3)
> · 원본 PNG는 `/workspace/assets/lookbook_raw/`에 보관, 앱에는 **webp q84** 원본 + 썸네일 가로 560px(q80)만 추가 · 4색 HEX 팔레트 · 3개 언어 제목·캡션·태그 5개 · 표기 `✨ AI Original · 룩북ON`(「산이」·Gemini·명품·실존 인물 0 · 텍스트·워터마크·로고 0) · 중복 0. `sw.js` 캐시 `lookbookon-shell-v13`, 자산 `?v=13`.

> v14(2026-12-29 06:33): **매일 자동 수집 1회차 — Unsplash 42회 호출 +880장** — `인물·패션 화보` 6,664 → **7,544장**, 전체 7,149 → **8,029장**.
> · 중복 346 제외 · 명품 브랜드 13 제외(누적 61) · 유료(plus) 0 · 남은 한도 8/50(안전선 중단) · 샤드 001~038(038은 144장)
> · 이번 42회: 한국 여성 p3 12개(`korean girl portrait` ~ `korean woman makeup closeup`) → 기본 패션 p4 18개(`editorial fashion model` ~ `aviation jacket outfit`) → 기본 스트릿 p4 12개(`street style outfit` ~ `korean street style`). 고수율 25~30건, 저수율은 `korean woman makeup look` 3건 · `korean woman makeup closeup` 3건 · `korean makeup woman` 4건 · `seoul street fashion` 2건(9건 중, 소진)
> · 카테고리: 패션 +478(3,248) · 스트릿 +268(1,600) · 인물 +77(1,392) · 뷰티 +57(812) · 무드 492(변동 없음) · 무드 태그 미니멀 710 · 아우터·겨울 1,852 · 리조트·여름 1,727
> · 쿼리 커서: 비완료 107개 = page 2 × 3개 · page 4 × 74개 · page 5 × 30개 · done 4개(`soft glam makeup` · `seoul street fashion woman` · `korean woman coffee shop` · `seoul street fashion`) → 다음 회차는 page 4 나머지 74개부터 이어서. `sw.js` 캐시 `lookbookon-shell-v14`, 자산 `?v=14`.

> v15(2026-12-29 07:34): **매일 자동 수집 2회차 — Unsplash 42회 호출 +835장** — `인물·패션 화보` 7,544 → **8,379장**, 전체 8,029 → **8,864장**.
> · 중복 420 제외 · 명품 브랜드 5 제외(누적 66) · 유료(plus) 0 · 남은 한도 8/50(안전선 중단) · 샤드 001~042(042는 179장)
> · 이번 42회: 기본 인물 p4 12개(`studio portrait lighting` ~ `window light portrait`) → 기본 뷰티 p4 7개(`beauty makeup portrait` ~ `perfume editorial beauty`) → 기본 무드 p4 6개(`dreamy film photography` ~ `soft light aesthetic`) → 한국 여성 p4 17개(`korean woman fashion` ~ `korean fashion editorial`). 고수율 27~30건, 저수율은 `korean woman fashion` 0건 · `korean woman daily outfit` 2건 · `korean chic style` 3건 · `korean outfit woman` 5건 · `korean casual outfit` 6건 · `korean autumn fashion woman` 8건 · `korean winter coat woman` 9건
> · 카테고리: 패션 +199(3,447) · 스트릿 1,600(변동 없음) · 인물 +297(1,689) · 뷰티 +172(984) · 무드 +167(659) · 무드 태그 미니멀 770 · 아우터·겨울 2,010 · 리조트·여름 1,875
> · 쿼리 커서: 비완료 103개 = page 4 × 32개(한국 여성 쿼리 `korean woman outfit idea` ~ `korean woman makeup closeup`) · page 5 × 71개 · done 4개(`soft glam makeup` · `seoul street fashion woman` · `korean woman coffee shop` · `seoul street fashion`) → 다음 회차는 page 4 한국 여성 32개부터 이어서. `sw.js` 캐시 `lookbookon-shell-v15`, 자산 `?v=15`.

> v16(2026-12-29 08:46): **메일 `요청하신 캐릭터 이미지 3장 (상황별, 일본 감성, 한국 한복)` 3장 → 60컷 고화질 크롭·업스케일 추가** — `AI 오리지널` 485 → **545장**, 전체 8,864 → **8,924장**.
> · 3장 모두 864×1152 · 4열×5행 = 20칸 그리드(총 60컷) · 테두리·흰 여백을 픽셀 단위로 감지해 안쪽만 정밀 크롭(테두리·여백 0px) → **4× LANCZOS 업스케일 + UnsharpMask(2.4px·95%·threshold 2)** → **무손실 WebP** 원본(804~852×864~908) + 썸네일 가로 560px(q83)
> · ① 상황별 20컷(l486~l505, `character`) — 카페 창가 안경·커피 · 스탠드 아래 초록 니트 노트 · 비 오는 거리 투명 우산 · 가로수길 스트라이프 티 · 공원 벤치 헤드폰 · 골목 셀카 데님 셔츠 · 버스 정류장 네이비 코트 · 부엌 체크 앞치마 · 딸기 쇼트케이크 · 창가 노트북 · 강아지 산책 · 채소 가게 · 소파 독서 · 터틀넥 머그컵 · 단풍잎 · 아침 러닝 · 도서관 빨간 책 · 전철 회색 후드 · 꽃다발 · 공원 피크닉
> · ② 일본 감성 20컷(l506~l525, `character`) — 벚꽃길 꽃잎 · 초록 전철 건널목 · 자판기 · 바다 보이는 전철 · 강변 자전거 · 멜론소다 플로트 · 붉은 도리이 에마 · 유카타 수박 · 세일러복 골목 · 편의점 아이스바 · 시골 버스 정류장 · 여름 축제 카키고오리 · 라멘 카운터 · 해안도로 · 헌책방 · 노렌 꼬치 · 조용한 골목 원피스 · 수국 계단 카메라 · 노을 강변 · 처마 아래 풍령
> · ③ 한국 한복 20컷(l526~l545, `hanbok`) — 돌담 분홍 한복 벚꽃 · 쪽빛 금박 저고리 · 흰 저고리 꽃바구니 · 눈 내리는 털 달린 붉은 한복 · 노란 저고리 부채 · 고름을 매는 순간 · 한옥 마루 차와 과자 · 연못가 푸른 한복 · 색동 저고리 복주머니 · 안경 현대 한복 · 연두 한복 벚꽃 가지 · 보랏빛 금박 궁궐 · 처마 끝 올려다보기 · 밤 한옥 등불 · 한옥 처마 아이스티 · 병풍 앞 초록 저고리 · 꽃 핀 정원 하늘빛 한복 · 꽃무늬 흰 저고리 검은 치마 · 가을 단풍 노란 치마 · 연보랏빛 저고리
> · 4색 HEX 팔레트(60장 모두 고유) · 3개 언어 제목·캡션·태그 5개 · 표기 `✨ AI Original · 룩북ON`(「산이」·Gemini·명품·실존 인물 0) · 중복 0 · `sw.js` 캐시 `lookbookon-shell-v16`, 자산 `?v=16`. 검증 완료 후 해당 메일(`1a2bf0c220c85657`)은 휴지통으로 이동(기영님 승인).

> v17(2026-12-29): **랜덤으로 열기 — 첫 화면 「오늘의 표지」 랜덤 커버 + 전체 8,924장 랜덤 배치** (기영님 "룩북열면 첨화면부터 단조로운데 렌덤으로 열리게하고 모든사진 렌덤배치").
> · **열 때마다 새 시드(seed)** 로 전체 8,924장(AI 오리지널 545 + Unsplash 8,379)을 **Fisher–Yates 셔플**(`mulberry32` + `fisherYates`) — 방문(새로 진입·새로고침)마다 다른 순서, 🎲 셔플 버튼을 누르면 새 시드로 다시 완전히 섞습니다.
> · 같은 방문(세션) 안에서는 순서를 그대로 유지 — 상세 모달 열기·닫기, 언어 전환, 더 보기·무한 스크롤에서 순서가 튀지 않고, 카테고리·무드·시즌·컬러·탭 전환은 **같은 셔플 순서를 그대로 걸러낸 부분 순서**로 보여 줍니다. 라이트박스 이전(‹)·다음(›)도 화면의 셔플 순서와 일치합니다.
> · **오늘의 표지(히어로) 커버** `#hero` — 도구줄 아래·피드 위에 세로 4:5 커버가 자리하고, 진입·탭 전환·🎲 셔플마다 새 무작위 화보로 바뀝니다. **안전 필터**: 세로 구도(h/w ≥ 1.15) · 폭 800px 이상 · 높이 1000px 이상 고화질만(깨진 사진 `dead` · 유료 `plus` 제외) · **사람·옷이 주인공인 화보만**(AI 오리지널은 `art`·`arch` 제외 / Unsplash는 제목에 person·woman·man·model·portrait·face 등이 없는 풍경·소품과 blurry·abstract·motion blur·time-lapse 제외) → 표지 후보 약 7,700장(Unsplash 7,269 + AI 오리지널 412). Unsplash 표지는 원본(regular 1080) 핫링크, AI 오리지널 표지는 원본 webp. 누르면 그 화보의 상세 모달이 열립니다. 카테고리·검색 필터 중에는 숨고, 필터 초기화·검색어 지우기로 다시 보입니다.
> · 새로고침 직후에는 Unsplash 샤드가 도착하기 전까지 히어로 자리에 스켈레톤(쉬머)을 두고, 도착하면(또는 2.5초 지나면 AI 오리지널에서) 표지를 고릅니다. 같은 표지가 연달아 나오지 않도록 직전 표지(`sessionStorage lookbookon.hero.last`)는 피합니다.
> · `sw.js` 캐시 `lookbookon-shell-v17`, 자산 `?v=17`, SW 등록 `sw.js?v=17`.

> v18(2026-12-29 21:45): **Unsplash 10,000장 돌파 수집 1회차 — 45회 호출 +740장** — `인물·패션 화보` 8,379 → **9,119장**, 전체 8,924 → **9,664장** (기영님 "화보링크 달리자" → "만장").
> · 중복 609 제외 · 명품 브랜드 1 제외(누적 67) · 유료(plus) 0 · API 45회 · 남은 한도 5/50(안전선 중단) · 샤드 001~046(046은 119장)
> · 이번 45회: 한국 여성 p4 32개(`korean woman outfit idea` ~ `korean woman makeup closeup`) → 기본 패션 p5 13개(`editorial fashion model` ~ `luxury fashion model`). 고수율 20~30건(`tailored suit fashion` 30 · `autumn knitwear fashion` 28 · `summer resort fashion` 28 · `monochrome fashion look` 28 · `korean woman cafe portrait` 27), 저수율은 `korean woman outfit idea` 1건 · `korean woman street style` 2건 · `korean woman makeup closeup` 3건 · `korean woman makeup look` 4건 · `korean street fashion woman` 6건
> · 카테고리: 패션 +461(3,908) · 스트릿 +106(1,706) · 인물 +111(1,800) · 뷰티 +62(1,046) · 무드 659(변동 없음) · 무드 태그 미니멀 853 · 아우터·겨울 2,238 · 리조트·여름 2,080
> · 쿼리 커서: 비완료 103개 = page 2 × 3개 · page 5 × 91개 · page 6 × 13개 · done 4개 → 다음 회차는 page 5 나머지부터. 남은 한도 리셋(22:45) 직후 2회차(+336장 이상 → 10,000장 돌파)는 정기 실행(`scheduled-actions/📸-룩북on-unsplash-화보-수집`)에서 이어서. `sw.js` 캐시 `lookbookon-shell-v18`, 자산 `?v=18`.

> v19(2026-12-29 밤): **`[산이]` 메일 20통 184장 자동 수집·최적화 추가** — `AI 오리지널` 545 → **729장**(룩북ON 600 + Gemini 129), 전체 9,664 → **9,848장**.
> · 훈남 실사 182장(l546~l727: 51~60 · 81~252, 61~80은 미발송) + 화보 톤 실사 여성 2장(l728~l729: 51~52) = 184장 · GIF 0 · 손상 0 · 중복(SHA·지각) 0 · 기존 545장과 지각 중복 0
> · 원본 PNG 864×1152 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB) 원본 184장 24.72MB(평균 137.5KB, 75~179KB) + 썸네일 560px 184장 7.36MB(평균 41KB) = 31.9MB — GitHub Pages 800MB 안전선 여유 유지
> · 카테고리: `fashion` 155 · `street` 27 · `hanbok` 2 (한복 2 = 전통 궁술 l628 · 다도 l719, 실제 순번 기준) · 시즌: all 62 · winter 51 · summer 38 · autumn 29 · spring 4 · 4색 HEX 팔레트 184개 전부 고유 · 3개 언어 제목·캡션·태그 5개
> · 표기 `✨ AI Original · 룩북ON` (「산이」·Gemini 0) · `sw.js` 캐시 `lookbookon-shell-v19`, 자산 `?v=19`. 원본 메일 20통은 라이브 HTTP 200 검증 통과 직후 휴지통 정리 · `state/mail.json` seen_ids 기록.

> v20(2026-12-29 22:45): **Unsplash 10,000장 돌파 정기 수집 2회차 — 42회 호출 +1,014장** — `인물·패션 화보` 9,119 → **10,133장**(Unsplash 단독 10,000장 돌파), `AI 오리지널` 729장 그대로, 전체 9,848 → **10,862장**.
> · 중복 229 제외 · 명품 브랜드 17 제외(누적 84) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~051(046은 119→200장, 051은 133장)
> · 이번 42회: 기본 패션 p5 5개(`bohemian summer dress` ~ `aviation jacket outfit`) → 스트릿 p5 11개(`street style outfit` ~ `korean street style`) → 인물 p5 12개(`studio portrait lighting` ~ `window light portrait`) → 뷰티 p5 7개(`beauty makeup portrait` ~ `perfume editorial beauty`) → 무드 p5 6개(`dreamy film photography` ~ `soft light aesthetic`) → 한국 여성 `korean woman fashion` p5 1개(2건). 고수율 27~30건 다수, 저수율은 `korean woman fashion` 2건 · `korean fashion portrait` 6건 · `korean street style` 10건 · `street style outfit` 14건
> · 카테고리: 패션 +136(4,044) · 스트릿 +257(1,963) · 인물 +282(2,082) · 뷰티 +175(1,221) · 무드 +164(823) · 무드 태그 미니멀 961 · 아우터·겨울 2,402 · 리조트·여름 2,284
> · 쿼리 커서: 비완료 107개 = page 2 × 3개 · page 5 × 49개 · page 6 × 55개 · done 4개 → 다음 회차는 page 5 나머지 49개부터. `sw.js` 캐시 `lookbookon-shell-v20`, 자산 `?v=20`.

> v21(2026-12-29 23:18): **`[산이]` 메일 7통 70장 자동 수집 추가** — `AI 오리지널` 729 → **799장**(룩북ON 670 + Gemini 129), 전체 10,862 → **10,932장**.
> · `[산이] 훈남 실사 사진` 1~50 · 61~80(70장 — 지난 20통 회차의 51~60과 이어져 1~252번 완성) · GIF 0 · 손상 0 · 중복(SHA·지각) 0 · 기존 729장과 지각 중복 0
> · 원본 PNG 864×1152 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB) 원본 70장 9.33MB(평균 136.7KB) + 썸네일 560px 70장 2.86MB = 12.19MB — GitHub Pages 800MB 안전선 여유 유지
> · 카테고리: `fashion` 41 · `street` 26 · `hanbok` 3(한옥 담장·문 l735 · l739 · l752) · 시즌: all 21 · autumn 21 · summer 15 · winter 12 · spring 1 · 4색 HEX 팔레트 70개 전부 고유 · 3개 언어 제목·캡션·태그 5개
> · 표기 `✨ AI Original · 룩북ON` (「산이」·Gemini 0) · `sw.js` 캐시 `lookbookon-shell-v21`, 자산 `?v=21`. 원본 메일 7통은 라이브 HTTP 200 검증 통과 직후 휴지통 정리 · `state/mail.json` seen_ids 기록.

> v22(2026-12-29 23:45): **Unsplash 정기 수집(매시간) — 42회 호출 +513장** — `인물·패션 화보` 10,133 → **10,646장**, `AI 오리지널` 799장 그대로, 전체 10,932 → **11,445장**.
> · 중복 717 제외 · 명품 브랜드 0 제외(누적 84) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~054(051은 133→200장, 052~054 신규 · 054는 46장)
> · 이번 42회: 한국 여성 쿼리 p5 42개 연속(`korean woman daily outfit` ~ `korean makeup portrait`). 고수율 `korean woman cafe portrait` 28 · `k-fashion lookbook` 26 · `korean woman city street` 24 · `korean woman hanbok modern` 23, 저수율 `korean woman outfit idea` 0건 · `korean woman closeup portrait` 0건(소진) · `korean woman street style` 2건
> · 카테고리: 패션 +307(4,351) · 스트릿 +107(2,070) · 인물 +92(2,174) · 뷰티 +7(1,228) · 무드 +0(823) · 무드 태그 미니멀 987 · 아우터·겨울 2,578 · 리조트·여름 2,396
> · 쿼리 커서: 비완료 107개 = page 2 × 3개 · page 5 × 7개 · page 6 × 97개 → 다음 회차는 page 5 나머지 7개부터. `sw.js` 캐시 `lookbookon-shell-v22`, 자산 `?v=22`.

> v23(2026-12-30 02:45): **Unsplash 정기 수집(매시간) — 42회 호출 +875장** — `인물·패션 화보` 10,646 → **11,521장**, `AI 오리지널` 799장 그대로, 전체 11,445 → **12,320장**.
> · 중복 372 제외 · 명품 브랜드 13 제외(누적 97) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~058(054는 46→200장 · 055~058 신규 · 058은 121장)
> · 이번 42회: 한국 여성 p5 6개(`korean woman glowing skin` ~ `korean woman makeup closeup`) → 기본 패션 p6 18개(`editorial fashion model` ~ `aviation jacket outfit`) → 기본 스트릿 p6 11개(`street style outfit` ~ `korean street style`) → 기본 인물 p6 7개(`studio portrait lighting` ~ `moody portrait shadow`). 고수율 `bohemian summer dress` 30 · `tailored suit fashion` 29 · `paris street style` 29 · `london street style` 29 · `tokyo street fashion` 28 · `tennis core fashion` 28, 저수율 `korean street style` 4건 · `korean makeup woman` 4건 · `korean woman makeup look` 6건 · `korean woman makeup closeup` 8건
> · 카테고리: 패션 +433(4,784) · 스트릿 +240(2,310) · 인물 +149(2,323) · 뷰티 +53(1,281) · 무드 +0(823) · 무드 태그 미니멀 1,103 · 아우터·겨울 2,808 · 리조트·여름 2,634
> · 쿼리 커서: 비완료 103개 = page 6 × 67개 · page 7 × 36개 · done 5개(`korean woman closeup portrait` 소진 추가) → 다음 회차는 page 6 나머지 67개부터. `sw.js` 캐시 `lookbookon-shell-v23`, 자산 `?v=23`.

> v24(2026-12-30 06:16): **`[산이]` 메일 3통 26장 자동 수집 추가** — `AI 오리지널` 799 → **825장**(룩북ON 696 + Gemini 129), 전체 12,320 → **12,346장**.
> · `[산이] 훈남 실사 사진` 253~260(8장) · `화보 톤 실사 여성 사진` 53~60(8장) · 61~70(10장) = 26장 · GIF 0 · 손상 0 · 중복(SHA·지각) 0 · 기존 799장과 지각 중복 0
> · 원본 PNG 864×1152 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB) 원본 26장 3.43MB(평균 128.9KB) + 썸네일 560px 26장 1.09MB = 4.52MB — GitHub Pages 800MB 안전선 여유 유지
> · 카테고리: `fashion` 20 · `street` 6(l807 · l809 · l810 · l817 · l819 · l823) · 시즌: all 9 · summer 9 · autumn 4 · winter 2 · spring 2 · 4색 HEX 팔레트 26개 전부 고유 · 3개 언어 제목·캡션·태그 5개
> · 표기 `✨ AI Original · 룩북ON` (「산이」·Gemini 0) · `sw.js` 캐시 `lookbookon-shell-v24`, 자산 `?v=24`. 원본 메일 3통은 라이브 HTTP 200 검증 통과 직후 휴지통 정리 · `state/mail.json` seen_ids 기록.

> v25(2026-12-30 09:07): **`[산이]` 메일 20통 198장 자동 수집 추가** — `AI 오리지널` 825 → **1023장**(룩북ON 894 + Gemini 129), 전체 12,346 → **12,544장**.
> · `[산이] 화보 톤 실사 여성 사진` 141~338번(198장, 331~338은 8장) · GIF 0 · 손상 0 · 중복(SHA·지각) 0 · 기존 825장과 지각 중복 0(최소 해밍거리 53/256)
> · 원본 PNG 864×1152 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB) 원본 198장 29.28MB(평균 144.4KB) + 썸네일 560px 198장 9.25MB = 38.53MB — GitHub Pages 800MB 안전선 여유 유지
> · 카테고리: `fashion` 136 · `street` 55 · `hanbok` 7(l833 · l837 · l900 · l928 · l951 · l994 · l1003) · 시즌: autumn 66 · summer 62 · all 29 · winter 24 · spring 17 · 4색 HEX 팔레트 198개 전부 고유 · 3개 언어 제목·캡션·태그 5개
> · 표기 `✨ AI Original · 룩북ON` (「산이」·Gemini 0) · `sw.js` 캐시 `lookbookon-shell-v25`, 자산 `?v=25`. 원본 메일 20통은 라이브 HTTP 200 검증 통과 직후 휴지통 정리 · `state/mail.json` seen_ids 기록.

> v26(2026-12-30 10:18): **`[산이]` 메일 7통 70장 자동 수집 추가** — `AI 오리지널` 1023 → **1093장**(룩북ON 964 + Gemini 129), 전체 12,544 → **12,614장**.
> · `[산이] 화보 톤 실사 여성 사진` 71~140번(70장, 10장 × 7통) · GIF 0 · 손상 0 · 중복(SHA·지각) 0 · 기존 1023장과 지각 중복 0(최소 해밍거리 67/256)
> · 원본 PNG 864×1152 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB) 원본 70장 10.01MB(평균 139.6KB) + 썸네일 560px 70장 3.29MB = 13.30MB — GitHub Pages 800MB 안전선 여유 유지
> · 카테고리: `fashion` 57 · `street` 12(l1028 · l1037 · l1040 · l1051 · l1054 · l1057 · l1063 · l1064 · l1078 · l1080 · l1090 · l1092) · `hanbok` 1(l1045 한옥 골목) · 시즌: autumn 22 · summer 21 · all 13 · winter 10 · spring 4 · 4색 HEX 팔레트 70개 전부 고유 · 3개 언어 제목·캡션·태그 5개
> · 표기 `✨ AI Original · 룩북ON` (「산이」·Gemini 0) · `sw.js` 캐시 `lookbookon-shell-v26`, 자산 `?v=26`. 원본 메일 7통은 라이브 HTTP 200 검증 통과 직후 휴지통 정리 · `state/mail.json` seen_ids 기록.

> v27(2026-12-30 13:45): **Unsplash 정기 수집(매시간) — 42회 호출 +689장** — `인물·패션 화보` 11,521 → **12,210장**, `AI 오리지널` 1093장 그대로, 전체 12,614 → **13,303장**.
> · 중복 551 제외 · 명품 브랜드 7 제외(누적 104) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~062(058은 121→200장 · 059~062 신규 · 062는 10장)
> · 이번 42회: 기본 인물 p6 5개(`golden hour outdoor portrait` ~ `window light portrait`) → 기본 뷰티 p6 7개(`beauty makeup portrait` ~ `perfume editorial beauty`) → 기본 무드 p6 6개(`dreamy film photography` ~ `soft light aesthetic`) → 한국 여성 p6 24개(`korean woman fashion` ~ `korean woman winter jacket`). 고수율 `dreamy film photography` 30 · `fashion mood editorial` 27 · `minimalist aesthetic mood` 26 · `hairstyle beauty editorial` 23 · `perfume editorial beauty` 22 · `korean blazer outfit` 20, 저수율 `korean woman outfit idea` 0건 · `korean woman daily outfit` 2건 · `korean outfit woman` 2건 · `korean chic style` 3건 · `korean woman fashion` 4건 · `bold lipstick beauty` 15건(소진)
> · 카테고리: 패션 +261(5,045) · 스트릿 +0(2,310) · 인물 +121(2,444) · 뷰티 +160(1,441) · 무드 +147(970) · 무드 태그 미니멀 1,151 · 아우터·겨울 2,993 · 리조트·여름 2,771
> · 쿼리 커서: 비완료 101개 = page 6 × 24개(한국 여성) · page 7 × 77개 · done 6개(`bold lipstick beauty` 소진 추가) → 다음 회차는 page 6 나머지 24개부터. `sw.js` 캐시 `lookbookon-shell-v27`, 자산 `?v=27`.

> v28(2026-12-30 14:18): **`[산이]` 메일 4통 40장 자동 수집 추가** — `AI 오리지널` 1093 → **1133장**(룩북ON 1004 + Gemini 129), 전체 13,303 → **13,343장**.
> · `패션 잡지 화보 이미지 10장` · `청순한 일본 여성 패션 화보 이미지 10장` ×2 · `청순한 여성 패션 화보 이미지 10장 (1~10번)` = 40장(10장 × 4통) · GIF 0 · 손상 0 · 중복(SHA·지각) 0 · 기존 1093장과 지각 중복 0(최소 해밍거리 13/64)
> · 원본 PNG 864×1152 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB) 원본 40장 5.00MB(평균 122.0KB) + 썸네일 560px 40장 1.40MB = 6.40MB — GitHub Pages 800MB 안전선 여유 유지
> · 카테고리: `fashion` 30 · `street` 10(l1103 · l1105 · l1109 · l1112 · l1115 · l1118 · l1125 · l1126 · l1129 · l1132) · 시즌: spring 13 · autumn 12 · summer 9 · winter 4 · all 2 · 4색 HEX 팔레트 40개 전부 고유 · 3개 언어 제목·캡션·태그 5개
> · 표기 `✨ AI Original · 룩북ON` (「산이」·Gemini 0) · `sw.js` 캐시 `lookbookon-shell-v28`, 자산 `?v=28`. 원본 메일 4통은 라이브 HTTP 200 검증 통과 직후 휴지통 정리 · `state/mail.json` seen_ids 기록.

> v29(2026-12-30 17:45): **Unsplash 정기 수집(매시간) — 42회 호출 +722장** — `인물·패션 화보` 12,210 → **12,932장**, `AI 오리지널` 1133장 그대로, 전체 13,343 → **14,065장**.
> · 중복 537 제외 · 명품 브랜드 1 제외(누적 105) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~065(063~065 신규 · 065는 132장)
> · 이번 42회: 한국 여성 p6 24개(`korean woman ootd` ~ `korean woman makeup closeup`) → 기본 패션 p7 18개(`editorial fashion model` ~ `aviation jacket outfit`). 고수율 `tailored suit fashion` 30 · `bohemian summer dress` 29 · `tennis core fashion` 29 · `pastel spring fashion` 28 · `korean woman city street` 25 · `korean woman hanbok modern` 25, 저수율 `korean makeup woman` 1건 · `korean woman ootd` 3건 · `korean woman makeup look` 3건 · `korean beauty portrait woman` 4건 · `korean woman street style` 5건 · `korean woman portrait` 5건
> · 카테고리: 패션 +488(5,533) · 스트릿 +97(2,407) · 인물 +90(2,534) · 뷰티 +47(1,488) · 무드 +0(970) · 무드 태그 미니멀 1,265 · 아우터·겨울 3,183 · 리조트·여름 3,006
> · 쿼리 커서: 비완료 101개 = page 7 × 83개 · page 8 × 18개 · done 6개 → 다음 회차는 page 7 나머지 83개부터. `sw.js` 캐시 `lookbookon-shell-v29`, 자산 `?v=29`.

> v30(2026-12-30 18:45): **Unsplash 정기 수집(매시간) — 42회 호출 +854장** — `인물·패션 화보` 12,932 → **13,786장**, `AI 오리지널` 1133장 그대로, 전체 14,065 → **14,919장**.
> · 중복 393 제외 · 명품 브랜드 13 제외(누적 118) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~069(065는 132→200장 · 066~069 신규 · 069는 186장)
> · 이번 42회: 기본 스트릿 p7 11개(`street style outfit` ~ `korean street style`) → 기본 인물 p7 12개(`studio portrait lighting` ~ `window light portrait`) → 기본 뷰티 p7 6개(`beauty makeup portrait` ~ `perfume editorial beauty`) → 기본 무드 p7 6개(`dreamy film photography` ~ `soft light aesthetic`) → 한국 여성 p7 7개(`korean woman fashion` ~ `korean minimalist fashion`). 고수율 `dreamy film photography` 29 · `paris street style` 28 · `neon night street portrait` 28 · `street photography portrait` 28 · `rainy day street outfit` 27 · `vintage film portrait` 27 · `black and white portrait` 27 · `window light portrait` 27 · `beauty skincare glow` 27, 저수율 `korean woman daily outfit` 0건(소진) · `korean woman fashion` 2건 · `korean minimalist fashion` 4건 · `korean outfit woman` 4건 · `korean street style` 8건 · `korean fashion portrait` 8건 · `korean summer fashion woman` 9건
> · 카테고리: 패션 +54(5,587) · 스트릿 +250(2,657) · 인물 +260(2,794) · 뷰티 +141(1,629) · 무드 +149(1,119) · 무드 태그 미니멀 1,316 · 아우터·겨울 3,346 · 리조트·여름 3,139
> · 쿼리 커서: 비완료 101개 = page 7 × 41개(`korean denim outfit woman` ~ `korean woman makeup closeup`) · page 8 × 60개 · done 6개(`korean woman daily outfit` 소진 추가) → 다음 회차는 page 7 나머지 41개부터. `sw.js` 캐시 `lookbookon-shell-v30`, 자산 `?v=30`.
> v31(2026-12-30 19:45): **Unsplash 정기 수집(매시간) — 42회 호출 +483장** — `인물·패션 화보` 13,786 → **14,269장**, `AI 오리지널` 1133장 그대로, 전체 14,919 → **15,402장**.
> · 중복 776 제외 · 명품 브랜드 1 제외(누적 119) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~072(069는 186→200장 · 070~072 신규 · 072는 69장)
> · 이번 42회: 한국 여성 p7 41개(`korean denim outfit woman` ~ `korean woman makeup closeup`) → 기본 패션 p8 1개(`editorial fashion model` 24건). 고수율 `korean woman hanbok modern` 24 · `korean woman city street` 23 · `korean blazer outfit` 23 · `korean woman cafe portrait` 22 · `east asian woman fashion` 19 · `korean denim outfit woman` 18 · `korean woman jeans outfit` 17 · `korean hair style woman` 16, 저수율 `korean chic style` 1건 · `korean woman outfit idea` 2건 · `korean woman ootd` 3건 · `korean woman street style` 3건 · `korean woman makeup look` 3건 · `korean makeup woman` 4건 · `korean woman makeup closeup` 4건
> · 카테고리: 패션 +245(5,832) · 스트릿 +86(2,743) · 인물 +95(2,889) · 뷰티 +57(1,686) · 무드 +0(1,119) · 무드 태그 미니멀 1,332 · 아우터·겨울 3,491 · 리조트·여름 3,231
> · 쿼리 커서: 비완료 101개 = page 8 × 100개(`minimalist fashion lookbook` ~) · page 9 × 1개(`editorial fashion model`) · done 6개 → 다음 회차는 page 8 나머지 100개부터. `sw.js` 캐시 `lookbookon-shell-v31`, 자산 `?v=31`.
> v32(2026-12-30 20:45): **Unsplash 정기 수집(매시간) — 42회 호출 +965장** — `인물·패션 화보` 14,269 → **15,234장**, `AI 오리지널` 1133장 그대로, 전체 15,402 → **16,367장**.
> · 중복 288 제외 · 명품 브랜드 7 제외(누적 126) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~077(072는 69→200장 · 073~077 신규 · 077은 34장)
> · 이번 42회: 기본 패션 p8 17개(`minimalist fashion lookbook` ~ `aviation jacket outfit`) → 기본 스트릿 p8 11개(`street style outfit` ~ `korean street style`) → 기본 인물 p8 12개(`studio portrait lighting` ~ `window light portrait`) → 기본 뷰티 p8 2개(`beauty makeup portrait` · `glossy editorial makeup`). 고수율 `bohemian summer dress` 30 · `tennis core fashion` 30 · `paris street style` 30 · `london street style` 30 · `tailored suit fashion` 29 · `tokyo street fashion` 29 · `new york street style` 29 · `dark academia fashion` 28 · `urban streetwear look` 28 · `vintage film portrait` 28, 저수율 `korean street style` 6건 · `studio portrait lighting` 10건 · `korean fashion portrait` 10건 · `street style outfit` 14건 · `minimalist fashion lookbook` 15건 · `cinematic portrait mood` 15건
> · 카테고리: 패션 +411(6,243) · 스트릿 +260(3,003) · 인물 +251(3,140) · 뷰티 +43(1,729) · 무드 +0(1,119) · 무드 태그 미니멀 1,437 · 아우터·겨울 3,731 · 리조트·여름 3,500
> · 쿼리 커서: 비완료 101개 = page 8 × 58개(`natural makeup beauty` ~ `korean woman makeup closeup`) · page 9 × 43개(`editorial fashion model` ~ `glossy editorial makeup`) · done 6개 → 다음 회차는 page 8 나머지 58개부터. `sw.js` 캐시 `lookbookon-shell-v32`, 자산 `?v=32`.

> v33(2026-12-30 22:45): **Unsplash 정기 수집(매시간) — 42회 호출 +578장** — `인물·패션 화보` 15,234 → **15,812장**, `AI 오리지널` 1133장 그대로, 전체 16,367 → **16,945장**.
> · 중복 674 제외 · 명품 브랜드 8 제외(누적 134) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~080(077은 34→200장 · 078~080 신규 · 080은 12장)
> · 이번 42회: 기본 뷰티 p8 4개(`natural makeup beauty` ~ `perfume editorial beauty`) → 기본 무드 p8 6개(`dreamy film photography` ~ `soft light aesthetic`) → 한국 여성 p8 32개(`korean woman fashion` ~ `asian woman street style`). 고수율 `dreamy film photography` 29 · `natural makeup beauty` 27 · `beauty skincare glow` 27 · `vintage aesthetic atmosphere` 27 · `quiet atmosphere photography` 27 · `hairstyle beauty editorial` 25 · `perfume editorial beauty` 24 · `minimalist aesthetic mood` 24 · `soft light aesthetic` 21 · `korean blazer outfit` 20 · `korean spring dress woman` 20 · `korean denim outfit woman` 19 · `korean woman skirt outfit` 19 · `east asian woman fashion` 18, 저수율 `korean woman outfit idea` 0건 · `korean woman street style` 0건 · `korean woman fashion` 1건 · `korean woman daily outfit` 1건 · `korean outfit woman` 1건 · `korean chic style` 1건 · `korean minimalist fashion` 4건 · `korean casual outfit` 6건 · `korean woman ootd` 7건
> · 카테고리: 패션 +273(6,516) · 스트릿 +60(3,063) · 인물 +0(3,140) · 뷰티 +103(1,832) · 무드 +142(1,261) · 무드 태그 미니멀 1,476 · 아우터·겨울 3,876 · 리조트·여름 3,631
> · 쿼리 커서: 비완료 101개 = page 8 × 16개(`korean woman city street` ~ `korean woman makeup closeup`) · page 9 × 85개(`editorial fashion model` ~) · done 6개 → 다음 회차는 page 8 나머지 16개부터. `sw.js` 캐시 `lookbookon-shell-v33`, 자산 `?v=33`.

> v34(2026-12-30 23:45): **Unsplash 정기 수집(매시간) — 42회 호출 +777장** — `인물·패션 화보` 15,812 → **16,589장**, `AI 오리지널` 1133장 그대로, 전체 16,945 → **17,722장**.
> · 중복 449 제외 · 명품 브랜드 5 제외(누적 139) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~083(080은 12→200장 · 081~083 신규 · 083은 189장)
> · 이번 42회: 한국 여성 p8 나머지 16개(`korean woman city street` ~ `korean woman makeup closeup`) → 기본 패션 p9 18개(`editorial fashion model` ~ `aviation jacket outfit`) → 기본 스트릿 p9 8개(`street style outfit` ~ `rainy day street outfit`). 고수율 `summer resort fashion` 30 · `tailored suit fashion` 30 · `bohemian summer dress` 30 · `paris street style` 30 · `tennis core fashion` 29 · `new york street style` 29 · `tokyo street fashion` 28 · `autumn knitwear fashion` 27 · `pastel spring fashion` 27 · `aviation jacket outfit` 27 · `rainy day street outfit` 27 · `dark academia fashion` 26 · `luxury fashion model` 26 · `editorial fashion model` 25 · `white shirt fashion` 25, 저수율 `seoul street style` 0건(소진) · `korean makeup woman` 1건 · `korean beauty portrait woman` 1건 · `korean woman makeup look` 2건 · `korean woman portrait` 3건 · `korean makeup portrait` 4건 · `korean woman makeup closeup` 6건
> · 카테고리: 패션 +441(6,957) · 스트릿 +215(3,278) · 인물 +75(3,215) · 뷰티 +46(1,878) · 무드 +0(1,261) · 무드 태그 미니멀 1,587 · 아우터·겨울 4,101 · 리조트·여름 3,876
> · 쿼리 커서: 비완료 100개 = page 9 × 74개(`neon night street portrait` ~ `korean woman makeup closeup`) · page 10 × 26개(`editorial fashion model` ~ `rainy day street outfit`) · done 7개(`seoul street style` 소진 추가) → 다음 회차는 page 9 나머지 74개부터. `sw.js` 캐시 `lookbookon-shell-v34`, 자산 `?v=34`.

> v35(2026-12-31 00:45): **Unsplash 정기 수집(매시간) — 42회 호출 +727장** — `인물·패션 화보` 16,589 → **17,316장**, `AI 오리지널` 1133장 그대로, 전체 17,722 → **18,449장**.
> · 중복 512 제외 · 명품 브랜드 11 제외(누적 150) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~087(083은 189→200장 · 084~087 신규 · 087은 116장)
> · 이번 42회: 기본 스트릿 p9 3개(`neon night street portrait` ~ `korean street style`) → 기본 인물 p9 12개(`studio portrait lighting` ~ `window light portrait`) → 기본 뷰티 p9 6개(`beauty makeup portrait` ~ `perfume editorial beauty`) → 기본 무드 p9 6개(`dreamy film photography` ~ `soft light aesthetic`) → 한국 여성 p9 15개(`korean woman fashion` ~ `korean casual outfit`). 고수율 `dreamy film photography` 30 · `vintage film portrait` 30 · `london street style` 29 · `black and white portrait` 28 · `street photography portrait` 27 · `beauty skincare glow` 26 · `neon night street portrait` 26 · `vintage aesthetic atmosphere` 26 · `stylish woman portrait` 25 · `quiet atmosphere photography` 25, 저수율 `korean woman daily outfit` 0건 · `korean woman fashion` 2건 · `korean outfit woman` 2건 · `korean fashion portrait` 4건 · `korean casual outfit` 5건 · `korean autumn fashion woman` 8건 · `studio portrait lighting` 9건 · `korean winter coat woman` 9건 · `korean minimalist fashion` 9건 · `korean woman long coat` 9건 · `korean street style` 10건
> · 카테고리: 패션 +156(7,113) · 스트릿 +65(3,343) · 인물 +245(3,460) · 뷰티 +123(2,001) · 무드 +138(1,399) · 무드 태그 미니멀 1,639 · 아우터·겨울 4,228 · 리조트·여름 4,004
> · 쿼리 커서: 비완료 99개 = page 9 × 32개(`korean chic style` ~ `korean woman makeup closeup`) · page 10 × 67개(`editorial fashion model` ~ `korean casual outfit`) · done 8개(`natural makeup beauty` 소진 추가) → 다음 회차는 page 9 나머지 32개부터. `sw.js` 캐시 `lookbookon-shell-v35`, 자산 `?v=35`.

> v36(2026-12-31 01:45): **Unsplash 정기 수집(매시간) — 42회 호출 +549장** — `인물·패션 화보` 17,316 → **17,865장**, `AI 오리지널` 1133장 그대로, 전체 18,449 → **18,998장**.
> · 중복 703 제외 · 명품 브랜드 1 제외(누적 151) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~090(087은 116→200장 · 088~090 신규 · 090은 65장)
> · 이번 42회: 한국 여성 p9 32개(`korean chic style` ~ `korean woman makeup closeup`) → 기본 패션 p10 10개(`editorial fashion model` ~ `pastel spring fashion`). 고수율 `tailored suit fashion` 30 · `autumn knitwear fashion` 27 · `elegant evening gown` 26 · `korean woman city street` 24 · `korean woman hanbok modern` 24 · `editorial fashion model` 24 · `summer resort fashion` 24 · `denim outfit fashion` 23 · `pastel spring fashion` 23 · `minimalist fashion lookbook` 21 · `trench coat outfit` 21 · `korean woman cafe portrait` 19 · `korean woman jeans outfit` 19 · `east asian woman fashion` 19 · `seongsu street style` 17, 저수율 `korean woman outfit idea` 1건 · `korean woman autumn outfit` 2건 · `korean woman ootd` 2건 · `korean woman street style` 2건 · `korean beauty portrait woman` 3건 · `korean woman makeup look` 3건 · `korean makeup portrait` 4건 · `korean woman glowing skin` 4건 · `korean chic style` 5건 · `korean street fashion woman` 5건
> · 카테고리: 패션 +346(7,459) · 스트릿 +80(3,423) · 인물 +80(3,540) · 뷰티 +43(2,044) · 무드 +0(1,399) · 무드 태그 미니멀 1,678 · 아우터·겨울 4,408 · 리조트·여름 4,137
> · 쿼리 커서: 비완료 98개 = page 10 × 89개(`dark academia fashion` ~ `korean woman makeup closeup`) · page 11 × 9개(`editorial fashion model` ~ `pastel spring fashion`) · done 9개(`summer resort fashion` 소진 추가) → 다음 회차는 page 10 나머지 89개부터. `sw.js` 캐시 `lookbookon-shell-v36`, 자산 `?v=36`.

> v37(2026-12-31 02:45): **Unsplash 정기 수집(매시간) — 42회 호출 +922장** — `인물·패션 화보` 17,865 → **18,787장**, `AI 오리지널` 1133장 그대로, 전체 18,998 → **19,920장**.
> · 중복 325 제외 · 명품 브랜드 13 제외(누적 164) · 유료(plus) 0 · API 42회 · 남은 한도 8/50 · 샤드 001~094(090은 65→200장 · 091~093 신규 · 094는 187장)
> · 이번 42회: 기본 패션 p10 8개(`dark academia fashion` ~ `aviation jacket outfit`) → 기본 스트릿 p10 11개(`street style outfit` ~ `korean street style`) → 기본 인물 p10 12개(`studio portrait lighting` ~ `window light portrait`) → 기본 뷰티 p10 5개(`beauty makeup portrait` ~ `perfume editorial beauty`) → 기본 무드 p10 6개(`dreamy film photography` ~ `soft light aesthetic`). 고수율 `bohemian summer dress` 30 · `paris street style` 29 · `new york street style` 29 · `dreamy film photography` 29 · `black and white portrait` 29 · `tokyo street fashion` 28 · `tennis core fashion` 28 · `neon night street portrait` 28 · `london street style` 28 · `street photography portrait` 27 · `dark academia fashion` 27 · `beauty skincare glow` 27, 저수율 `korean street style` 6건 · `korean fashion portrait` 6건 · `cinematic portrait mood` 10건 · `fashion mood editorial` 12건 · `natural light portrait` 15건 · `street style outfit` 16건 · `sneakers street fashion` 17건
> · 카테고리: 패션 +197(7,656) · 스트릿 +249(3,672) · 인물 +232(3,772) · 뷰티 +110(2,154) · 무드 +134(1,533) · 무드 태그 미니멀 1,782 · 아우터·겨울 4,584 · 리조트·여름 4,326
> · 쿼리 커서: 비완료 98개 = page 10 × 47개(`korean woman fashion` ~ `korean woman makeup closeup`) · page 11 × 51개(`editorial fashion model` ~ `soft light aesthetic`) · done 9개 → 다음 회차는 page 10 나머지 47개부터. `sw.js` 캐시 `lookbookon-shell-v37`, 자산 `?v=37`.

> v38(2026-12-31 04:30): **런던 거리 패션모델 10초 실사 영상 표지 인트로** — 기영님 "룩북온도 영상표지 패션모델이 런던거리를 걷고 있는". 첫 화면에 풀스크린 영상 표지(`#coverIntro`)를 연다.
> · 영상: `assets/video/london_cover_loop.mp4` — 720×1280 · H.264 Main L3.1 · 30fps · yuv420p · 무음(`-an`) · `+faststart` · 정확히 10.000초 · 2.94MB (CRF 21 preset slow) + 포스터 `assets/video/london_cover_poster.webp` (720×1280 · 50KB, 첫 프레임 t=0)
> · 장면: 베이지 트렌치코트·블랙 미니멀 룩의 한국인 여성 모델이 크림색 석조 거리(메이페어/리젠트풍)를 카메라 쪽으로 걸어옴 · 뒤편 흐릿한 빨간 2층 버스 · 젖은 보도에 오후 황금빛 · 35mm 얕은 심도 · 화면 텍스트·워터마크·브랜드 로고 0건
> · `<video muted loop playsinline autoplay preload="auto" poster>` + `LOOKBOOK ON · 룩북ON` 타이틀 · 에디토리얼 한 줄 카피(KO/EN/JA) · `화보 보러 가기` 버튼 · 표지 클릭·`Escape` 로 즉시 진입 · 세션당 1회(`sessionStorage lookbookon.cover.v38`) · 상단 🎬 버튼으로 언제든 다시 보기 · `prefers-reduced-motion: reduce` 에서는 포스터 정지 이미지
> · `sw.js` 캐시 `lookbookon-shell-v38`, 자산 `?v=38`. 영상은 프리캐시 0 · SW가 `assets/video/*` 를 가로채지 않아 브라우저가 Range 스트리밍. 데이터·샤드·19,920장(인물·패션 화보 18,787 + AI 오리지널 1,133) 수치와 기존 필터·검색·상세·보드·슬라이드쇼 기능은 그대로.

> v39(2026-12-31 05:52): **Unsplash 정기 수집(매시간) — 23회 호출 +217장 · 🎉 20,000장 돌파!** — `인물·패션 화보` 18,787 → **19,004장**, `AI 오리지널` 1133장 그대로, 전체 19,920 → **20,137장**.
> · 중복 473 제외 · 명품 브랜드 0 제외(누적 164) · 유료(plus) 0 · API 23회(시작 시 잔여 27 → 5/50 안전선 중단) · 샤드 001~096(094는 187→200장 · 095 신규 200장 · 096은 4장)
> · 이번 23회: 한국 여성 p10 23개(`korean woman fashion` ~ `korean woman autumn outfit`). 고수율 `korean denim outfit woman` 19 · `korean woman jeans outfit` 19 · `k-fashion lookbook` 18 · `korean blazer outfit` 18 · `korean spring dress woman` 16 · `korean dress lookbook` 15 · `korean woman skirt outfit` 13 · `korean summer fashion woman` 12 · `korean woman trench coat` 9 · `korean woman sweater outfit` 11, 저수율 `korean woman fashion` 0건 · `korean outfit woman` 0건 · `korean chic style` 0건 · `korean woman daily outfit` 1건 · `korean woman outfit idea` 2건 · `korean autumn fashion woman` 5건
> · 카테고리: 패션 +217(7,873) · 스트릿 +0(3,672) · 인물 +0(3,772) · 뷰티 +0(2,154) · 무드 +0(1,533) · 무드 태그 미니멀 1,799 · 아우터·겨울 4,691 · 리조트·여름 4,389
> · 쿼리 커서: 비완료 98개 = page 10 × 24개(`korean woman winter jacket` ~ `korean woman makeup closeup`) · page 11 × 74개(`editorial fashion model` ~ `korean woman autumn outfit`) · done 9개 → 다음 회차는 page 10 나머지 24개부터. `sw.js` 캐시 `lookbookon-shell-v39`, 자산 `?v=39`. v38 런던 거리 영상 표지·`assets/video/*` 바이패스는 그대로 유지.

> v40(2026-12-31 17:04): **`[산이]` 메일 28통 274장 자동 수집 추가** — `AI 오리지널` 1133 → **1407장**(룩북ON 1278 + Gemini 129), 전체 20,137 → **20,411장**.
> · `[산이] 화보 톤 실사 여성 사진` 339~615번(274장 — 608~610번 3장은 사용량 소진으로 보류, 28통 · 339~350번은 12장 · 601~607번 7장 · 611~615번 5장) · 원본 PNG 864×1152 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB, q74~88) 원본 274장 39.45MB(평균 140.6KB) + 썸네일 560px 274장 12.27MB = 51.72MB — GitHub Pages 800MB 안전선 여유 유지
> · GIF 0 · 손상 0 · 중복(SHA·지각) 0(기존 1133장 대비 최소 해밍거리 7/64 — 다른 인물·다른 컷 확인) · 명품 로고·브랜드 0 · 「산이」·Gemini·AI 생성 문구 0
> · 카테고리: `fashion` 174 · `street` 97 · `hanbok` 3(l1163 · l1301 · l1342) · 시즌: all 98 · summer 76 · autumn 69 · winter 19 · spring 12 · 4색 HEX 팔레트 274개 전부 고유 · 3개 언어 제목·캡션·태그 5개
> · 표기 `✨ AI Original · 룩북ON` · `sw.js` 캐시 `lookbookon-shell-v40`, 자산 `?v=40`. 원본 메일 28통은 라이브 HTTP 200 검증 통과 직후 휴지통 정리 · `state/mail.json` seen_ids 기록.

> v41(2027-01-01 06:53): **매일 새벽 AI 오리지널 20장 추가** — `AI 오리지널` 1407 → **1427장**(룩북ON 1298 + Gemini 129), 전체 20,411 → **20,431장**. 인물·패션 화보 19,004장 그대로.
> · **캐릭터 일러스트 10장(l1408~l1417, `character`)**: 봄날 마법 도서관 아기 드래곤과 책 소녀(spring) · 여름 등대 아래 밀짚모자와 하늘 원피스(summer) · 가을 단풍길 머스터드 니트와 낙엽(autumn) · 겨울 스케이트장 핑크 패딩 소녀(winter) · 한옥 마당 봄날 노란 저고리 한복 소녀(spring) · 여름 도시 옥상 카페 선글라스와 청량 음료(summer) · 가을 숲 도토리 줍는 다람쥐와 여우(autumn) · 눈 내리는 오두막 처마 빨간 목도리 소녀(winter) · 비 온 뒤 민들레 들판 노란 우비 소녀(spring) · 여름 해바라기 밭 노란 원피스와 밀짚모자(summer)
> · **화보 10장(l1418~l1427)**: `fashion` 2(파리 카페 테라스 라벤더 트렌치 · 스튜디오 버건디 벨벳 드레스) · `hanbok` 2(궁궐 연못가 하늘빛 저고리 한복 · 눈 내린 한옥 골목 자주빛 한복) · `street` 2(서울 여름 저녁 화이트 탑과 데님 · 베를린 가을 거리 오버사이즈 트렌치) · `art` 2(푸른 도자기와 마른 꽃 정물화 · 안개 낀 새벽 호수와 수련) · `arch` 2(하얀 아치 회랑 빛의 그림자 · 천창 아래 하얀 곡선 계단)
> · 비율: 864×1152(3:4) 9장 · 832×1248(2:3) 4장 · 1024×1024(1:1) 4장 · 1152×864(4:3) 3장 — 합계 20장 · 원본 PNG `/workspace/assets/lookbook_raw/l1408.png~l1427.png` 보관 · 앱에는 **webp q84 원본 + 썸네일 가로 560px(q80)** 만 추가(원본 3.29MB + 썸네일 1.25MB = 4.54MB)
> · 카테고리: `character` 10 · `fashion` 2 · `hanbok` 2 · `street` 2 · `art` 2 · `arch` 2 · 시즌: spring 4 · summer 5 · autumn 4 · winter 3 · all 4 · 4색 HEX 팔레트 20개 전부 고유(k-means) · 컬러 태그 4개 · 3개 언어 제목·캡션·태그 5개(`✨ AI Original · 룩북ON`)
> · 기존 애니·게임·연예인 캐릭터 모방 0 · 노출·선정성 0 · 텍스트·워터마크·로고 0 · 「피클」/pickle 금지어 0 · 표기 `✨ AI Original · 룩북ON` · `sw.js` 캐시 `lookbookon-shell-v41`, 자산 `?v=41`.

> v42(2027-01-01 20:04): **`[산이]` 메일 20통 198장 자동 수집 추가** — `AI 오리지널` 1427 → **1625장**(룩북ON 1496 + Gemini 129), 전체 20,431 → **20,629장**. 인물·패션 화보 19,004장 그대로.
> · `[산이] 화보 톤 실사 여성 사진` 691~888번(198장 — 20통 · 691~710번 10장 × 2통, 711~880번 10장 × 16통, 881~888번 8장 × 1통 · 889~890번 2장은 사용량 소진으로 보류) · 원본 PNG 864×1152 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB, q76~88) 원본 198장 28.25MB(평균 139.3KB) + 썸네일 560px 198장 8.76MB = 37.01MB — GitHub Pages 800MB 안전선 여유 유지
> · GIF 0 · 손상 0 · 중복(SHA·지각) 0(기존 1427장 대비 최소 해밍거리 7/64 — 다른 인물·다른 컷 확인) · 명품 로고·브랜드 0 · 「산이」·Gemini·AI 생성 문구 0
> · 691~710 · 771~790번 40장은 메일 본문에 목록이 없어 컨택트시트로 직접 확인해 장면·의상 표기를 작성
> · 카테고리: `fashion` 127 · `street` 71 · `hanbok` 0 · 시즌: all 85 · summer 51 · autumn 49 · winter 10 · spring 3 · 4색 HEX 팔레트 198개 전부 고유 · 3개 언어 제목·캡션·태그 5개
> · 표기 `✨ AI Original · 룩북ON` · `sw.js` 캐시 `lookbookon-shell-v42`, 자산 `?v=42`. 원본 메일 20통은 라이브 HTTP 200 검증 통과 직후 휴지통 정리 · `state/mail.json` seen_ids 기록.

> v43(2027-01-01 22:20): **화보 메일 9통 78장 자동 수집 추가** — `AI 오리지널` 1625 → **1703장**(룩북ON 1574 + Gemini 129), 전체 20,629 → **20,707장**. 인물·패션 화보 19,004장 그대로.
> · `화보 톤 실사 여성 사진` 608~690번 중 608~610(3장) · 616~630(15장) · 631~690(60장) = 78장(9통) · 611~615는 미발송 · 원본 PNG 864×1152 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB, q76~88) 원본 78장 11.24MB(평균 140.8KB) + 썸네일 560px 78장 3.43MB = 14.67MB — GitHub Pages 800MB 안전선 여유 유지
> · GIF 0 · 손상 0 · 중복(SHA·지각) 0(기존 1625장 대비 최소 해밍거리 5/64 — 다른 인물·다른 컷 확인) · 명품 로고·브랜드 0 · 「산이」·Gemini·AI 생성 문구 0
> · 671~690번 20장은 메일 본문에 장소 이름만 있어 컨택트시트로 직접 확인해 장면·의상 표기를 작성
> · 카테고리: `fashion` 49 · `street` 29 · `hanbok` 0 · 시즌: all 34 · summer 20 · autumn 18 · winter 5 · spring 1 · 4색 HEX 팔레트 78개 전부 고유 · 3개 언어 제목·캡션·태그 5개
> · 표기 `✨ AI Original · 룩북ON` · `sw.js` 캐시 `lookbookon-shell-v43`, 자산 `?v=43`. 원본 메일 9통은 라이브 HTTP 200 검증 통과 직후 휴지통 정리 · `state/mail.json` seen_ids 기록.

> v44(2027-01-02 05:52): **매일 새벽 AI 오리지널 20장 추가** — `AI 오리지널` 1703 → **1723장**(룩북ON 1594 + Gemini 129), 전체 20,707 → **20,727장**. 인물·패션 화보 19,004장 그대로.
> · **캐릭터 일러스트 10장(l1704~l1713, `character`)**: 봄비 오는 길 민트 우비와 나뭇잎 우산(spring) · 여름 바다 나무 계단 수박 한 조각(summer) · 은행나무 길 벤치 가을 책 한 권(autumn) · 눈 내리는 마을 눈사람과 크림 코트(winter) · 튤립 들판 라벤더 원피스의 봄(spring) · 햇살 숲 공터 반딧불이와 아기 사슴(summer) · 가을 숲길 목도리를 나눠 쓴 고슴도치와 토끼(autumn) · 오로라 밤 숲 등불을 든 소녀(winter) · 벚꽃 언덕 고양이와 소풍(spring) · 연꽃 연못 조각배를 탄 오후(summer)
> · **화보 10장(l1714~l1723)**: `fashion` 2(리스본 햇살 골목 아이보리 블레이저 · 스튜디오 베이지 에메랄드 실크 블라우스) · `hanbok` 2(돌담길 가을 복숭아빛 저고리 한복 · 정자 마루 붉은 한복과 겨울 연못) · `street` 2(도쿄 저녁 골목 올리브 카고 재킷 · 서울 가을 횡단보도 카멜 코트) · `art` 2(어두운 도자기에 흰 모란 정물 · 라벤더와 황금 들판 인상파 풍경) · `arch` 2(하얀 콘크리트 안뜰 올리브 나무 하나 · 유리 돔 천장 나선형 계단의 빛)
> · 비율: 864×1152(3:4) 8장 · 832×1248(2:3) 4장 · 1024×1024(1:1) 4장 · 1152×864(4:3) 4장 — 합계 20장 · 원본 PNG `/workspace/assets/lookbook_raw/l1704.png~l1723.png` 보관 · 앱에는 **webp q84 원본 + 썸네일 가로 560px(q80)** 만 추가(원본+썸네일 약 5.2MB)
> · 카테고리: `character` 10 · `fashion` 2 · `hanbok` 2 · `street` 2 · `art` 2 · `arch` 2 · 시즌: spring 3 · summer 4 · autumn 4 · winter 3 · all 6 · 4색 HEX 팔레트 20개 전부 고유 · 컬러 태그 3~4개 · 3개 언어 제목·캡션·태그 5개(`✨ AI Original · 룩북ON`)
> · 기존 애니·게임·연예인 캐릭터 모방 0 · 노출·선정성 0 · 텍스트·워터마크·로고 0 · 「피클」/pickle 금지어 0 · 표기 `✨ AI Original · 룩북ON` · `sw.js` 캐시 `lookbookon-shell-v44`, 자산 `?v=44`.

> v45(2027-01-02 10:05): **화보 메일 3통 22장 자동 수집 추가** — `AI 오리지널` 1723 → **1745장**(룩북ON 1616 + Gemini 129), 전체 20,727 → **20,749장**. 인물·패션 화보 19,004장 그대로.
> · `[산이] 화보 톤 실사 여성 사진` 889~890(2장) · 891~900(10장) · 901~910(10장) = 22장(3통 · 2027-01-02 07:57~08:00 도착 · v42에서 보류했던 889~890 포함). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB, q84~88) 원본 22장 3.19MB(평균 141.7KB) + 썸네일 560px 22장 0.94MB = 4.13MB — GitHub Pages 800MB 안전선 여유 유지
> · GIF 0 · 손상 0 · 중복(SHA·지각) 0(기존 1723장 대비 최소 해밍거리 10/64 — 다른 인물·다른 컷 확인) · 명품 로고·브랜드 0 · 「산이」·Gemini·AI 생성 문구 0
> · 카테고리: `fashion` 18 · `street` 4(l1731 · l1732 · l1740 · l1745) · `hanbok` 0 · 시즌: all 7 · autumn 7 · summer 6 · winter 2(l1736 몬트리올 눈길 · l1742 로포텐 피셔맨 니트) · 4색 HEX 팔레트 22개 전부 고유 · 3개 언어 제목·캡션·태그 5개
> · 표기 `✨ AI Original · 룩북ON` · `sw.js` 캐시 `lookbookon-shell-v45`, 자산 `?v=45`. 원본 메일 3통은 라이브 HTTP 200 검증 통과 직후 휴지통 정리 · `state/mail.json` seen_ids 기록.

## 3대 분류 (상단 탭)

| 탭 | 내용 | 개수 | 출처 표기 |
|---|---|---|---|
| **전체** | 두 세계를 섞은 믹스 피드 — 열 때마다 새 랜덤 순서(AI 오리지널 1745 + 인물·패션 화보 19,004 한 통으로 Fisher–Yates 셔플) · 맨 위 「오늘의 표지」 랜덤 커버 | 20,749 | 카드 하단 캡션 줄 |
| **✨ AI 오리지널** | 룩북ON AI 오리지널 1616장(자체 41 + 유래 1575 — 실사 50 · 일러스트 150 · 남성 일러스트 10 · 남자 일러스트 10 · 그리드 일러스트 20 · 단발머리 캐릭터 일러스트 23 · 여성 연필 스케치 12 · 웹툰 흑백 선화 20 · 수채화 캐릭터 일러스트 10 · 패션·한복·스트릿·아트·건축 화보 10 · 상황별 20 · 일본 감성 20 · 한국 한복 20 · 훈남 실사 260 · 화보 톤 실사 여성 680 · 2027-01-01 새벽 캐릭터 10 · 화보 10 · 2027-01-01 저녁 메일 화보 198 · 2027-01-01 밤 메일 화보 78 · 2027-01-02 새벽 캐릭터 10 · 화보 10) + 기영님 제공 Gemini AI Original 129장(채팅 57 포함) | 1723 | `✨ AI Original · 룩북ON` / `✦ Gemini AI Original` |
| **📸 인물·패션 화보** | Unsplash 공식 API 고화질 인물·패션·스트릿 화보 | 19,004 | 카드 `📷 {작가} · Unsplash` · 상세 `Photo by {작가} on Unsplash` (작가 프로필 링크 + Unsplash 링크, utm) |

### 보조 필터 (탭 아래 칩 — 실제 남은 항목만)

- 카테고리(전체 탭): `패션` · `스트릿` · `인물` · `뷰티` · `무드` · `캐릭터·일러스트` · `한복·전통` · `아트` · `건축` (탭에 맞는 것만 표시)
  - AI 오리지널 탭: `캐릭터·일러스트` · `패션` · `한복·전통` · `스트릿` · `아트` · `건축`
  - 인물·패션 화보 탭: `패션` · `스트릿` · `인물` · `뷰티` · `무드`
- 실전 무드 태그: `미니멀` · `아우터·겨울` · `리조트·여름` (전체 · AI 오리지널 · 인물·패션 화보 탭)
- 시즌(봄/여름/가을/겨울/올시즌 — AI 오리지널 탭) · 컬러 도트 11색 — AI 오리지널 + Unsplash 화보에 적용
- 검색 · 셔플 · 슬라이드쇼 · 📌 내 보드 · KO/EN/JA · 라이트/다크 · PWA

## Unsplash 인물·패션 화보

- **공식 API**: `https://api.unsplash.com/search/photos` (Demo 한도 50회/시간, `per_page=30`).
- **핫링크**: 이미지는 저장소에 복사하지 않고 API가 준 `images.unsplash.com` CDN URL(`urls.small` 피드 / `urls.regular` 상세)을 `<img>`에 그대로 연결합니다.
- **출처 표기**: 상세 모달에 `Photo by {user.name} on Unsplash` 문구 + 작가 프로필 링크 + Unsplash 링크가 **모두** `utm_source=lookbook_on&utm_medium=referral`, `target="_blank"`, `rel="noopener noreferrer"`로 들어갑니다. 피드 카드 하단에도 `📷 {작가} · Unsplash` 캡션 줄이 항상 보입니다. `links.download_location`은 키 없이 호출하면 401이므로 정적 사이트에서 호출하지 않습니다(상세의 "↗ Unsplash 원본 보기" 외부 링크로 대체).
- **유료 제외**: `plus === true` / `premium === true` / URL에 `plus.unsplash.com`이 있는 사진은 전량 제외.
- **명품 브랜드 제외 필터**: 제목·설명·슬러그에 브랜드명(샤넬·구찌·루이비통·에르메스·프라다·디올·발렌시아가·버버리·펜디·셀린느·생로랑·롤렉스·까르띠에·나이키·아디다스 등)이 보이면 수집/병합 시 제외합니다. 지금까지 총 164장을 걸러냈고, UI에는 특정 브랜드명 대신 `미니멀` · `아우터·겨울` · `리조트·여름` 같은 일반 무드 표현만 씁니다.
- **분포 (19,004장)**: 패션 7,873 · 스트릿 3,672 · 인물 3,772 · 뷰티 2,154 · 무드 1,533.
  무드 태그(중복 허용): 미니멀 1,799 · 아우터·겨울 4,691 · 리조트·여름 4,389.
- **한국 여성 · 서울 스트릿 · K-패션 전용 쿼리 51개**(`KOREAN_QUERIES`, `--preset korean`): 2026-12-27 10시 1차 45회 호출 **+687장**(중복 505 제외) + 12시 2차 45회 호출 **+650장**(중복 595 제외) + 14시 3차 45회 호출 **+525장**(중복 765 제외 · 소진된 8개 쿼리를 `korean woman daily outfit` · `korean woman long coat` · `seoul street fashion woman` · `seoul night street style` · `korean woman cafe portrait` · `korean woman coffee shop` · `korean woman closeup portrait` · `korean woman glowing skin`로 교체 + `korean woman winter jacket` · `korean woman ootd` · `east asian woman fashion` · `korean woman makeup closeup` 추가) + 15시 리셋 후 12회 호출 **+184장**(중복 176 제외). 누적 Unsplash 2,521 → **4,567장**(한국 여성 화보 1차~3차 누적 +2,046장 — 2,000장 목표 달성 · +46).
- **데이터 구조**: `data/unsplash_meta.json`(인덱스: 총수·샤드 목록·카테고리 분포·쿼리 커서) + `data/unsplash_001.json` ~ `data/unsplash_096.json`(200장 단위 샤드 · 096은 4장). 프론트엔드는 `js/unsplash.js`가 메타 → 샤드를 병렬 로드합니다. 이미지 핫링크 실패 시 상세용(regular)으로 한 번 자동 재시도합니다.

### 수집 스크립트 — 매일 새벽 자동 누적용

```bash
# 금고의 UNSPLASH_ACCESS_KEY 를 환경변수로 받아 실행 (키는 출력·저장하지 않음)
UNSPLASH_ACCESS_KEY="$UNSPLASH_ACCESS_KEY" python3 lookbook-on/scripts/fetch_unsplash.py
#   기본값: --max-calls 42 --per-page 30 --min-remaining 5
#   X-Ratelimit-Remaining 이 5 이하가 되면 즉시 중단한다.

UNSPLASH_ACCESS_KEY="$UNSPLASH_ACCESS_KEY" python3 lookbook-on/scripts/fetch_unsplash.py --preset korean --max-calls 45 --per-page 30 --min-remaining 5   # 한국 여성 전용 쿼리만 우선 수집
python3 lookbook-on/scripts/fetch_unsplash.py --summary       # API 호출 없이 현황만
python3 lookbook-on/scripts/fetch_unsplash.py --purge-brands  # 기존 데이터에 브랜드 필터 재적용
```

- 재실행할 때마다 기존 샤드 ID를 불러와 **중복을 제거하고 병합**하며, 쿼리별 페이지 커서(`meta.queries[].page`)가 남아 다음 페이지부터 이어서 누적합니다.
- 새 사진은 같은 브랜드 필터 · 유료 제외 · `styles`(미니멀/아우터/리조트) 태그 · 4색 팔레트 · 컬러 키 매핑을 거쳐 샤드에 다시 쓰입니다.
- 쿼리 107개(기본 56개: 패션·스트릿·인물·뷰티·무드 + 한국 여성 전용 51개)를 페이지 커서가 작은 순서대로 라운드로빈 호출합니다. `--preset korean`은 한국 여성 전용 51개만, `--preset base`는 기본 56개만 호출합니다(기본값 `all`).

## AI 오리지널 1745장

- **룩북ON AI 오리지널 1616장** = 자체 제작 41장(l01~l41) + 유래 1575장(l114~l313 + l371~l1745) · **기영님 제공 Gemini 129장**(l42~l113 기존 72장 + 채팅 대기 l314~l370 57장) = **1745장**. v8부터 메일 유래분도 `✨ AI Original · 룩북ON`으로 표기합니다(태그·캡션의 「산이」 문구 제거).
  - **2026-12-27 `[산이] 멋진 남자 일러스트 1~10번` 메일 10장**(l381~l390, `character` 10): 눈 내리는 밤거리 네이비 더블 코트 · 노을 해변 크림 수트와 레트로 카 · 햇살 드는 창가 블랙 수트의 커피 · 붉은 보름달 아래 블랙 레더 가운 · 비 오는 창가 가사를 쓰는 오후 · 햇살 드는 체육관 농구 소년 · 대숲의 검객 푸른 도포 · 노을 고가도로 블랙 바이커 · 서점의 크림 카디건 · 네온 빗길 실버 헤어 테크웨어. 표기 `✨ AI Original · 룩북ON`, 원본 그대로 유지.
  - **2026-12-28 4×5 일러스트 그리드(20명)**(l391~l410, `character` 20): 흰 구분선 픽셀 감지 정밀 크롭(테두리 0px) → 4× LANCZOS + UnsharpMask 고화질 업스케일(848~852×904~908) · 무손실 WebP. 둥근 안경 네이비 카디건 보브 · 애쉬 브라운 웨이브 터틀넥 · 구리빛 보브 주근깨 올리브 니트 · 번 헤어 크림 후디 · 블랙 블레이저 숏 보브 · 진주 헤어핀 블랙 웨이브 · 스트라이프 티 숏헤어 · 양갈래 로우 번 청록 니트 · 하이 포니테일 네이비 스웨트 · 둥근 안경 크림 니트 베스트 · 체스트넛 웨이브 피치 블라우스 · 로우 포니테일 그레이 카디건 · 생머리 베이지 트렌치 · 머스터드 니트 환한 웃음 · 사이드 브레이드 데님 셔츠 · 라벤더 니트 펜던트 · 긴 웨이브 화이트 셔츠 · 양갈래 땋은 머리 레드 스트라이프 · 애쉬 블론드 보브 포레스트 후디 · 안경 웨이브 보브 네이비 가디건.
  - **2026-12-28 밤 메일 5통 55장**(l411~l465, `character` 55): 단발머리 캐릭터 일러스트 23(1/2 12 + 2/2 11, l411~l433) · 여성 연필 스케치 12(대표 시안 2 l434~l435 + 추가 제작본 10 l436~l445) · 웹툰용 흑백 선화 20종(l446~l465 — 시트를 20패널로 정밀 크롭 + 4× 업스케일 824~828×704~708). 일러스트·스케치는 원본 864×1152 그대로 **무손실 WebP**(~0.9MB) + 썸네일 560px, 웹툰 선화도 무손실 WebP(177~414KB) + 썸네일 560px. 표기 `✨ AI Original · 룩북ON`.
  - **2026-12-29 매일 새벽 AI 오리지널 20장**(l466~l485): 캐릭터 일러스트 10장(l466~l475, `character`) + 화보 10장(l476~l485, `fashion` 2 · `hanbok` 2 · `street` 2 · `art` 2 · `arch` 2). 수채화 동화풍 캐릭터(눈 내린 숲 등불 · 벚꽃 궁궐 한복 · 비 오는 카페 창가 · 여름 해안도로 자전거 · 은방울꽃 들판 · 가을 숲 동물 친구들 · 눈 오는 창가 서재 · 별 보는 옥상 망원경 · 벚꽃 아래 봄 소풍 · 여름밤 반딧불이)와 에디토리얼 화보(밀라노 아이보리 실크 트렌치 · 스튜디오 모노크롬 카멜 코트 · 황혼 궁궐 에메랄드 한복 · 봄날 담장 벚꽃 한복 · 비 오는 서울 골목 차콜 블레이저 · 도쿄 뒷골목 레더 재킷 · 빛과 유리 화병 · 붉은 실크의 파도 · 콘크리트 안뜰 · 유리 천장 나선 계단). 원본 PNG는 `/workspace/assets/lookbook_raw/` 보관 · 앱에는 **webp q84** 원본(1024·1152·832px 폭 등) + 썸네일 560px(q80). 비율 3:4 9장 · 4:3 5장 · 1:1 3장 · 2:3 3장. 표기 `✨ AI Original · 룩북ON`.
  - **2026-12-29 메일 「요청하신 캐릭터 이미지 3장 (상황별, 일본 감성, 한국 한복)」 60컷**(l486~l545): 상황별 20(l486~l505, `character`) · 일본 감성 20(l506~l525, `character`) · 한국 한복 20(l526~l545, `hanbok`). 864×1152 4×5 그리드 3장을 테두리·흰 여백 픽셀 감지로 정밀 크롭 → 4× LANCZOS + UnsharpMask 업스케일 → **무손실 WebP**(804~852×864~908) + 썸네일 560px. 표기 `✨ AI Original · 룩북ON`.
  - **2026-12-29 밤 `[산이]` 메일 20통 184장**(l546~l729): `[산이] 훈남 실사 사진` 51~60 · 81~252(182장, 61~80은 미발송) + `[산이] 화보 톤 실사 여성 사진` 51~52(2장). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB · 평균 137.5KB) + 썸네일 560px(q76, 평균 41KB). `fashion` 155 · `street` 27 · `hanbok` 2(전통 궁술 l628 · 다도 l719). 표기 `✨ AI Original · 룩북ON`.
  - **2026-12-29 23:18 `[산이]` 메일 7통 70장**(l730~l799): `[산이] 훈남 실사 사진` 1~50 · 61~80(70장 — 지난 20통 회차의 51~60과 이어져 훈남 1~252 완성). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB · 평균 136.7KB) + 썸네일 560px(q76). `fashion` 41 · `street` 26 · `hanbok` 3(한옥 담장·문 l735 · l739 · l752). 표기 `✨ AI Original · 룩북ON`.
  - **2026-12-30 06:16 `[산이]` 메일 3통 26장**(l800~l825): `[산이] 훈남 실사 사진` 253~260(8장) · `[산이] 화보 톤 실사 여성 사진` 53~60(8장) · 61~70(10장). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB · 평균 128.9KB) + 썸네일 560px(q76). `fashion` 20 · `street` 6(l807 · l809 · l810 · l817 · l819 · l823). 표기 `✨ AI Original · 룩북ON`.
  - **2026-12-30 09:07 `[산이]` 메일 20통 198장**(l826~l1023): `[산이] 화보 톤 실사 여성 사진` 141~338(198장, 331~338은 8장). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB · 평균 144.4KB) + 썸네일 560px(q76). `fashion` 136 · `street` 55 · `hanbok` 7(l833 · l837 · l900 · l928 · l951 · l994 · l1003). 표기 `✨ AI Original · 룩북ON`.
  - **2026-12-30 10:18 `[산이]` 메일 7통 70장**(l1024~l1093): `[산이] 화보 톤 실사 여성 사진` 71~140(70장, 10장 × 7통). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB · 평균 139.6KB) + 썸네일 560px(q76). `fashion` 57 · `street` 12(l1028 · l1037 · l1040 · l1051 · l1054 · l1057 · l1063 · l1064 · l1078 · l1080 · l1090 · l1092) · `hanbok` 1(l1045 한옥 골목). 표기 `✨ AI Original · 룩북ON`.
  - **2026-12-30 14:18 `[산이]` 메일 4통 40장**(l1094~l1133): `패션 잡지 화보 이미지 10장` · `청순한 일본 여성 패션 화보 이미지 10장` ×2 · `청순한 여성 패션 화보 이미지 10장 (1~10번)`(40장, 10장 × 4통). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB · 평균 122.0KB) + 썸네일 560px(q76). `fashion` 30 · `street` 10(l1103 · l1105 · l1109 · l1112 · l1115 · l1118 · l1125 · l1126 · l1129 · l1132). 표기 `✨ AI Original · 룩북ON`.
  - **2026-12-31 14:32~14:50 `[산이]` 메일 28통 274장**(l1134~l1407): `[산이] 화보 톤 실사 여성 사진` 339~615번(608~610 보류). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB · 평균 140.6KB) + 썸네일 560px(q76). `fashion` 174 · `street` 97 · `hanbok` 3(l1163 · l1301 · l1342). 표기 `✨ AI Original · 룩북ON`.
  - **2027-01-01 06:53 매일 새벽 AI 오리지널 20장**(l1408~l1427): 캐릭터 일러스트 10(l1408~l1417, `character`) + 화보 10(l1418~l1427: `fashion` 2 · `hanbok` 2 · `street` 2 · `art` 2 · `arch` 2). 원본 864×1152·832×1248·1024×1024·1152×864 PNG → webp q84 원본 + 썸네일 560px(q80). 4색 HEX 팔레트(k-means)·컬러 태그 4개·3개 언어 제목·캡션·태그 5개. 표기 `✨ AI Original · 룩북ON`.
  - **2027-01-01 19:54~20:04 `[산이]` 메일 20통 198장**(l1428~l1625): `[산이] 화보 톤 실사 여성 사진` 691~888번(889~890 보류 · 20통). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB · 평균 139.3KB) + 썸네일 560px(q76). `fashion` 127 · `street` 71. 표기 `✨ AI Original · 룩북ON`.
  - **2027-01-01 19:51~19:54 화보 메일 9통 78장**(l1626~l1703): `화보 톤 실사 여성 사진` 608~690번(608~610 3장 · 616~630 15장 · 631~690 60장 · 611~615 미발송). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB · 평균 140.8KB) + 썸네일 560px(q76). `fashion` 49 · `street` 29. 표기 `✨ AI Original · 룩북ON`.
  - **2027-01-02 05:52 매일 새벽 AI 오리지널 20장**(l1704~l1723): 캐릭터 일러스트 10(l1704~l1713, `character`) + 화보 10(l1714~l1723: `fashion` 2 · `hanbok` 2 · `street` 2 · `art` 2 · `arch` 2). 원본 864×1152 8 · 832×1248 4 · 1024×1024 4 · 1152×864 4 PNG → webp q84 원본 + 썸네일 560px(q80). 4색 HEX 팔레트(k-means)·컬러 태그 3~4개·3개 언어 제목·캡션·태그 5개. 표기 `✨ AI Original · 룩북ON`.
  - **2027-01-02 07:57~08:00 `[산이]` 화보 메일 3통 22장**(l1724~l1745): `[산이] 화보 톤 실사 여성 사진` 889~890(2장) · 891~900(10장) · 901~910(10장). 전부 864×1152 PNG 원본 → **고화질 WebP 적응 품질**(q88 우선, 장당 ≤180KB · 평균 141.7KB) + 썸네일 560px(q76). `fashion` 18 · `street` 4(l1731 · l1732 · l1740 · l1745). 표기 `✨ AI Original · 룩북ON`.
  - **2026-12-27 `멋진 남성 일러스트 10장` 메일 10장**(l371~l380, `character` 10): 가을 파리 롱코트 · 노을 해안도로 모터사이클 · 파리 카페 테라스 · 네온 골목 테크웨어 · 노을 옥상 후디 · 별빛 기사 · 서재 크림 니트 · 벚꽃 한복 · 스포트라이트 라이브 · 비 오는 거리 트렌치코트. 표기 `✨ AI Original · 룩북ON` (v8 통일), 우하단 ✦ 표식은 그대로 둡니다.
  - **2026-12-27 메일 유래 200장**: 실사 여성 인물·화보 50장(l114~l163, `fashion` 41 · `street` 8 · `hanbok` 1) + 귀여운 여자 일러스트 150장(l164~l313, `character` 145 · `hanbok` 4 · `fashion` 1). v8에서 표기를 `✨ AI Original · 룩북ON`으로 통일했습니다.
  - **채팅 대기 Gemini 57장**(l314~l370): 동화풍 일러스트 24장(`character`) + 수채화 패션 스케치·룩 33장(`fashion`) — `✦ Gemini AI Original` 표기, 원본의 ✦ 표식 유지.
  - **서울 스트릿 데일리룩 9장**(l105~l113)은 2026-12-27 1차 추가분(`fashion` 4 · `street` 5).
- 분포: `character` 384 · `fashion` 917 · `street` 366 · `hanbok` 53 · `arch` 13 · `art` 12.
- 상세 모달에 `✨ AI Original · 룩북ON`(1616장) / `✦ Gemini AI Original`(129장) 출처 표기가 들어가며, 원본 이미지는 크롭하거나 표식을 지우지 않았습니다.

## 구조

```
index.html            앱 셸 (3대 분류 탭 · 보조 필터 · Unsplash 스트립 · 상세 출처 박스)
css/app.css           웜 아이보리 매거진 테마 + 출처 캡션/상세 스타일
js/looks-data.js      AI 오리지널 1745장 메타데이터 (제목·캡션·태그 KO/EN/JA, 팔레트, 카테고리·시즌·컬러·비율)
js/unsplash.js        Unsplash 화보 로더 (meta → 샤드 병렬 로드)
js/i18n.js            KO / EN / JA 문구
js/app.js             3탭 · 필터(카테고리/무드/시즌/컬러) · 메이슨리 · 무한 스크롤 · 출처 캡션 · 상세 모달 · 내 보드 · 슬라이드쇼
data/unsplash_*.json  Unsplash 화보 메타데이터 샤드 + meta 인덱스 (이미지 미포함)
scripts/fetch_unsplash.py  Unsplash 수집·병합·브랜드 필터·스타일 태그 스크립트 (환경변수 UNSPLASH_ACCESS_KEY)
assets/looks/         AI 오리지널 원본 webp 1745장 (l01~l1745) · t/ 썸네일(가로 560)
assets/video/         v38 런던 거리 영상 표지 — london_cover_loop.mp4 (10초 · 2.94MB) · london_cover_poster.webp (720×1280)
icons/                PWA·파비콘 아이콘 8종
manifest.json · sw.js sw.js v45: lookbookon-shell-v45 (앱 껍데기 15개만 프리캐시 · HTML/JS/CSS/JSON 네트워크 우선 · assets/looks 캐시 우선 · assets/video 는 가로채지 않음 · 외부 CDN 직접 로드 · 옛 캐시(v1~v44) 삭제 + 자동 새로고침)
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

검증 항목에는 3대 분류 탭(전체 20,749 · AI 오리지널 1745 · 인물·패션 화보 19,004) · AI Original 표기 통일(`AI Original · 산이` 0건 · 배포 파일에 「산이」/「Sani」 0건 · 룩북ON 1616 + Gemini 129 = 1745) · 삭제한 외부 컬렉션 잔존 텍스트 0건(화면·코드·저장소) ·
Unsplash 19,004장 무한 스크롤 · 명품 브랜드명 0건 · 두 분류 각각의 카드/상세 출처 텍스트와 외부 링크(href·`utm_source=lookbook_on`·`rel="noopener noreferrer"`) ·
팔레트 HEX 원클릭 복사 · 내 보드 저장 · 슬라이드쇼 · KO/EN/JA · 모바일 ISSUE 줄 말줄임 0 · 모바일/데스크톱 콘솔·페이지 에러 0 · 오버플로 0 · 저장소 전체 API 키 문자열 0건이 포함됩니다.

검증 스크린샷: `downloads/lookbook_v5_check_m.png` · `downloads/lookbook_v5_unsplash_m.png` · `downloads/lookbook_v5_ai_m.png` · `downloads/lookbook_v5_d.png` · 산이 배치 `downloads/lookbook_sani_m.png` · `downloads/lookbook_sani_ai_d.png` · 이번 배치 `downloads/lookbook_mail1229_live_m.png` · `downloads/lookbook_mail1229_live_d.png` · 이전 배치 `downloads/lookbook_ai20_1229_m.png` · `downloads/lookbook_ai20_1229_d.png` · `downloads/lookbook_mail55_m.png`

배포: `main` 소스 → `gh-pages` 브랜치 → GitHub Pages.
