/* 룩북ON — AI 오리지널 화보·캐릭터 일러스트 데이터 (42장 · 6개 카테고리 · 다양한 비율)
   100% AI로 새로 만든 오리지널 에디토리얼 화보. 외부 사진·저작물 없음. */
window.LOOKBOOK = {
  categories: ['character', 'fashion', 'hanbok', 'street', 'art', 'arch'],
  seasons: ['spring', 'summer', 'autumn', 'winter', 'all'],
  colors: [
    { key: 'black', hex: '#1B1B1C' },
    { key: 'ivory', hex: '#EFE8DC' },
    { key: 'beige', hex: '#C9B79C' },
    { key: 'grey',  hex: '#8F8F8D' },
    { key: 'navy',  hex: '#1F2B45' },
    { key: 'brown', hex: '#7A5236' },
    { key: 'red',   hex: '#B5522F' },
    { key: 'pink',  hex: '#E6B4BE' },
    { key: 'green', hex: '#4E7A4F' },
    { key: 'blue',  hex: '#6E9FC4' },
    { key: 'gold',  hex: '#D4A441' }
  ],
  looks: [
    {
      id: 'l01', w: 864, h: 1152, cat: 'fashion', season: 'winter',
      colors: ['ivory', 'black', 'beige'],
      palette: ['#E8E0D2', '#1C1B1A', '#B7A48D', '#8C8F94'],
      title: { ko: '파리 새벽, 아이보리 코트', en: 'Ivory Coat at Dawn, Paris', ja: 'パリの夜明け、アイボリーコート' },
      caption: {
        ko: '이른 아침 파리의 자갈길 위, 오버사이즈 아이보리 울 코트와 블랙 터틀넥. 군더더기 없는 실루엣이 도시의 공기를 조용히 눌러앉힌다.',
        en: 'An oversized ivory wool coat layered over a black turtleneck on the cobblestones of Paris at first light — a clean, quiet silhouette that owns the morning air.',
        ja: '早朝のパリの石畳に、オーバーサイズのアイボリーウールコートと黒のタートルネック。無駄のないシルエットが朝の空気を静かに包み込む。'
      },
      tags: {
        ko: ['미니멀', '울코트', '파리', '모닝룩'],
        en: ['minimal', 'wool coat', 'paris', 'morning look'],
        ja: ['ミニマル', 'ウールコート', 'パリ', 'モーニングルック']
      }
    },
    {
      id: 'l02', w: 832, h: 1248, cat: 'fashion', season: 'all',
      colors: ['grey', 'black'],
      palette: ['#4A4A4C', '#1B1B1C', '#8E8B86', '#D6D2CB'],
      title: { ko: '모노크롬 수트의 정석', en: 'The Monochrome Suit', ja: 'モノクロームスーツの美学' },
      caption: {
        ko: '부드러운 스튜디오 조명 아래, 더블 브레스티드 차콜 수트. 어깨선부터 구두 끝까지 흐트러짐 없는 테일러링이 말을 건넨다.',
        en: 'A double-breasted charcoal suit under a single softbox — tailoring that speaks from the shoulder line to the tip of the shoe, not a wrinkle out of place.',
        ja: '柔らかなスタジオライトの下、ダブルブレストのチャコールスーツ。肩のラインから靴の先まで、乱れのないテーラリングが語りかける。'
      },
      tags: {
        ko: ['수트', '테일러링', '모노크롬', '오피스룩'],
        en: ['suit', 'tailoring', 'monochrome', 'office look'],
        ja: ['スーツ', 'テーラリング', 'モノクローム', 'オフィスルック']
      }
    },
    {
      id: 'l03', w: 1152, h: 864, cat: 'fashion', season: 'autumn',
      colors: ['beige', 'brown', 'black'],
      palette: ['#C79A6B', '#1E1C1B', '#D9C3A3', '#8A5A3B'],
      title: { ko: '맨해튼 아침의 카멜 코트', en: 'Camel Coat, Manhattan Morning', ja: 'マンハッタンの朝、キャメルコート' },
      caption: {
        ko: '낮게 깔린 아침 햇살이 뉴욕의 거리를 물들인다. 블랙 터틀넥 위로 길게 떨어지는 카멜 코트, 걸음마다 공기가 따라온다.',
        en: 'Low morning sun spills across a New York street. A long camel coat over a black turtleneck, and the city follows every stride.',
        ja: '低く差し込む朝日がニューヨークの街を染める。黒のタートルネックに長く落ちるキャメルコート。歩むたびに空気がついてくる。'
      },
      tags: {
        ko: ['카멜코트', '뉴욕', '스트릿', '가을 무드'],
        en: ['camel coat', 'new york', 'street', 'autumn mood'],
        ja: ['キャメルコート', 'ニューヨーク', 'ストリート', '秋のムード']
      }
    },
    {
      id: 'l04', w: 1024, h: 1024, cat: 'fashion', season: 'spring',
      colors: ['pink', 'ivory', 'black'],
      palette: ['#E9C6C2', '#F1E9E4', '#17171A', '#C9A7A2'],
      title: { ko: '블러시 스튜디오의 오후', en: 'Blush Studio Afternoon', ja: 'ブラッシュスタジオの午後' },
      caption: {
        ko: '발그레한 핑크 배경 앞, 크림 와이드 팬츠와 블랙 실크 블라우스. 힘을 뺀 자세에서 오히려 우아함이 흘러나온다.',
        en: 'Cream wide-leg trousers and a black silk blouse against a soft blush backdrop. Elegance that slips out of a pose at ease.',
        ja: '淡いピンクの背景に、クリームのワイドパンツと黒のシルクブラウス。力を抜いた姿勢からこそ、優雅さがこぼれ出す。'
      },
      tags: {
        ko: ['와이드팬츠', '실크', '파스텔', '스프링'],
        en: ['wide trousers', 'silk', 'pastel', 'spring'],
        ja: ['ワイドパンツ', 'シルク', 'パステル', '春']
      }
    },
    {
      id: 'l05', w: 864, h: 1152, cat: 'hanbok', season: 'autumn',
      colors: ['navy', 'ivory', 'brown'],
      palette: ['#26324E', '#EFE7D9', '#6B4A32', '#C9A85C'],
      title: { ko: '한옥 마당의 골든아워', en: 'Golden Hour in the Hanok Courtyard', ja: '韓屋の中庭、ゴールデンアワー' },
      caption: {
        ko: '기와와 목창 사이로 노을이 번진다. 딥 네이비 저고리와 아이보리 치마, 모던하게 다듬은 선이 고즈넉한 마당을 걸는다.',
        en: 'Sunset glows between the tiles and wooden doors. A deep navy jeogori and ivory skirt, modern lines walking a serene courtyard.',
        ja: '瓦と木の窓のあいだから夕日がにじむ。深いネイビーのチョゴリとアイボリーのチマ、洗練されたラインが静かな中庭を歩く。'
      },
      tags: {
        ko: ['한복', '한옥', '골든아워', '네이비'],
        en: ['hanbok', 'hanok', 'golden hour', 'navy'],
        ja: ['韓服', '韓屋', 'ゴールデンアワー', 'ネイビー']
      }
    },
    {
      id: 'l06', w: 1152, h: 864, cat: 'hanbok', season: 'winter',
      colors: ['ivory', 'grey', 'brown'],
      palette: ['#F3EFE8', '#5C6068', '#7A5B3E', '#DDE3EA'],
      title: { ko: '처마 끝, 겨울의 그림자', en: 'Winter Shadow at the Eaves', ja: '軒先の、冬の影' },
      caption: {
        ko: '하얀 회벽 위로 기와 처마가 그린 곡선, 매화 가지 하나. 소리를 낮춘 겨울의 정물 같은 풍경.',
        en: 'The curve of a tiled eave drawn on a white plaster wall, with a single plum branch. A winter scene that asks you to lower your voice.',
        ja: '白い漆喰壁に描かれた瓦屋根の曲線と、一枝の梅。声を落としたくなるような冬の静物画。'
      },
      tags: {
        ko: ['기와', '회벽', '매화', '겨울 정취'],
        en: ['tile roof', 'plaster wall', 'plum branch', 'winter calm'],
        ja: ['瓦', '漆喰壁', '梅', '冬の風情']
      }
    },
    {
      id: 'l07', w: 1024, h: 1024, cat: 'hanbok', season: 'all',
      colors: ['ivory', 'beige', 'brown'],
      palette: ['#EDE8DE', '#CBB99C', '#8A6A4A', '#D8D2C6'],
      title: { ko: '달항아리와 마른 가지', en: 'Moon Jar and a Dried Branch', ja: '月壺と枯れ枝' },
      caption: {
        ko: '창가 빛을 머금은 달항아리, 소박한 나무 탁자 위의 마른 가지. 비움을 아는 그릇의 아름다움.',
        en: 'A moon jar holding the window light, a dried branch on a bare wooden table. The beauty of a vessel that knows how to be empty.',
        ja: '窓の光をたたえた月壺、素朴な木の卓の上の枯れ枝。空っぽであることを知る器の美しさ。'
      },
      tags: {
        ko: ['달항아리', '도자기', '미니멀', '와비사비'],
        en: ['moon jar', 'ceramic', 'minimal', 'wabi-sabi'],
        ja: ['月壺', '陶磁器', 'ミニマル', 'わびさび']
      }
    },
    {
      id: 'l08', w: 832, h: 1248, cat: 'hanbok', season: 'winter',
      colors: ['navy', 'black', 'ivory'],
      palette: ['#1D2438', '#121214', '#E8E2D8', '#C58E4C'],
      title: { ko: '궁궐의 블루아워', en: 'Blue Hour at the Palace', ja: '宮殿のブルーアワー' },
      caption: {
        ko: '해가 진 직후, 돌다리 위에 선 실루엣. 검은 한복 치마와 아이보리 저고리, 등불이 하나둘 켜진다.',
        en: 'Just after sundown, a silhouette on a stone bridge. A black hanbok skirt and ivory jeogori, lanterns coming on one by one.',
        ja: '日が沈んだ直後、石橋に立つシルエット。黒い韓服のチマとアイボリーのチョゴリ、灯りが一つ、また一つ灯る。'
      },
      tags: {
        ko: ['한복', '궁궐', '블루아워', '등불'],
        en: ['hanbok', 'palace', 'blue hour', 'lanterns'],
        ja: ['韓服', '宮殿', 'ブルーアワー', '灯り']
      }
    },
    {
      id: 'l09', w: 864, h: 1152, cat: 'street', season: 'winter',
      colors: ['ivory', 'brown', 'black'],
      palette: ['#E3D6BF', '#46382C', '#1B1A19', '#E0A458'],
      title: { ko: '성수의 겨울 밤, 크림 니트', en: 'Cream Knit, Seongsu Winter Night', ja: '聖水の冬の夜、クリームニット' },
      caption: {
        ko: '붉은 벽돌 골목에 쌓인 겨울 공기. 오버핏 크림 니트 스웨터와 레더 부츠, 카페 불빛이 어깨를 데운다.',
        en: 'Winter air settles in a red-brick alley. An oversized cream knit sweater and leather boots, café windows warming the shoulder.',
        ja: '赤レンガの路地に澄んだ冬の空気。オーバーサイズのクリームニットとレザーブーツ、カフェの灯りが肩を温める。'
      },
      tags: {
        ko: ['니트', '성수', '겨울밤', '스트릿'],
        en: ['knit', 'seongsu', 'winter night', 'street'],
        ja: ['ニット', '聖水', '冬の夜', 'ストリート']
      }
    },
    {
      id: 'l10', w: 832, h: 1248, cat: 'street', season: 'autumn',
      colors: ['navy', 'green', 'pink'],
      palette: ['#12233A', '#D44A7A', '#2FA39A', '#1A1A1F'],
      title: { ko: '도쿄 골목, 네온비', en: 'Neon Rain in a Tokyo Alley', ja: '東京の路地、ネオンの雨' },
      caption: {
        ko: '비에 젖은 좁은 골목, 우산 하나. 긴 코트와 네온의 반사가 밤을 무대로 바꾼다.',
        en: 'A narrow rain-slicked alley and a single umbrella. A long coat and neon reflections turn the night into a stage.',
        ja: '雨に濡れた細い路地と、一本の傘。長いコートとネオンの反射が、夜を舞台に変える。'
      },
      tags: {
        ko: ['도쿄', '네온', '우천', '시네마틱'],
        en: ['tokyo', 'neon', 'rainy', 'cinematic'],
        ja: ['東京', 'ネオン', '雨', 'シネマティック']
      }
    },
    {
      id: 'l11', w: 1024, h: 1024, cat: 'street', season: 'autumn',
      colors: ['beige', 'brown', 'red'],
      palette: ['#C8A779', '#B5522F', '#7A4A2A', '#E7B76A'],
      title: { ko: '가을 가로수의 트렌치', en: 'Trench Coat on an Autumn Avenue', ja: '秋の並木道、トレンチコート' },
      caption: {
        ko: '낙엽이 깔린 대로, 클래식 트렌치 코트. 황금빛 역광이 어깨 너머로 길게 떨어진다.',
        en: 'A classic trench on a boulevard of fallen leaves. Golden backlight stretches long over the shoulder.',
        ja: '落ち葉の敷き詰められた並木道に、クラシックなトレンチコート。黄金色の逆光が肩越しに長く伸びる。'
      },
      tags: {
        ko: ['트렌치코트', '낙엽', '가을', '역광'],
        en: ['trench coat', 'fallen leaves', 'autumn', 'backlight'],
        ja: ['トレンチコート', '落ち葉', '秋', '逆光']
      }
    },
    {
      id: 'l12', w: 1152, h: 864, cat: 'street', season: 'summer',
      colors: ['ivory', 'blue', 'pink'],
      palette: ['#F6F2EA', '#58B0C4', '#D0798F', '#EBDCC4'],
      title: { ko: '지중해 테라스의 린넨', en: 'Linen on a Mediterranean Terrace', ja: '地中海のテラス、リネン' },
      caption: {
        ko: '햇살 가득한 테라스, 하얀 리넨 드레스 너머로 에메랄드빛 바다. 부겐빌레아가 여름의 문을 연다.',
        en: 'A sunlit terrace, a white linen dress, and an emerald sea beyond. Bougainvillea opens the door to summer.',
        ja: '日差しあふれるテラス、白いリネンのワンピースの向こうにエメラルドの海。ブーゲンビリアが夏の扉を開く。'
      },
      tags: {
        ko: ['린넨', '여름', '지중해', '휴양지'],
        en: ['linen', 'summer', 'mediterranean', 'resort'],
        ja: ['リネン', '夏', '地中海', 'リゾート']
      }
    },
    {
      id: 'l13', w: 864, h: 1152, cat: 'art', season: 'spring',
      colors: ['pink', 'ivory', 'beige'],
      palette: ['#F0C3CE', '#D9B5DD', '#F6D8C2', '#B7B3D6'],
      title: { ko: '파스텔 방의 둥근 거울', en: 'Round Mirror in a Pastel Room', ja: 'パステルの部屋の丸い鏡' },
      caption: {
        ko: '분홍빛 사막의 방, 구름으로 이어진 계단과 둥근 거울. 꿈의 문법으로 지은 공간.',
        en: 'A pink desert room, stairs leading to the clouds, and a round mirror — a space built with the grammar of dreams.',
        ja: 'ピンクの砂漠の部屋、雲へと続く階段、そして丸い鏡。夢の文法で建てられた空間。'
      },
      tags: {
        ko: ['초현실', '파스텔', '거울', '꿈'],
        en: ['surreal', 'pastel', 'mirror', 'dream'],
        ja: ['シュール', 'パステル', '鏡', '夢']
      }
    },
    {
      id: 'l14', w: 832, h: 1248, cat: 'art', season: 'winter',
      colors: ['gold', 'black'],
      palette: ['#D9A441', '#F3D489', '#1A1614', '#7A5A2E'],
      title: { ko: '빛의 비, 황금빛 설치', en: 'Rain of Light, Golden Installation', ja: '光の雨、黄金のインスタレーション' },
      caption: {
        ko: '어둠 속에서 쏟아지는 수만 가닥의 빛. 그 안에 선 그림자 하나가 작품의 중심이 된다.',
        en: 'Tens of thousands of glowing strands pour through the dark. A single figure in the middle becomes the centre of the piece.',
        ja: '闇に降りそそぐ幾万本の光の糸。その中に立つ一つの影が、作品の中心になる。'
      },
      tags: {
        ko: ['설치미술', '빛', '골드', '몰입형'],
        en: ['installation', 'light', 'gold', 'immersive'],
        ja: ['インスタレーション', '光', 'ゴールド', '没入']
      }
    },
    {
      id: 'l15', w: 1024, h: 1024, cat: 'art', season: 'spring',
      colors: ['blue', 'ivory'],
      palette: ['#BFD4E0', '#F5F2EC', '#A7C0CE', '#DCE6EB'],
      title: { ko: '접힌 종이와 유리의 형태', en: 'Folded Paper, Flowing Glass', ja: '折り紙とガラスの形態' },
      caption: {
        ko: '접힌 종이처럼 흐르는 투명한 유리, 연한 하늘색 바닥 위. 빛이 형태를 다정하게 감싼다.',
        en: 'Translucent glass flowing like folded paper on a pale blue surface. Light cradling form, gently.',
        ja: '折り紙のように流れる透明なガラス、淡い水色の床の上。光がかたちを優しく包み込む。'
      },
      tags: {
        ko: ['조형', '유리', '미니멀', '파스텔'],
        en: ['sculpture', 'glass', 'minimal', 'pastel'],
        ja: ['造形', 'ガラス', 'ミニマル', 'パステル']
      }
    },
    {
      id: 'l16', w: 1152, h: 864, cat: 'art', season: 'summer',
      colors: ['pink', 'ivory', 'blue'],
      palette: ['#EBC8C6', '#C9B6D9', '#F5E3D5', '#E3A9A0'],
      title: { ko: '분홍 소금호수 위의 문', en: 'A Door on the Pink Salt Flat', ja: 'ピンクの塩湖に立つ扉' },
      caption: {
        ko: '하늘을 그대로 담은 소금밭, 그 한가운데 홀로 선 하얀 문. 한 번 열면 어디로든 갈 수 있을 것 같은.',
        en: 'A salt flat mirroring the sky, and one white door standing alone at its centre. As if opening it could take you anywhere.',
        ja: '空を映す塩の大地、その真ん中にぽつんと立つ白い扉。開ければどこへでも行けそうな。'
      },
      tags: {
        ko: ['초현실', '소금호수', '문', '파스텔'],
        en: ['surreal', 'salt flat', 'door', 'pastel'],
        ja: ['シュール', '塩湖', '扉', 'パステル']
      }
    },
    {
      id: 'l17', w: 864, h: 1152, cat: 'arch', season: 'all',
      colors: ['grey', 'blue'],
      palette: ['#9A9A98', '#C9C6C0', '#6E7E8F', '#2E2E2E'],
      title: { ko: '콘크리트와 한 줄기 빛', en: 'Concrete and a Slant of Light', ja: 'コンクリートと一筋の光' },
      caption: {
        ko: '거친 콘크리트 벽을 비스듬히 가르는 햇빛. 최소한의 면과 선이 만드는 브루탈리즘의 정적.',
        en: 'Sunlight cutting diagonally across a raw concrete wall. The stillness of brutalism in the fewest planes and lines.',
        ja: '荒いコンクリートの壁を斜めに切る陽射し。最小限の面と線がつくるブルータリズムの静寂。'
      },
      tags: {
        ko: ['콘크리트', '브루탈리즘', '빛', '미니멀'],
        en: ['concrete', 'brutalism', 'light', 'minimal'],
        ja: ['コンクリート', 'ブルータリズム', '光', 'ミニマル']
      }
    },
    {
      id: 'l18', w: 832, h: 1248, cat: 'arch', season: 'summer',
      colors: ['green', 'ivory', 'blue'],
      palette: ['#4E7A4F', '#E9EEF0', '#A9C0C9', '#8A9A8A'],
      title: { ko: '유리 아트리움의 초록 벽', en: 'Green Wall of the Glass Atrium', ja: 'ガラスアトリウムの緑の壁' },
      caption: {
        ko: '유리 지붕으로 쏟아지는 하얀 낮빛, 수직 정원의 초록. 도시 한가운데의 숨 쉬는 공간.',
        en: 'White daylight pouring through a glass roof, a vertical garden of green. A breathing space in the middle of the city.',
        ja: 'ガラスの屋根から降りそそぐ白い昼光、垂直の庭の緑。街の真ん中に息づく空間。'
      },
      tags: {
        ko: ['아트리움', '유리', '수직정원', '건축'],
        en: ['atrium', 'glass', 'vertical garden', 'architecture'],
        ja: ['アトリウム', 'ガラス', '垂直庭園', '建築']
      }
    },
    {
      id: 'l19', w: 1152, h: 864, cat: 'arch', season: 'autumn',
      colors: ['brown', 'beige', 'gold'],
      palette: ['#8A5B3A', '#D9B98A', '#D9A441', '#F1E3C9'],
      title: { ko: '책 냄새 나는 서재 카페', en: 'A Library Café That Smells of Books', ja: '本の匂いがする書斎カフェ' },
      caption: {
        ko: '천장까지 닿은 나무 책장, 샹들리에 대신 황동 펜던트. 창가 팔걸이 의자에 앉아 오후를 통째로 읽는다.',
        en: 'Wooden shelves reaching the ceiling, brass pendants instead of a chandelier. Sit in the window armchair and read the whole afternoon away.',
        ja: '天井まで届く木の本棚、シャンデリアの代わりに真鍮のペンダント。窓際の肘掛け椅子で午後を丸ごと読む。'
      },
      tags: {
        ko: ['서재', '카페', '인테리어', '우드'],
        en: ['library', 'cafe', 'interior', 'wood'],
        ja: ['書斎', 'カフェ', 'インテリア', 'ウッド']
      }
    },
    {
      id: 'l20', w: 1024, h: 1024, cat: 'arch', season: 'all',
      colors: ['ivory', 'grey'],
      palette: ['#F4F1EA', '#D8D3CB', '#B5AEA3', '#F0E6D6'],
      title: { ko: '하얀 나선 계단', en: 'White Spiral Staircase', ja: '白い螺旋階段' },
      caption: {
        ko: '벽처럼 휘어 오르는 계단, 우아한 곡선미. 빛과 그림자가 조각처럼 내려앉는다.',
        en: 'A staircase curling upward like a wall, graceful curves. Light and shadow settle like sculpture.',
        ja: '壁のように曲がり上がる階段、優雅な曲線美。光と影が彫刻のように降りてくる。'
      },
      tags: {
        ko: ['계단', '화이트', '미니멀', '인테리어'],
        en: ['staircase', 'white', 'minimal', 'interior'],
        ja: ['階段', 'ホワイト', 'ミニマル', 'インテリア']
      }
    },
    {
      id: 'l21', w: 864, h: 1152, cat: 'arch', season: 'spring',
      colors: ['ivory', 'beige', 'brown'],
      palette: ['#F2ECE1', '#D9C7A8', '#A9825B', '#EDE3D2'],
      title: { ko: '아침 햇살 드는 베드룸', en: 'Bedroom in Morning Sun', ja: '朝日差し込むベッドルーム' },
      caption: {
        ko: '시어 커튼 사이로 스며드는 봄 아침. 리넨 침구와 라탄 협탁, 갈대꽃 한 송이의 조용한 사치.',
        en: 'Spring morning seeping through sheer curtains. Linen bedding, a rattan nightstand, and one stem of pampas grass — quiet luxury.',
        ja: 'シアーカーテンの間からしみ込む春の朝。リネンの寝具にラタンのナイトテーブル、パンパスグラスの一枝という静かな贅沢。'
      },
      tags: {
        ko: ['베드룸', '리넨', '라탄', '조용한 사치'],
        en: ['bedroom', 'linen', 'rattan', 'quiet luxury'],
        ja: ['ベッドルーム', 'リネン', 'ラタン', '静かな贅沢']
      }
    },
    {
      id: 'l22', w: 864, h: 1152, cat: 'character', season: 'spring',
      colors: ['blue', 'ivory', 'gold'],
      palette: ['#B9B4DA', '#F0EAF7', '#E9D9A8', '#6E6A9E'],
      title: { ko: '달빛 정원의 수채화 소녀', en: 'Watercolor Girl in the Moonlit Garden', ja: '月明かりの庭の水彩少女' },
      caption: {
        ko: '보랏빛 등나무가 흐드러진 달빛 정원, 은발의 소녀가 손끝에 반딧불을 모은다. 번지는 물감처럼 부드러운 밤의 판타지.',
        en: 'Under a canopy of wisteria and moonlight, a silver-haired girl gathers fireflies at her fingertips — a night fantasy soft as bleeding watercolor.',
        ja: '藤の花が咲き誇る月明かりの庭で、銀髪の少女が指先に蛍を集める。にじむ水彩のようにやわらかな夜のファンタジー。'
      },
      tags: {
        ko: ['판타지', '수채화', '달빛', '소녀'],
        en: ['fantasy', 'watercolor', 'moonlight', 'girl'],
        ja: ['ファンタジー', '水彩', '月光', '少女']
      }
    },
    {
      id: 'l23', w: 864, h: 1152, cat: 'character', season: 'spring',
      colors: ['pink', 'ivory', 'green'],
      palette: ['#F4C6CE', '#DCEEE4', '#EFE6DA', '#B9838E'],
      title: { ko: '벚꽃 담장 아래, 봄 한복 소녀', en: 'Spring Hanbok Girl under Cherry Blossoms', ja: '桜の塀の下、春の韓服の少女' },
      caption: {
        ko: '기와 담장 너머로 벚꽃이 쏟아진다. 연분홍 치마와 민트 저고리를 입은 소녀가 꽃잎을 받으며 미소 짓는다.',
        en: 'Cherry blossoms spill over a tiled wall. A girl in a blush-pink skirt and mint jeogori smiles as the petals fall around her.',
        ja: '瓦の塀から桜がこぼれ落ちる。桃色のチマとミントのチョゴリを着た少女が、花びらを受け止めながらほほえむ。'
      },
      tags: {
        ko: ['한복', '벚꽃', '봄', '소녀'],
        en: ['hanbok', 'cherry blossom', 'spring', 'girl'],
        ja: ['韓服', '桜', '春', '少女']
      }
    },
    {
      id: 'l24', w: 864, h: 1152, cat: 'character', season: 'autumn',
      colors: ['beige', 'brown', 'ivory'],
      palette: ['#C9A77E', '#6E4B33', '#EFE3D0', '#3B3530'],
      title: { ko: '창가의 카페, 크림 니트', en: 'Window Café, Cream Knit', ja: '窓辺のカフェ、クリームニット' },
      caption: {
        ko: '큰 창으로 거리 불빛이 들어오는 골목 카페. 크림 니트를 입은 그녀가 따뜻한 라테를 두 손으로 감싼다.',
        en: 'Street lights drift through the big window of a corner café. Wrapped in a cream knit, she cups a warm latte with both hands.',
        ja: '大きな窓から街の灯りが差し込む路地のカフェ。クリーム色のニットを着た彼女が、温かいラテを両手で包む。'
      },
      tags: {
        ko: ['카페', '니트', '가을', '감성'],
        en: ['cafe', 'knit', 'autumn', 'cozy'],
        ja: ['カフェ', 'ニット', '秋', '情緒']
      }
    },
    {
      id: 'l25', w: 864, h: 1152, cat: 'character', season: 'winter',
      colors: ['navy', 'gold', 'blue'],
      palette: ['#1C2A52', '#E7C46A', '#3B4C7E', '#DCE6F5'],
      title: { ko: '별빛 등불을 든 요정 마법사', en: 'Starlight Fairy Mage', ja: '星明かりのランタンを持つ妖精魔導士' },
      caption: {
        ko: '눈 덮인 언덕 위, 별빛 등불을 든 요정이 투명한 날개를 펼친다. 짙은 남색 망토에 금빛 별가루가 흩날린다.',
        en: 'Above a snow-covered hill, a fairy mage with luminous wings lifts a star lantern. Gold stardust drifts from her midnight-blue cape.',
        ja: '雪の丘の上、星明かりのランタンを掲げた妖精が透き通る翼を広げる。紺のマントから金色の星屑が舞う。'
      },
      tags: {
        ko: ['요정', '마법사', '별빛', '겨울'],
        en: ['fairy', 'mage', 'starlight', 'winter'],
        ja: ['妖精', '魔導士', '星明かり', '冬']
      }
    },
    {
      id: 'l26', w: 1152, h: 864, cat: 'character', season: 'summer',
      colors: ['green', 'brown', 'beige'],
      palette: ['#7FA36B', '#C99A62', '#EADFC6', '#8C6A45'],
      title: { ko: '숲속 티파티, 동물 친구들', en: 'Forest Tea Party with Animal Friends', ja: '森のティーパーティー、どうぶつたち' },
      caption: {
        ko: '햇살 드는 숲속 공터, 곰과 여우와 토끼와 고슴도치가 돗자리를 펴고 티파티를 연다. 따뜻한 동화책 한 장면.',
        en: 'In a sunlit forest clearing, a bear, a fox, a rabbit and a hedgehog spread a blanket for a tea party — a page from a warm storybook.',
        ja: '陽だまりの森の空地で、くま・きつね・うさぎ・はりねずみがレジャーシートを広げてティーパーティー。温かな絵本の一頁。'
      },
      tags: {
        ko: ['동물', '동화', '숲', '티파티'],
        en: ['animals', 'storybook', 'forest', 'tea party'],
        ja: ['動物', '童話', '森', 'ティーパーティー']
      }
    },
    {
      id: 'l27', w: 864, h: 1152, cat: 'character', season: 'autumn',
      colors: ['gold', 'brown', 'red'],
      palette: ['#E2B33C', '#8B4A2B', '#F2E3B8', '#5A4632'],
      title: { ko: '은행잎 비 오는 가을 길', en: 'Ginkgo Leaves on an Autumn Avenue', ja: '銀杏の葉が舞う秋の道' },
      caption: {
        ko: '노란 은행나무가 터널을 이룬 길. 러스트빛 코트를 입은 그녀가 바람에 흩날리는 잎 사이를 걷는다.',
        en: 'Golden ginkgo trees form a tunnel overhead. In a rust-colored coat, she walks through leaves scattered by the wind.',
        ja: '黄色い銀杏がトンネルを作る道。ラスト色のコートを着た彼女が、風に舞う葉の間を歩く。'
      },
      tags: {
        ko: ['은행나무', '가을', '코트', '산책'],
        en: ['ginkgo', 'autumn', 'coat', 'walk'],
        ja: ['銀杏', '秋', 'コート', '散歩']
      }
    },
    {
      id: 'l28', w: 864, h: 1152, cat: 'character', season: 'winter',
      colors: ['ivory', 'blue', 'grey'],
      palette: ['#E8EEF2', '#9FB8CC', '#FFFFFF', '#B24A3F'],
      title: { ko: '눈 내리는 소나무 숲의 소녀', en: 'Girl in the Snowy Pine Forest', ja: '雪降る松林の少女' },
      caption: {
        ko: '소리 없이 눈이 쌓이는 소나무 숲. 흰 코트와 빨간 장갑을 한 소녀가 눈송이를 두 손에 받는다.',
        en: 'Snow settles silently in a pine forest. A girl in a white coat and red mittens catches snowflakes in her cupped hands.',
        ja: '静かに雪が積もる松林。白いコートと赤いミトンの少女が、両手に雪の花を受け止める。'
      },
      tags: {
        ko: ['겨울', '눈', '소나무', '소녀'],
        en: ['winter', 'snow', 'pine', 'girl'],
        ja: ['冬', '雪', '松', '少女']
      }
    },
    {
      id: 'l29', w: 864, h: 1152, cat: 'character', season: 'summer',
      colors: ['blue', 'ivory', 'beige'],
      palette: ['#5FA8D3', '#F4EFE3', '#D9C29A', '#FFFFFF'],
      title: { ko: '여름 바다, 밀짚모자', en: 'Summer Sea, Straw Hat', ja: '夏の海、麦わら帽子' },
      caption: {
        ko: '하얀 파도가 밀려오는 해변 산책로. 린넨 원피스에 밀짚모자를 눌러쓴 그녀의 여름이 반짝인다.',
        en: 'White waves roll in along the boardwalk. In a linen dress and straw hat, her summer gleams under a bright blue sky.',
        ja: '白い波が寄せる海辺の遊歩道。リネンのワンピースに麦わら帽子の彼女の夏がきらめく。'
      },
      tags: {
        ko: ['바다', '여름', '밀짚모자', '린넨'],
        en: ['sea', 'summer', 'straw hat', 'linen'],
        ja: ['海', '夏', '麦わら帽子', 'リネン']
      }
    },
    {
      id: 'l30', w: 1024, h: 1024, cat: 'character', season: 'autumn',
      colors: ['brown', 'beige', 'gold'],
      palette: ['#8C6A45', '#D8B77C', '#F1E5CF', '#4E3B2C'],
      title: { ko: '햇살 드는 책방의 독서 소녀', en: 'Reading Girl in the Sunlit Bookshop', ja: '陽だまりの書店で読書する少女' },
      caption: {
        ko: '작은 책방의 창가 자리. 노란 단풍이 창밖에 물들고, 그녀는 무릎 위의 책장을 천천히 넘긴다.',
        en: 'A window seat in a tiny bookshop, golden leaves glowing outside. She turns the pages slowly on her lap, a cup of tea steaming beside her.',
        ja: '小さな書店の窓際の席。外は金色の紅葉、彼女は膝の上の本をゆっくりめくる。そばには湯気の立つ紅茶。'
      },
      tags: {
        ko: ['독서', '책방', '가을', '창가'],
        en: ['reading', 'bookshop', 'autumn', 'window'],
        ja: ['読書', '書店', '秋', '窓辺']
      }
    },
    {
      id: 'l31', w: 756, h: 1344, cat: 'character', season: 'spring',
      colors: ['green', 'ivory', 'beige'],
      palette: ['#9DB79A', '#E8EFE4', '#F6F4EC', '#6E8A6A'],
      title: { ko: '안개 숲의 수채화 정령', en: 'Watercolor Spirit of the Misty Forest', ja: '霧の森の水彩の精霊' },
      caption: {
        ko: '안개가 머문 숲 한가운데, 이끼와 야생화로 머리를 장식한 숲의 정령이 조용히 고개를 든다. 연한 녹색 수채의 여운.',
        en: 'Deep in a misty forest, a gentle spirit crowned with branches and wildflowers lifts her head — a whisper of pale green watercolor.',
        ja: '霧の残る森の奥で、枝と野の花を冠にした精霊が静かに顔を上げる。淡い緑の水彩の余韻。'
      },
      tags: {
        ko: ['정령', '수채화', '숲', '요정'],
        en: ['spirit', 'watercolor', 'forest', 'ethereal'],
        ja: ['精霊', '水彩', '森', '幻想']
      }
    },
    {
      id: 'l32', w: 864, h: 1152, cat: 'fashion', season: 'autumn',
      colors: ['red', 'black'],
      palette: ['#9E1B2E', '#2A2224', '#D9A7A0', '#5B4A3E'],
      title: { ko: '밀라노 황혼, 레드 이브닝', en: 'Crimson Evening in Milan', ja: 'ミラノの夕暮れ、赤のイブニングドレス' },
      caption: {
        ko: '비 내린 뒤 젖은 밀라노의 돌길, 심홍빛 실크 드레스가 가로등 불빛을 끌어안는다. 어둠이 흐르는 실루엣.',
        en: 'On rain-wet cobblestones in Milan at dusk, a crimson silk evening gown gathers the glow of street lamps — a silhouette that lets the dark flow around it.',
        ja: '雨上がりのミラノの石畳、深紅のシルクドレスが街灯の光をまとう。闇が流れるようなシルエット。'
      },
      tags: {
        ko: ['레드드레스', '이브닝', '밀라노', '가을밤'],
        en: ['red dress', 'evening gown', 'milan', 'autumn night'],
        ja: ['レッドドレス', 'イブニング', 'ミラノ', '秋の夜']
      }
    },
    {
      id: 'l33', w: 1152, h: 864, cat: 'fashion', season: 'summer',
      colors: ['ivory', 'blue', 'beige'],
      palette: ['#F3EFE4', '#5A9BC9', '#D7C49E', '#FBF8F1'],
      title: { ko: '리비에라의 화이트 린넨 수트', en: 'White Linen Suit, Riviera', ja: 'リヴィエラの白いリネンスーツ' },
      caption: {
        ko: '레몬 나무와 흰 발코니, 그 너머로 지중해가 반짝인다. 크리스프한 화이트 린넨 수트와 밀짚 햇.',
        en: 'Lemon trees and a white balustrade, the Mediterranean glittering beyond. A crisp white linen suit and a wide-brim straw hat.',
        ja: 'レモンの木と白いバルコニー、その向こうに地中海がきらめく。白いリネンスーツと麦わらのつば広ハット。'
      },
      tags: {
        ko: ['화이트수트', '린넨', '리조트', '여름'],
        en: ['white suit', 'linen', 'resort', 'summer'],
        ja: ['ホワイトスーツ', 'リネン', 'リゾート', '夏']
      }
    },
    {
      id: 'l34', w: 832, h: 1248, cat: 'hanbok', season: 'spring',
      colors: ['pink', 'green', 'red'],
      palette: ['#F2B5BC', '#9BC0AE', '#B4463B', '#E9DFD0'],
      title: { ko: '단청 아래, 봄 한복', en: 'Spring Hanbok under Dancheong', ja: '丹青の下、春の韓服' },
      caption: {
        ko: '단청 물든 궁궐 처마 아래, 연분홍 치마와 연둣빛 저고리. 꽃잎이 돌계단 위로 한 잎 두 잎 내려앉는다.',
        en: 'Beneath the painted dancheong eaves of a palace, a blush skirt and jade jeogori. Petals settle one by one on the stone steps.',
        ja: '丹青に彩られた宮殿の軒下、桃色のチマと若草のチョゴリ。花びらが石段にひとひら、またひとひら舞い降りる。'
      },
      tags: {
        ko: ['한복', '단청', '궁궐', '봄'],
        en: ['hanbok', 'dancheong', 'palace', 'spring'],
        ja: ['韓服', '丹青', '宮殿', '春']
      }
    },
    {
      id: 'l35', w: 1024, h: 1024, cat: 'hanbok', season: 'summer',
      colors: ['green', 'ivory', 'beige'],
      palette: ['#BCD3B4', '#EFE9DC', '#7FA36B', '#5C6B55'],
      title: { ko: '연못가 부채, 여름 한복', en: 'Folding Fan by the Lotus Pond', ja: '蓮池の扇、夏の韓服' },
      caption: {
        ko: '초록 연잎이 가득한 연못가 정자. 연두빛 여름 한복 차림으로 부채를 펼쳐 더위를 식힌다.',
        en: 'A pavilion beside a pond brimming with lotus leaves. In a pale green summer hanbok, she opens a folding fan against the midday heat.',
        ja: '緑の蓮の葉が茂る池のほとりの東屋。淡い緑の夏の韓服姿で、扇を広げて暑さをしのぐ。'
      },
      tags: {
        ko: ['한복', '부채', '연꽃', '여름'],
        en: ['hanbok', 'folding fan', 'lotus', 'summer'],
        ja: ['韓服', '扇', '蓮', '夏']
      }
    },
    {
      id: 'l36', w: 832, h: 1248, cat: 'street', season: 'summer',
      colors: ['black', 'navy', 'red'],
      palette: ['#1B1D22', '#3B4B63', '#C4576A', '#7C8AA0'],
      title: { ko: '비 오는 골목, 블랙 레인코트', en: 'Black Raincoat in the Rainy Alley', ja: '雨の路地、黒のレインコート' },
      caption: {
        ko: '해 질 무렵 골목에 비가 내린다. 네온 간판이 물웅덩이에 번지고, 투명 우산과 블랙 레인코트가 그 속을 걷는다.',
        en: 'Rain falls on a narrow alley at blue hour. Neon signs bleed into the puddles as a clear umbrella and black raincoat pass through.',
        ja: '夕暮れの路地に雨が降る。ネオンの看板が水たまりににじみ、透明な傘と黒のレインコートがその中を歩く。'
      },
      tags: {
        ko: ['레인코트', '우산', '비', '골목'],
        en: ['raincoat', 'umbrella', 'rain', 'alley'],
        ja: ['レインコート', '傘', '雨', '路地']
      }
    },
    {
      id: 'l37', w: 864, h: 1152, cat: 'street', season: 'spring',
      colors: ['blue', 'brown', 'ivory'],
      palette: ['#5E7FA3', '#B56B4A', '#E6D8C3', '#3B4A5C'],
      title: { ko: '뮤럴 벽 앞, 데님 온 데님', en: 'Denim on Denim by the Mural', ja: '壁画の前のデニム・オン・デニム' },
      caption: {
        ko: '벽화가 가득한 뉴욕의 골목. 데님 재킷과 데님 팬츠를 매치한 스트릿 스타일이 봄 햇살을 받는다.',
        en: 'A mural-covered New York wall. Denim jacket over denim jeans, sunglasses on, caught in the bright spring afternoon.',
        ja: '壁画に彩られたニューヨークの路地。デニムジャケットとデニムパンツを合わせたストリートスタイルが、春の日差しを浴びる。'
      },
      tags: {
        ko: ['데님', '뮤럴', '뉴욕', '스트릿'],
        en: ['denim', 'mural', 'new york', 'street style'],
        ja: ['デニム', '壁画', 'ニューヨーク', 'ストリート']
      }
    },
    {
      id: 'l38', w: 1152, h: 864, cat: 'art', season: 'all',
      colors: ['navy', 'gold', 'blue'],
      palette: ['#1E3A8A', '#D4A441', '#2F4FA3', '#F0D58C'],
      title: { ko: '금빛 흐름, 울트라마린', en: 'Golden Flow on Ultramarine', ja: '金の流れ、ウルトラマリン' },
      caption: {
        ko: '짙은 울트라마린 캔버스 위를 금박의 물결이 휘감아 흐른다. 빛을 따라 굴절되는 두께감의 추상 회화.',
        en: 'Ribbons of gold leaf curl across a deep ultramarine canvas — an abstract painting of thick, light-catching currents.',
        ja: '深いウルトラマリンのカンバスの上を、金箔の波がうねり流れる。光に屈折する厚みの抽象画。'
      },
      tags: {
        ko: ['추상', '금박', '블루', '캔버스'],
        en: ['abstract', 'gold leaf', 'blue', 'canvas'],
        ja: ['抽象', '金箔', 'ブルー', 'カンバス']
      }
    },
    {
      id: 'l39', w: 864, h: 1152, cat: 'art', season: 'all',
      colors: ['ivory', 'grey', 'beige'],
      palette: ['#F2F0EB', '#BFBDB8', '#8F8D88', '#3A3936'],
      title: { ko: '조각과 그림자의 갤러리', en: 'Gallery of Sculpture and Shadow', ja: '彫刻と影のギャラリー' },
      caption: {
        ko: '비어 있는 화이트 큐브 갤러리, 대리석 조각이 바닥에 길고 고요한 그림자를 드리운다. 멀리 관객의 실루엣 하나.',
        en: 'An empty white-cube gallery where a marble sculpture casts a long, quiet shadow across the floor, a lone visitor beyond.',
        ja: '静かなホワイトキューブのギャラリー。大理石の彫刻が床に長く静かな影を落とし、遠くに観客の影がひとつ。'
      },
      tags: {
        ko: ['조각', '갤러리', '그림자', '미니멀'],
        en: ['sculpture', 'gallery', 'shadow', 'minimal'],
        ja: ['彫刻', 'ギャラリー', '影', 'ミニマル']
      }
    },
    {
      id: 'l40', w: 1152, h: 864, cat: 'arch', season: 'summer',
      colors: ['ivory', 'beige', 'blue'],
      palette: ['#F4F1EA', '#D8C4A2', '#9DC0DA', '#E8DCC4'],
      title: { ko: '사막의 흰 파빌리온', en: 'White Pavilion in the Desert', ja: '砂漠の白いパビリオン' },
      caption: {
        ko: '끝없이 펼쳐진 모래언덕 위, 기하학적 창을 낸 흰 건물이 하나. 그림자가 사막의 능선을 그린다.',
        en: 'A single white pavilion with sharp geometric apertures stands on endless dunes, its shadows tracing the ridges of the sand.',
        ja: 'どこまでも続く砂丘の上、幾何学の窓を穿った白い建物がひとつ。影が砂漠の稜線を描く。'
      },
      tags: {
        ko: ['파빌리온', '사막', '미니멀', '건축'],
        en: ['pavilion', 'desert', 'minimal', 'architecture'],
        ja: ['パビリオン', '砂漠', 'ミニマル', '建築']
      }
    },
    {
      id: 'l41', w: 832, h: 1248, cat: 'arch', season: 'autumn',
      colors: ['red', 'brown', 'gold'],
      palette: ['#8E4A36', '#C68A52', '#E3C48E', '#3D2E28'],
      title: { ko: '붉은 벽돌 아케이드', en: 'Red Brick Arcade', ja: '赤レンガのアーケード' },
      caption: {
        ko: '아치가 끝없이 이어지는 붉은 벽돌 회랑. 가을 햇살이 아치 창을 지나 바닥에 낙엽과 함께 쏟아진다.',
        en: 'A red brick arcade of endless arches. Autumn light pours through the arched windows, pooling on fallen leaves below.',
        ja: 'アーチがどこまでも続く赤レンガの回廊。秋の日差しがアーチ窓を通り抜け、落ち葉の上に降り注ぐ。'
      },
      tags: {
        ko: ['아케이드', '벽돌', '아치', '가을'],
        en: ['arcade', 'brick', 'arch', 'autumn'],
        ja: ['アーケード', 'レンガ', 'アーチ', '秋']
      }
    },
    {
      id: 'l42', w: 1536, h: 2048, cat: 'character', season: 'summer',
      colors: ['navy', 'pink', 'gold', 'blue'],
      palette: ['#1F2C55', '#E79AA6', '#F2C15C', '#F4E3CF'],
      title: { ko: '여름 밤축제의 불꽃놀이', en: 'Sparkler at Summer Night Festival', ja: '夏祭りの線香花火' },
      caption: {
        ko: '여름 밤축제 등불 아래, 네이비 꽃무늬 유카타 차림으로 스파클러 불꽃을 든 소녀. 따뜻한 수채화풍 오리지널 일러스트 (Gemini AI Original).',
        en: 'Under the lanterns of a summer night festival, a girl in a navy floral yukata holds a glowing sparkler — a warm watercolor-style original illustration (Gemini AI Original).',
        ja: '夏祭りの提灯の下、紺地の花柄浴衣で線香花火を手にする少女。温かな水彩風のオリジナルイラスト（Gemini AI Original）。'
      },
      tags: {
        ko: ['여름밤', '축제', '유카타', '스파클러', 'Gemini AI Original'],
        en: ['summer night', 'festival', 'yukata', 'sparkler', 'Gemini AI Original'],
        ja: ['夏の夜', '夏祭り', '浴衣', '線香花火', 'Gemini AI Original']
      }
    }
  ].map(function (l, i) {
    l.thumb = 'assets/looks/t/' + l.id + '.webp';
    l.src = 'assets/looks/' + l.id + '.webp';
    l.index = i;
    l.ratio = (l.w / l.h).toFixed(3);
    return l;
  })
};
