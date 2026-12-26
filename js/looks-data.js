/* 룩북ON — AI 오리지널 화보 데이터 (21장 · 5개 카테고리 · 4가지 비율)
   100% AI로 새로 만든 오리지널 에디토리얼 화보. 외부 사진·저작물 없음. */
window.LOOKBOOK = {
  categories: ['fashion', 'hanbok', 'street', 'art', 'arch'],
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
    }
  ].map(function (l, i) {
    l.thumb = 'assets/looks/t/' + l.id + '.webp';
    l.src = 'assets/looks/' + l.id + '.webp';
    l.index = i;
    l.ratio = (l.w / l.h).toFixed(3);
    return l;
  })
};
