# -*- coding: utf-8 -*-
"""eunchae13.me 프로젝트 상세 페이지 생성기.
실행: python3 _tools/build_work.py  →  work/<slug>/index.html 생성
내용은 아래 PROJECTS에서 고치면 된다.
"""
import html, os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = lambda s: html.escape(str(s), quote=True)

PROJECTS = [
# ───────────────────────── 01 LightOn
dict(
 slug="lighton-steering", no="01", name="LightOn", kicker="학생 포뮬러 · 프레임 · 서스펜션 · 조향",
 period="2024–26",
 tagline="LEF-25 · LEF-26 프레임·서스펜션·조향 설계",
 intro="홍익대 학생 포뮬러팀 라이트온에서 전기 포뮬러 LEF-25와 LEF-26의 프레임, 서스펜션, 조향 설계를 맡았어요. 프레임 비틀림 강성은 2,838에서 3,101 N·m/deg로 올리면서 중량은 27.7kg 수준으로 유지했어요. 서스펜션 셋업 체계를 54개 조합으로 넓혔고, 타이어 슬립각 분석을 바탕으로 애커먼과 조향 지오메트리를 다시 잡았어요. 벨크랭크·너클 설계와 CNC·레이저 가공 발주도 맡았어요.",
 img="lighton.jpg", alt="라이트온 팀원들이 젖은 서킷 위 포뮬러 두 대 앞에서 찍은 단체사진",
 cap="KSAE 대학생 자작자동차대회, 라이트온 팀",
 role="프레임 · 서스펜션 · 조향 설계 · 가공 발주 총괄",
 links=[], awards=["FSK 2025 스키드패드 3위 (9.707초)","KSAE 2026 내구레이스 완주"],
 chips=["Siemens NX","NX Nastran","MATLAB","Adams/Car","Altair MotionView","Pacejka 타이어 모델","위상최적설계","CNC · 레이저 발주"],
 arch=dict(title="두 세대에 걸쳐 바꾼 것",
  cols=[
   ("LEF-25","2024–25","첫 80kW급 전기 포뮬러",[("전륜 풀로드 전환","경량화 · 무게중심 · ARB 패키징 개선"),("림 오프셋 변경","타이로드-림 간섭 해소, 회전 반경 확보"),("벨크랭크 위상최적","전륜 259g → 105g (−54.4%)"),("범프스티어","최대 toe 변화 0.1386° → 0.0908°"),("프레임 2,838 N·m/deg","메인 롤후프 50mm 낮춰 강성 +5%, 경계조건 재설정")]),
      ("LEF-26","2025–26","신규 제작",[("푸시로드 복귀 · 프레임 재설계","3,101 N·m/deg, 27.73kg"),("셋업 체계","54개 셋업, LLTD 42–62%"),("가변 애커먼","스키드패드 K≈25%, 최대 조향 34.3%"),("조향축 유격 제거","출력축 베어링 하우징 추가"),("벨크랭크 Al7075-T6","194g / 213g, 안전계수 2.44 / 3.37")]),
  ], note="역대 라이트온 프레임 중 가장 높은 비틀림 강성 (LEF-24 대비 +47%)"),
 sections=[
  dict(h="프레임 비틀림 강성", lead="LEF-26은 감속비가 커진 구동계와 전륜 푸시로드 전환으로 프레임 부담이 늘었어요. 목표 롤 강성(998 N·m/deg)의 3배인 3,000 N·m/deg를 목표로 두고, 중량은 30kg 이하로 묶었어요.",
   blocks=[("figs",[("lo-frame.jpg","LEF-26 프레임"),("lo-truss-25.jpg","LEF-25 전면 트러스: 하중점과 트러스가 수직이 아님"),("lo-truss-26.jpg","LEF-26 전면 트러스: 하중점과 수직 배치 (+10.04%)"),("lo-xnode-before.jpg","사각 결합 노드 (비교용)"),("lo-xnode-after.jpg","후방 X 노드 (+31.7%)"),("lo-xnode-jig.jpg","X 노드 용접용 3D 프린팅 지그"),("lo-torsion-fea.jpg","NX Nastran 비틀림 해석"),("lo-torsion-tool.jpg","MATLAB 비틀림 강성 계산기 (3,101 N·m/deg)"),("lo-mount.jpg","LEF-25 구동계 마운트 보강 부위")]),
("math","K_t = T / φ = (F · d) / atan(Δz / (d/2))     [N·m/deg]\n  F: 암 포인트 하중 1,500 N (상하 반대 방향),  d: 좌우 암 포인트 간 거리,  Δz: 측정 변형량\n목표:  K_t ≥ 3 × K_roll(목표 998 N·m/deg) ≈ 3,000 N·m/deg,   프레임 질량 ≤ 30 kg"),
           ("insight","강성을 올리는 가장 싼 방법은 파이프를 더하는 게 아니라 하중 경로를 바로잡는 거였어요. 전면 트러스를 암 포인트와 수직으로만 돌려도 파이프 두께·치수를 그대로 둔 채 +10%가 나왔고, 후방은 X 노드 하나로 +31.7%를 얻으면서 무게는 0.11%만 늘었어요."),
           ("insight","X 노드는 설계 의도와 달리 한 번도 '하나의 노드'로 만들어진 적이 없었어요. 지그로 고정하기 어려운 형상이라 파이프 길이와 노칭만으로 용접해 왔기 때문이에요. 설계 강성은 제작이 따라올 때만 의미가 있어서, 3D 프린팅 지그를 처음 만들어 실제로 단일 노드를 구현했어요."),
("table",["차량","비틀림 강성 (N·m/deg)","프레임 중량"],[["LEF-24","2,104","27.85kg"],["LEF-25","2,838","27.50kg"],["LEF-26","3,101","27.73kg"]]),
           ("cards",[("Front","전면 트러스를 하중점과 수직으로","푸시로드 댐퍼 하드포인트를 받치는 트러스를 암 포인트와 수직으로 배치했어요. 같은 파이프·치수에서 트러스 형상만 바꿔 2,838 → 3,123 (+10.04%)."),
                     ("Rear","후방 X 노드","사각 결합 대비 비틀림 강성 2,354 → 3,101 (+31.7%), 중량은 +0.11%. 지그 없이 용접하던 X 노드를 3D 프린팅 지그로 처음 단일 노드로 제작했어요."),
                     ("Tool","NX Nastran + MATLAB 계산기","하중·암 거리·변형량만 넣으면 비틀림 강성이 바로 나오는 계산 도구를 만들었어요. 최대 15개 케이스를 동시에 처리하고 CSV로 내보내요. 전년 대비 약 30% 많은 케이스를 해석했어요."),
                     ("Mount","구동계 마운트 보강","LEF-25에서 변형이 생긴 구동계 마운트 파이프를 25.4×1.25T에서 1.65T로 바꿔 인장·압축 강도 약 30% 향상."),
                     ("Package","배터리 하부 파이프 재배치","배터리 하부 지지 파이프는 60mm 늘리고 측면 보호구조 하부 파이프는 58.5mm 줄였어요. 코너링 하중 2,000N에서 최대 응력 542MPa < 667MPa (AISI 4340, 안전계수 1.5).")]),
           ("p","전년도 대비 중량은 0.86%(약 0.24kg) 늘었지만 강성은 9.27% 올라, 무게당 강성 효율이 8.33% 좋아졌어요.")]),
  dict(h="프레임 강성의 적정성 검증", lead="통상 기준(롤 강성의 3배)을 그대로 따르지 않고, 프레임 강성이 실제 핸들링 밸런스(LLTD)에 미치는 영향을 직접 계산했어요.",
   blocks=[("math","1/K_eff = 1/K_frame + 1/K_axle        (프레임과 축별 롤 강성을 직렬 스프링으로)\n서스펜션 기여도 = K_eff / K_axle\nLLTD = ΔW_f / (ΔW_f + ΔW_r) × 100 %"),
           ("insight","'프레임 강성은 롤 강성의 3배 이상'이라는 경험칙을 그대로 따르는 대신, 그 경험칙이 지키려는 목적(LLTD를 흐트러뜨리지 않는 것)을 직접 계산했어요. 54개 셋업에서 최대 1.08%p 차이라 셋업 한 칸(약 2.5–4%p)보다 작았고, 그래서 +34% 강성을 위한 무게를 쓰지 않기로 했어요."),
("stats",[("3.1배","기본 셋업 프레임/서스펜션 롤 강성 비"),("최대 1.08%p","54개 셋업 전체의 LLTD 변화 (평균 0.35%p)"),("0.26%p","프레임을 4,160까지 올렸을 때 얻는 개선")]),
           ("p","프레임 강성을 전·후 축 롤 강성과 직렬로 두고 유효 롤 강성을 구해, 강체 가정 대비 LLTD 차이를 54개 셋업 전부에 대해 산출했어요. 가장 단단한 셋업에서 강성비를 3배로 맞추려면 프레임을 34% 더 강하게 만들어야 하지만 이득은 0.26%p에 그쳐서, 그만큼의 중량을 쓰지 않기로 했어요. 비틀림 해석 경계조건도 LEF-25부터 실제 시험처럼 하중이 서스펜션 암 포인트를 거쳐 들어가도록 다시 잡았어요.")]),
  dict(h="서스펜션 셋업 체계 (LEF-26)", lead="LEF-25는 ARB 비중을 줄이면서 스프링을 그대로 둬서 롤 강성과 휠레이트가 부족했고, 피칭과 조향 응답 지연으로 이어졌어요. LEF-26은 롤 억제를 스프링 쪽으로 옮겼어요.",
   blocks=[("figs",[("lo-arb.jpg","3년간 ARB 비율 변화 (후륜 70 → 67 → 12%)"),("lo-lltd.jpg","ARB × 모션비 조합별 LLTD 매트릭스 (MATLAB)")]),
("math","휠레이트  K_w = k_s · MR²\n라이드 주파수  f = (1 / 2π) · √(K_w / m_s)\n롤 강성  K_φ = (K_w,L · t²/2) · (π/180) + K_ARB        [N·m/deg]\n횡하중 이동 (축별)  ΔW = (m_s·a_y·h_RC)/t  +  (K_φ/ΣK_φ)·(m_s·a_y·(h_CG − h_RC))/t  +  (m_u·a_y·r_tire)/t\n                          [기하학적]                  [탄성]                                   [현가하]"),
           ("insight","LEF-25의 문제는 ARB 비중을 줄이면서 스프링을 200 lb/in 그대로 둔 데서 왔어요. 롤 강성과 휠레이트가 함께 부족해져서 코너에서는 차체가 먼저 눕고 나서야 횡 그립이 생겼고, 가감속에서는 피칭이 컸어요. 그래서 LEF-26은 롤 억제를 스프링 쪽으로 옮기고, 모션비를 0.75로 올려 과한 스프링 없이 휠레이트를 확보했어요."),
           ("insight","LLTD를 3성분으로 나눠 보니, LEF-25 계산에서 롤센터 높이로 묶어 버렸던 현가하 질량 성분이 전체 하중 이동의 약 11%였어요. 작아 보이는 단순화가 셋업 판단을 틀리게 할 수 있다는 걸 숫자로 확인했어요."),
           ("insight","Olley의 flat ride 기준(후륜 RF가 전륜보다 10–20% 높을 것)을 보니 LEF-24·25는 모두 반대였어요. 후륜 RF를 올리는 방향이 피칭 억제, 후륜구동 스쿼트 감소, ARB를 줄인 만큼의 롤 강성 확보와 모두 같은 쪽이라, 세 목표가 충돌 없이 한 번에 정렬됐어요."),
("table",["항목","LEF-25 (Neutral)","LEF-26 (Neutral)"],[["스프링 (전/후)","200 / 200 lb/in","250 / 300 lb/in"],["모션비 (전/후)","0.70 / 0.72","0.75 / 0.75"],["라이드 주파수 (전/후)","2.46 / 2.20 Hz","2.87 / 3.21 Hz"],["후륜/전륜 RF 비","89%","111.8%"],["ARB 비중 (후륜)","67%","12%"],["LLTD 가용 범위","39–49%","42–62%"]]),
           ("cards",[("Model","LLTD 3성분 분해","롤센터를 통한 기하학적 이동, 스프링·ARB 탄성 이동, 현가하 질량 이동을 따로 계산해 합쳤어요. LEF-25 방식에서 묶여 있던 현가하 성분이 전체의 약 11%였어요."),
                     ("Setup","54개 셋업 매트릭스","ARB 6조합 × 모션비 9조합을 MATLAB으로 계산해, 오버·뉴트럴·언더스티어를 한 셋업 체계 안에서 고를 수 있게 했어요."),
                     ("RF","Flat Ride · 스쿼트","Olley의 flat ride 기준에 맞춰 후륜 RF를 전륜보다 높였어요. 후륜구동 코너 탈출 시 스쿼트 진폭도 줄여요. 1.5g에서 롤각 약 1.26°.")])]),
  dict(h="조향 설계", lead="LEF-25는 고정 애커먼이라 코스별 슬립각 변화에 대응하기 어려웠고, 큰 조향각에서 외륜 캠버가 양(+)으로 넘어갔고, 조향축 출력축에 유격이 있었어요. LEF-26은 타이어 데이터에서 출발해 조향을 다시 설계했어요.",
   blocks=[("figs",[("lo-tire.jpg","Hoosier 18×7.5-10 슬립각–횡력 곡선 (Pacejka)"),("lo-ackermann.jpg","회전 반경별 애커먼 비율 K"),("lo-gg.jpg","g-g 선도와 스키드패드 · 슬라럼 작동점"),("lo-steer-ratio.jpg","더블 유니버설 조인트 위상별 조향비"),("lo-knuckle-fea.jpg","일체형 너클 타이로드 체결부 해석")]),
("math","정적 하중 이동 (1.5 G 스키드패드)  ΔW = m·a_y·h / t  →  외륜 ≈ 1,156 N, 내륜 ≈ 267 N\n애커먼 비율  K = (δ_in − δ_out) / (δ_in,Ack100 − δ_out) × 100 %\n슬립각  α = δ_실제 − δ_기하 (Pro 애커먼 100% 기준)\n조향 시 외륜 캠버 변화 (Seward)  Δγ = Δγ_caster(−) + Δγ_kingpin(+)"),
           ("insight","애커먼 비율은 정답이 하나인 값이 아니라 회전 반경에 따라 달라져야 했어요. 소반경 헤어핀·슬라럼은 내륜 조향 의존도가 높아 Pro 쪽이, 고속 코너는 내륜이 피크 그립각(8°)을 넘지 않게 Parallel 쪽이 유리해서, 둘 사이를 오가는 가변 비율로 잡았어요."),
           ("insight","가장 조향각이 큰 슬라럼 진입에서도 슬립각이 외륜 2.01°, 내륜 1.31°로 선형 영역(0–2°) 안에 있어요. 선형 영역에서는 핸들을 돌린 만큼 횡력이 비례해서 나오기 때문에, 드라이버가 차의 반응을 예측하기 쉬워요."),
           ("insight","더블 유니버설 조인트는 양 끝 요크 위상에 따라 조향비가 중앙 3.55 ↔ 끝 2.86(상쇄)이 되기도, 2.76 ↔ 4.13(증폭)이 되기도 해요. 상쇄 위상을 고르고 꺾임각을 28°로 대칭으로 맞춰, 코너 진입 중 조향 토크가 갑자기 바뀌지 않게 했어요."),
("steps",[("타이어 해석","Hoosier 43104 데이터를 Pacejka 모델에 넣어 슬립각별 횡력 곡선 도출"),("하중 조건","스키드패드 1.5G에서 외륜 1,156N, 내륜 267N"),("피크 그립각","내륜 약 8°, 외륜 약 12°, 0–2°는 선형 영역"),("애커먼 설계","피크 그립각을 넘지 않는 가변 비율"),("g-g 검증","4륜 마찰원과 g-g 선도에서 실주행 가용 영역(약 70%) 안쪽 확인")]),
           ("table",["조건","회전 반경","애커먼 비율 K"],[["스키드패드 (1.5G)","약 9 m","약 25%"],["8–11 m 구간","8–11 m","24–25%"],["최대 조향 (휠 118°)","약 3.73 m","34.3%"]]),
           ("cards",[("Ackermann","Parallel과 Pro 사이 가변 비율","저속·소반경(헤어핀, 슬라럼)은 Pro 애커먼이, 고속 코너는 내륜이 8°를 넘지 않는 Parallel 쪽이 유리해서 둘 사이를 오가는 구조로 잡았어요. 3D 링크 역산으로 스티어링 30°부터 118°까지 좌우 조향각을 구했어요."),
                     ("Slalom","슬라럼 진입 슬립각","가장 큰 조향이 필요한 슬라럼 진입(약 25km/h, R≈4m)에서 외륜 2.01°, 내륜 1.31°로 둘 다 선형 영역 안이라 조향 입력이 바로 횡력으로 이어져요."),
                     ("Bump steer","범프스티어 최소화","범프 toe-in 구조도 검토했지만 정량 사례가 부족하고 직진 안정성을 우선해 범프스티어를 −0.213°~0.033°로 0에 가깝게 맞췄어요."),
                     ("Shaft","조향축","더블 유니버설 조인트 꺾임각을 30°에서 양쪽 28°로 대칭 배치하고 상쇄 위상을 써서 조향비 변동 폭을 0.69로 줄였어요(증폭 위상 1.37). 출력축에 베어링 하우징을 추가하고 전용 지그로 동심을 맞춰 유격을 없앴어요. 과구속을 피하려고 베어링 1개·구속 파이프 1개로 정했어요."),
                     ("Tie rod","일체형 너클 타이로드 체결부","약 5만 사이클 운용을 예상하고 10⁵ 사이클 피로 강도를 기준으로 해석해 안전율 약 1.6을 확보했어요."),
                     ("LEF-25","림 오프셋 변경","LEF-24는 선회 시 타이로드와 림이 간섭해 최소 회전 반경이 제한됐어요. 이너 6in·아우터 1.25in 림을 이너 5in·아우터 2in로 바꿔 회전 반경을 확보했어요.")])]),
  dict(h="서스펜션 지오메트리와 너클", lead="",
   blocks=[("figs",[("lo-camber.jpg","조향각별 외륜 캠버 변화: LEF-25 vs LEF-26"),("lo-knuckle.jpg","LEF-26 일체형 너클")]),
("math","안티다이브 %  = tan θ_side · (L / h_CG) × 100        (θ_side: 측면 순간중심 각)\n롤 캠버 게인 (스키드패드 1.5 G)  Δγ = Δγ_ride + Δγ_roll · φ = −0.45 + (−0.517 × 1.26°) ≈ −1.1°\n잭킹 포스  F_jack = F_y · (h_RC / (t/2))"),
           ("insight","킹핀각을 줄이면 보통 스크럽 반경이 커져요. 너클의 아우터 포인트 체결부를 다시 설계해서 킹핀각 11.4° → 8.1°와 스크럽 12 → 9.5 mm를 동시에 달성했고, 그 결과 최대 조향에서도 외륜 캠버가 음(−)을 유지해요."),
           ("insight","LEF-25에서 보고된 잭킹(코너에서 차체가 들리는 현상)을 줄이려고 전·후 롤센터 높이차를 줄이고, 횡력이 걸려도 롤센터가 1 mm 이상 움직이지 않게 했어요. 그 결과 총 잭킹 포스가 20.9% 줄었어요."),
("cards",[("LEF-25","풀로드 · 안티다이브","전륜을 푸시로드에서 풀로드로 바꾸고 댐퍼-벨크랭크-로드 하드포인트를 새로 잡았어요. 안티다이브는 28%로 올리고 범프 전 구간에서 일정하게 유지되도록 설계했어요."),
                     ("LEF-26","킹핀 · 스크럽 · 캐스터 트레일","킹핀각 11.4° → 8.1°, 스크럽 반경 12 → 9.5mm, 캐스터 트레일 12.0 → 2.9mm. 최대 조향에서도 외륜 캠버가 음(−)을 유지하고 캠버 변동 폭이 22% 줄었어요."),
                     ("LEF-26","잭킹 포스 −20.9%","전·후 롤센터 높이차를 줄이고 횡력 작용 시 롤센터 변위를 1mm 이내로 유지했어요. 총 잭킹 포스 404.7 → 320.1N. 안티다이브 20 → 27%."),
                     ("LEF-26","너클 · 허브 경량화","일체형 너클로 바꾸고 너클 0.48 → 0.44kg, 허브 0.64 → 0.60kg. 업라이트 강성은 13.4% 향상. Altair MotionView와 Adams/Car로 교차 검증했어요.")])]),
  dict(h="벨크랭크", lead="",
   blocks=[("figs",[("lo-bellcrank.jpg","LEF-26 벨크랭크 (위상최적 트러스 형상)"),("lo-bellcrank-fea.jpg","가장 가혹한 하중 조건의 응력 해석")]),
("math","정적 안전계수  n = S_y / σ_max = 503 / 206 ≈ 2.44 (전륜),  503 / 149 ≈ 3.37 (후륜)\n수정 Goodman  σ_a / S_e + σ_m / S_ut = 1 / n_f        (S_e ≈ 159 MPa, S_ut = 572 MPa)  →  n_f ≈ 1.2 (전), 1.7 (후)"),
           ("insight","형상과 하중을 그대로 두고 재료만 S45C ↔ Al7075-T6로 바꿔 비교했어요. 같은 형상이면 본체 응력은 재료와 무관해서, 안전계수는 항복강도만으로 정해져요. 그래서 더 가벼운 Al7075가 오히려 더 높은 안전계수(1.66 → 2.44)와 64% 경량화를 동시에 줬어요."),
           ("insight","볼트 체결부의 국부 응력은 메시 크기에 따라 계속 커질 수 있어요. 접촉을 강체로 단순화하지 않고 surface-to-surface로 두고, 메시를 1 → 0.1 mm로 줄여 '본체 최대 응력'이 수렴하는 값을 기준으로 삼았어요."),
("stats",[("−54.4%","LEF-25 전륜 · 위상최적 (259 → 105g)"),("−64%","LEF-26 · Al7075-T6 (S45C 541/596g → 194/213g)"),("2.44 / 3.37","LEF-26 전/후 정적 안전계수")]),
           ("p","LEF-26은 모션비가 커지면서 벨크랭크가 커져, 항복강도 503MPa인 Al7075-T6로 바꾸고 하우징까지 한 번의 CNC 가공으로 일체 제작했어요. 푸시로드·드롭링크·댐퍼 하중을 동시에 거는 가장 가혹한 조건에서 NX Nastran으로 해석했고, 볼트 접촉면은 surface-to-surface 접촉으로 두고 메시를 1mm에서 0.1mm까지 줄여 수렴을 확인했어요. 수정 Goodman 기준 피로 안전계수는 전륜 1.2, 후륜 1.7이에요.")]),
  dict(h="가공비 절감", lead="",
   blocks=[("insight","같은 도면이어도 발주 묶음과 업체에 따라 가격이 크게 달라져요. 가공 방식별로 부품을 다시 묶고 견적을 비교하는 것만으로 23.9%를 줄였고, 규격품은 가공 발주에서 빼서 따로 샀어요."),
("stats",[("389만원","기존 BOM 기준 가공비"),("296만원","재발주 가공비"),("−23.9%","절감률")]),
           ("p","부품을 가공 방식별로 다시 묶어 견적을 받고, 기존 업체 대신 새 가공업체를 직접 찾아 계약했어요. 왼나사 잼너트 같은 규격품은 가공 발주에서 빼고 따로 조달했어요.")]),
  dict(h="대회 기록", lead="",
   blocks=[("table",["연도","대회","결과"],[["2026","KSAE 대학생 자작자동차대회 · LEF-26","내구레이스 완주"],["2025","KSAE 대학생 자작자동차대회 (FSK) · LEF-25","동적 이벤트 전 종목 참가, 스키드패드 3위 (9.707초)"]])]),
 ]),
# ───────────────────────── 02 Reboot
dict(
 slug="reboot", no="02", name="Reboot", kicker="의료기기 · 기구 · PCB", period="2026",
 tagline="파킨슨 환자용 스마트 지팡이",
 intro="사용자별 IMU 데이터를 받는 의료용 지팡이예요. 키에 맞춰 늘어나는 카본 몸통과 반으로 열리는 손잡이를 설계하고, 손잡이와 끝단에 들어가는 커스텀 PCB 두 장의 아트웍을 맡았어요.",
 img="reboot.jpg", alt="사용자 발 옆에 놓인 Reboot 스마트 지팡이, 내부 회로와 LED가 보이는 손잡이",
 cap="손잡이 안쪽 보드와 LED가 보이는 시제품",
 role="길이 조절 기구 · 분할형 손잡이 · 센서 보드 PCB",
 links=[], awards=["홍익대 창의적 종합설계경진대회 2위 (창의상)","고려대 주관 컨소시엄 예선 우수상","공학페스티벌 특별상 (한국이공학진흥원장상)"],
 chips=["Fusion 360","KiCad","ESP32-S3","I2C","카본 튜브","IMU","로드셀","Cloudflare Workers","D1"],
 arch=dict(title="지팡이에서 연구 데이터까지",
  cols=[
   ("D1","끝단","보드 S",[("센서","하네스로 손잡이와 연결"),("I2C","보드 H와 통신")]),
   ("D2","손잡이","보드 H (ESP32-S3)",[("센서 융합","사용자별 IMU 데이터"),("출력","서보 · LED 띠"),("통신","무선 업로드")]),
   ("D3","서버","reboot-api",[("Cloudflare Workers + D1","기기 토큰 인증"),("데이터","profile · events · summaries"),("개인정보 차단","이름·연락처 거부, 참가자 코드로만 관리")]),
   ("D4","연구","관리자",[("내보내기 · 삭제","참가자 코드 단위")]),
  ], note="스모크 테스트 58개로 인증 · 검증 · 중복 · 삭제 동작을 자동 점검"),
 sections=[
  dict(h="길이 조절 구조", lead="",
   blocks=[("cards",[("Slide","슬라이드 끼워맞춤","카본 튜브 두 개가 서로 미끄러지며 80mm 범위에서 길이가 바뀌어요."),("Fix","고정 방식","하단 카본은 접착으로 고정하고, 상단은 알루미늄 칼라 대신 카본 슬리브를 썼어요."),("Tool","Fusion 360","끼워맞춤 공차와 슬리브 형상을 Fusion에서 모델링했어요.")]),
           ("fig","reboot-parts.jpg","손잡이에서 분리한 몸통: 카본 튜브가 손잡이 소켓에 끼워지는 구조")]),
  dict(h="보행 시험", lead="시제품을 들고 보행 조건 5가지를 영상으로 기록했어요. 파킨슨 환자에게 보행 동결이 잘 생기는 상황으로 알려진 조건들을 골랐어요.",
   blocks=[("table",["조건","보는 것"],[["일반 보행","직선 보행 기준선"],["회전 코스","방향 전환"],["좁은 구간","폭이 좁아지는 통로"],["이중 과제","걸으면서 다른 과제 수행"],["보행 개시","멈춘 상태에서 첫걸음"]]),
           ("insight","같은 지팡이라도 직선 보행보다 회전·좁은 통로·첫걸음처럼 리듬이 끊기는 순간에서 데이터가 달라져요. 센서 데이터를 조건별로 나눠 기록해야 나중에 비교할 수 있어서, 시험을 조건 단위로 쪼갰어요.")]),
  dict(h="전장 구성", lead="손잡이와 끝단에 커스텀 PCB를 하나씩 넣고 하네스로 연결했어요.",
   blocks=[("cards",[("Board H","손잡이 보드","ESP32-S3 기반 커스텀 PCB. KiCad로 아트웍했어요."),("Board S","끝단 보드","지팡이 끝에 들어가는 커스텀 PCB예요."),("Harness","서보 · LED 띠 · 로드셀","하네스를 직접 만들고 조립·디버깅했어요.")])]),
  dict(h="보드를 살리면서 배운 것", lead="보드 두 장을 처음 켜는 과정에서 하드웨어 고장처럼 보였던 문제들이 대부분 다른 데 있었어요.",
   blocks=[("cards",[("Boot","빈 플래시 재부팅 루프","보드가 계속 끊겨 하드웨어 불량을 의심했지만, 펌웨어가 없는 ESP32-S3가 재부팅을 반복하는 상태였어요. 첫 업로드만 IO0(TP2)를 GND(TP3)에 붙여 다운로드 모드로 들어가면 됐어요."),
                     ("Serial","멈춘 시리얼 모니터","출력이 USB가 아니라 UART0로 나가고 있었어요. Arduino IDE의 USB CDC On Boot 설정을 켜서 해결했어요."),
                     ("I2C","3.3 V가 연결을 뜻하지 않음","SDA/SCL에 3.3 V가 찍혀도 내부 풀업 때문일 수 있어요. 전압 대신 도통 시험으로 끊긴 하네스 구간을 찾았어요."),
                     ("Servo","서보 종류","0°/90°로 가지 않던 서보는 위치 제어형(180°)이 아니라 연속 회전형(360°)이었어요. 임시로 시간 기반 회전 코드로 맞추고 180° 서보로 교체하기로 했어요.")]),
           ("insight","증상이 하드웨어처럼 보여도, 부트 모드 · 출력 경로 · 풀업처럼 '정상 동작의 전제'부터 확인하는 게 훨씬 빨랐어요. 이후로는 펌웨어 진단 표를 먼저 읽고 하드웨어를 의심하는 순서로 디버깅해요.")]),
  dict(h="수상", lead="",
   blocks=[("table",["연도","대회","결과"],[["2026","제20회 홍익대 창의적 종합설계경진대회","창의상 (2위)"],["2026","창의적 종합설계 컨소시엄 예선 (고려대 주관)","우수상"],["2026","공학페스티벌","특별상 (한국이공학진흥원장상)"]]),
           ("p","2026년 2학기에는 UROP 학부생 연구로 이어서 개발하고 있어요.")]),
 ]),
# ───────────────────────── 03 ATOM
dict(
 slug="atom", no="03", name="ATOM", kicker="메이커 동아리 · 임원진", period="2024–26",
 tagline="메이커 동아리 운영과 팀 프로젝트",
 intro="홍익대 중앙 메이커 동아리 ATOM에서 2025년 관리부장, 2026년 기술부장을 맡았어요. 방학마다 팀 프로젝트를 기획하고 직접 만들었어요. 아래는 동아리에서 만든 프로젝트들이에요.",
 img="atom.jpg", alt="강의실을 가득 채운 ATOM 동아리원들이 노트북으로 세션을 듣는 모습",
 cap="ATOM 세션",
 role="동아리 운영 · 프로젝트 기획과 제작",
 links=[],
 awards=["2025 관리부장","2026 기술부장"],
 chips=["SolidWorks","Fusion 360","KiCad","ROS 2","Nav2","Raspberry Pi 5","Orange Pi 5","LeRobot","3D 프린팅"],
 arch=None,
 sections=[
  dict(h="운영", lead="",
   blocks=[("cards",[("2025","관리부장","동아리 살림과 운영을 맡았어요."),("2026","기술부장","기술 세션과 프로젝트를 이끌었어요."),("Advisory","과학기술문화 대학동아리 자문단","ATOM이 과학기술정보통신부 자문단으로 위촉됐어요."),("Vacation","방학 팀 프로젝트","방학마다 팀 프로젝트를 기획하고 함께 만들었어요.")]),
           ("insight","프로젝트를 직접 만드는 것과 동아리를 운영하는 건 다른 역량이었어요. 구성원들이 꾸준히 프로젝트를 이어갈 수 있는 환경을 유지하는 일도 엔지니어링만큼 중요했어요.")]),
  dict(h="프로젝트", lead="카드를 누르면 프로젝트별 구성과 과정을 볼 수 있어요.",
   blocks=[("linkcards",[
     ("Animatronic","스즈메 의자 로봇","동작 56개를 연기하는 세 발 의자. 강화학습으로 움직여요.","../atom-suzume-chair/"),
     ("Robot arm","하모닉 드라이브 6축 로봇팔","35:1 · 24:1 하모닉 감속기를 3D 프린팅으로 직접 설계.","../atom-harmonic-arm/"),
     ("Quadruped","ALP 17자유도 강아지형 로봇","KRoC 2027 RED Show에 출품했어요.","../atom-alp/"),
     ("Quadruped","4족 보행 로봇개","실리콘 발바닥을 주조해 보행을 안정화했어요.","../atom-quadruped/"),
     ("Autonomy","SLAM Bot","Orange Pi 5 + YDLIDAR, Cartographer, Nav2.","../atom-slambot/"),
     ("Learning","LeRobot 로봇팔","모방학습으로 동작을 가르쳤어요.","../atom-lerobot/"),
     ("Fabrication","CoreXY 3D 프린터","메인보드까지 직접 만든 ATOM 2호기.","../atom-corexy/") ])]),
 ]),
# ───────────────────────── 04 Pre-Aligner
dict(
 slug="wafer", no="04", name="Pre-Aligner", kicker="캡스톤 · 반도체 장비", period="2026.1학기",
 tagline="웨이퍼 이송 암에 통합한 프리얼라이너 POC",
 intro="반도체 공정에서 웨이퍼 방향을 맞추는 프리얼라이너는 별도 장비라 비용·공간·공정 단계가 하나씩 늘어나요. 이 단계를 웨이퍼 이송 로봇 암 안으로 넣어 없애자는 주제를 직접 제안했고, 전자전기공학과 4명과 함께 5인 팀(Team 6)으로 캡스톤을 진행했어요. 팀에서 유일한 기계과였어요. 기구설계와 프로토타이핑을 맡아 ATmega128A로 구동하는 5축 스테퍼 모션 시스템을 설계·제작했고, 레이저/포토다이오드로 웨이퍼 평탄부를 찾는 정렬 알고리즘 구현에 참여했어요.",
 img=None, alt="", cap="",
 role="주제 제안 · 기구설계 · 프로토타이핑 (전자전기 4 + 기계 1)",
 links=[], awards=[],
 chips=["ATmega128A","스테퍼 모터 × 5","레이저 · 포토다이오드","200 mm 웨이퍼","벤치마킹"],
 arch=dict(title="정렬이 일어나는 경로",
  cols=[
   ("D1","감지","미니척 센서",[("레이저 + 포토다이오드","미니척에 내장"),("평탄부 스캔","회전하며 빛이 가려지는 구간 기록")]),
   ("D2","계산","ATmega128A",[("시작각 · 종료각","평탄부 경계 두 점"),("중심각","두 경계의 가운데"),("보정 회전량","목표 방향과의 차이")]),
   ("D3","구동","5축 스테퍼",[("Y · X","평면 이송"),("Z × 2","상하"),("회전","정렬 회전")]),
   ("D4","모드","운영",[("Operation","정렬 → 이송"),("Demo","시연용 시퀀스"),("Reset","원점 복귀")]),
  ], note="별도 프리얼라이너 모듈 없이 이송 암 안에서 정렬까지 끝내요"),
 sections=[
  dict(h="문제 정의", lead="",
   blocks=[("cards",[("Cost","별도 장비 비용","산업용 프리얼라이너(RORZE RA 계열)는 약 $30,000짜리 독립 장비예요."),("Space","공간 · 공정 단계","이송 → 정렬 장비 → 다시 이송으로 한 단계가 더 생기고 설치 공간도 필요해요."),("Idea","이송 암에 통합","웨이퍼를 잡은 채 암의 척에서 평탄부를 찾고 돌리면 별도 장비가 필요 없어요.")])]),
  dict(h="제안서", lead="학기 초 프로젝트 제안서에 적은 목표와 구성이에요.",
   blocks=[("spec",[("주제","반도체 웨이퍼 handling arm + mini chuck에서 레이저를 이용한 alignment 기능"),("목표","공정 셀 안의 별도 coarse alignment 장비를 없애 공간과 설비 비용을 줄이고, 정렬 공정을 단순화"),("구성","handling arm + mini chuck에 레이저 센서 장착 → flat zone과 센서 사이 거리 측정 → 웨이퍼가 틀어진 각도 계산 → mini chuck 자동 회전"),("기대 효과","정렬 불량 개선, 기존 alignment 장비 대체 가능성 제시"),("확장 계획","공개 데이터셋 WM-811K wafermap으로 불량 유형 분류 모델을 학습해, 검사 결과와 함께 불량 원인 후보를 표시하는 HW + SW 기능")]),
           ("insight","전자전기 4명 사이에서 유일한 기계과라, 척·이송 축 같은 '움직이는 부분'과 센서가 붙을 자리를 정하는 일이 제 몫이었어요. 레이저가 어디를 보느냐가 정렬 알고리즘을 정하기 때문에 기구 배치가 곧 측정 설계였어요.")]),
  dict(h="정렬 원리", lead="웨이퍼 가장자리의 평탄부(flat zone)는 원형 둘레에서 반지름이 짧아지는 구간이에요. 척이 회전하는 동안 레이저 빛이 포토다이오드에 닿는 양이 이 구간에서 달라져요.",
   blocks=[("math","평탄부 중심각  θ_c = (θ_start + θ_end) / 2\n보정 회전량  Δθ = θ_target − θ_c        (wrap: −180° < Δθ ≤ 180°)\n스텝 환산  N_step = Δθ / 360° × (200 · μ · i)        (μ: 마이크로스텝, i: 감속비)\n평탄부 깊이 (현의 높이)  h = R − √(R² − (L/2)²)        (R: 웨이퍼 반지름, L: 평탄부 길이)"),
           ("insight","평탄부의 한 점이 아니라 시작각과 종료각 두 경계를 잡아 가운데를 쓰면, 센서 임계값이 조금 어긋나도 양쪽 오차가 같은 방향으로 생겨 중심각에서는 상쇄돼요.")]),
  dict(h="벤치마크", lead="산업용 장비 사양을 기준으로 두고 정량 비교했어요.",
   blocks=[("table",["항목","산업용 (RORZE RA 계열)","POC"],[["정렬 정확도","±0.2°","목표 ±0.5°, 측정값 근접"],["비용","약 $30,000","약 $3,000"],["구성","독립 장비","이송 암 통합"]]),
           ("stats",[("1/10","비용"),("±0.5°","정렬 오차 목표, 근접"),("5축","Y · X · Z × 2 · 회전")]),
           ("insight","'더 싸다'가 아니라 '어떤 트레이드오프를 감수하고 무엇을 얻는지'를 숫자로 말해야 했어요. 정확도는 산업용의 ±0.2°보다 떨어지지만, 장비 하나와 공정 한 단계를 없애는 대가로 받아들일 수 있는지를 표로 보여줬어요.")]),
  dict(h="검증", lead="",
   blocks=[("steps",[("풀 어셈블리","POC 하드웨어 조립 완료"),("5축 동작","전 축 구동 확인"),("3개 모드","Operation · Demo · Reset end-to-end"),("정렬 오차","목표 ±0.5°에 근접")])]),
 ]),
# ───────────────────────── 05 PawTouch
dict(
 slug="pawtouch", no="05", name="PawTouch", kicker="HCI 논문 · 햅틱 하드웨어", period="2025–26",
 tagline="페달 입력 기반 전기차 운전자 햅틱 피드백",
 intro="급가속·급제동은 전기차 배터리 수명을 깎는 주요 원인이지만, 운전 중에는 알아차리기 어려워요. PawTouch는 페달 입력으로 급한 조작을 실시간 감지하고, 운전자 허벅지에 얹은 실리콘 발바닥이 부드럽게 쥐어 알려 주는 햅틱 인터페이스예요.",
 img="pawtouch.jpg", alt="운전석에 앉은 참가자의 왼쪽 허벅지 위에 붉게 빛나는 로봇 손이 놓인 실험 장면", cap="실험 환경: 페달 모듈과 허벅지 위 PawTouch (논문 Fig. 1)",
 role="햅틱 피드백 하드웨어 제작 · 아이디어 디벨롭 (5인 공동연구)",
 links=[("HCII 2026 · DOI 10.1007/978-3-032-30819-1_27 ↗","https://doi.org/10.1007/978-3-032-30819-1_27")],
 awards=["HCI International 2026 Posters (Springer CCIS 3049) 게재"],
 chips=["ESP32 ×2","BLE","포텐셔미터 페달","서보 ×4","텐던 구동","실리콘 몰딩","LED 띠","IRB 승인 실험"],
 arch=dict(title="신호 흐름",
  cols=[
   ("D1","감지 노드","ESP32 #1",[("페달 모듈","가속·브레이크 페달, 포텐셔미터"),("정규화","페달별 동적 min-max → x ∈ [0,1]"),("20Hz 샘플링","Δt = 0.05s, 1차 후방차분 Δx"),("이벤트 판정","임계치 초과 + 쿨다운")]),
   ("BLE","무선","1바이트",[("‘1’","급가속"),("‘2’","급제동")]),
   ("D2","구동 노드","ESP32 #2",[("서보 ×4","텐던(케이블) 구동 4손가락"),("쥐기 제스처","안으로 접혀 쥐고, 잠시 머문 뒤 복귀"),("LED 띠","파랑 → 빨강 → 파랑"),("실리콘 장갑","전체를 감싸는 부드러운 발바닥")]),
  ], note="햅틱이 주 채널, 조명은 보조 신호예요"),
 sections=[
  dict(h="배경", lead="",
   blocks=[("insight","경고는 놀라게 하고, 놀란 운전자는 오히려 페달을 더 거칠게 밟을 수 있어요. 그래서 혼내는 신호 대신 살짝 잡아 주는 신호를 목표로 했고, 위협적이지 않은 동물 발 모양과 부드러운 실리콘 장갑을 골랐어요. 위치는 페달 조작을 방해하지 않는 왼쪽 허벅지예요."),
("cards",[("Problem","운전 습관과 배터리 수명","급가속·급제동 같은 고부하 운전은 전기차 배터리 수명을 줄이는 주요 원인이에요."),("Barrier","사후 피드백의 한계","기존 운전 평가는 운전이 끝난 뒤 화면으로 보여 줘요. 그 순간의 조작을 바꾸긴 어려워요."),("Idea","허벅지 장착형 촉각 인터페이스","페달 조작을 방해하지 않는 왼쪽 허벅지에, 위협적이지 않은 동물 발 모양의 촉각 인터페이스를 얹었어요.")])]),
  dict(h="하드웨어", lead="네 손가락 로봇 손을 서보 네 개가 텐던(케이블)으로 접고, 전체를 실리콘 장갑으로 감싸 LED 띠를 넣었어요.",
   blocks=[("figs",[("pawtouch-pedal.jpg","페달 모듈"),("pawtouch-hand.jpg","텐던 구동 로봇 손"),("pawtouch-glove.jpg","실리콘 장갑을 씌워 허벅지에 얹은 모습")])]),
  dict(h="이벤트 감지", lead="20Hz로 페달 값을 읽고, 변화량이 임계치를 넘으면 급가속·급제동 이벤트로 판정해요. 임계치는 고정형과 개인화형 두 가지로 실험했어요.",
   blocks=[("math","정규화  x[k] = (raw − min) / (max − min) ∈ [0, 1]        (페달별 동적 min-max)\n1차 후방차분  Δx[k] = x[k] − x[k−1],   Δt = 0.05 s (20 Hz)\n고정 임계치  급가속: Δx_acc ≥ 0.09 ∧ x_acc ≥ 0.40,   급제동: Δx_brk ≥ 0.08,   쿨다운 0.4 s\n개인화 임계치  T = clip( Q_0.95(Δx⁺_보정 15 s), 0.02, 0.30 )\nEMA 필터  Δx̄[k] = (1 − α)·Δx̄[k−1] + α·Δx[k],   α = 0.3,   쿨다운 0.25 s"),
           ("insight","가속 페달에는 x ≥ 0.40 조건을 같이 걸었어요. 조금만 밟은 상태의 빠른 미세 조작까지 급가속으로 잡지 않으려는 거예요. 가속과 브레이크는 페달 반응 특성이 달라서 임계치도 0.09와 0.08로 따로 잡았어요."),
("cards",[("Fixed","고정 임계치","가속 Δx ≥ 0.09 이면서 페달 ≥ 0.40, 브레이크 Δx ≥ 0.08. 한 번의 조작이 여러 번 잡히지 않게 0.4초 쿨다운."),("Personalized","개인화 임계치","15초 보정 동안 모은 양의 Δx에서 95번째 백분위를 임계치로(0.02–0.30로 제한). EMA(α = 0.3)로 노이즈를 거르고 쿨다운 0.25초.")])]),
  dict(h="피드백 동작", lead="",
   blocks=[("fig","pawtouch-sequence.jpg","신호 수집 → 계산 → 상태 전환 → 촉각 피드백 → 복귀 (논문 Fig. 3)"),("steps",[("신호 수집","페달 값 20Hz 샘플링"),("신호 계산","Δx와 임계치 비교"),("상태 전환","BLE로 ‘1’ 또는 ‘2’ 전송"),("촉각 피드백","네 손가락이 안으로 접혀 허벅지를 살짝 쥠 · LED 빨강"),("복귀","손가락을 펴고 LED 파랑으로")])]),
  dict(h="사용자 실험 (N = 18)", lead="급가속·급제동이 잦은 주행 영상을 보며 페달을 밟는 고정형 시뮬레이터 실험이에요. 홍익대 IRB 승인을 받았어요.",
   blocks=[("math","고부하 시간  T_high = Σ_{k∈B} Δt,   B = {k | (Δx_acc ≥ T_acc ∧ x_acc ≥ 0.4) ∨ (Δx_brk ≥ T_brk)}\n누적 강도  S_cum = Σ_k [max(Δx_acc − T_acc, 0) + max(Δx_brk − T_brk, 0)] · 1_B[k] · Δt\nRMS 저크  J_rms = √( (1/N) Σ (j_acc² + j_brk²) ),   j[k] = Δx[k] / Δt\n개선율  = (Baseline − Feedback) / Baseline"),
("steps",[("동의 · 적응","페달 감도와 영상 반응 방식에 익숙해지기"),("보정","개인화 조건만 15초"),("기준 주행","피드백 없이 약 84초"),("피드백 주행","같은 시나리오, PawTouch 착용"),("설문","15문항")]),
           ("p","고정 임계치 13명, 개인화 임계치 5명. 언제 작동하는지는 미리 알려 주지 않았어요. 고부하 시간, 누적 강도, 이벤트 수, RMS 저크로 변화를 봤어요.")]),
  dict(h="결과", lead="이벤트 횟수는 유의하게 줄지 않았고, 조작의 강도와 거칠기가 줄었어요.",
   blocks=[("insight","PawTouch는 급한 조작을 막는 장치가 아니라, 조작이 어떻게 일어나는지를 바꾸는 넛지에 가까웠어요. 고정 임계치에서는 이벤트 횟수는 그대로인데 강도(S_cum)와 거칠기(J_rms)가 유의하게 줄었어요."),
           ("insight","개인화 임계치에서는 반대로 고부하 상태에 머무는 시간(T_high)이 줄었고, 대신 사람마다 반응 차이가 커졌어요. 같은 장치라도 임계치를 정하는 방식에 따라 작용하는 방식이 달라졌어요."),
           ("insight","서보 소리가 의도치 않은 청각 신호가 됐어요. 촉각만의 효과를 보려면 다음 하드웨어는 소음부터 없애야 해요."),
("stats",[("p = .007","고정 · 누적 강도 감소 (dz 0.898)"),("p = .031","고정 · RMS 저크 감소 (dz 0.676)"),("p = .043","개인화 · 고부하 시간 감소 (t-test, 탐색적)")]),
           ("p","고정 임계치는 조작의 세기와 거칠기를, 개인화 임계치는 고부하 상태에서 빠져나오는 시간을 줄이는 쪽으로 작용했어요. 막는 장치가 아니라 조작을 다듬는 넛지에 가까워요."),
           ("cards",[("Liked","사용성","참가자들은 촉각 신호가 직관적이고 허벅지 위치가 거슬리지 않는다고 했어요."),("Limit","한계","두꺼운 옷이나 높은 과제 부하에서는 촉감이 약했고, 서보 소리가 의도치 않은 청각 신호가 됐어요."),("Next","후속 연구","고충실도 시뮬레이터나 실차에서, 소음을 없앤 하드웨어로 팔·안전벨트 같은 다른 위치도 시험할 계획이에요.")])]),
 ]),
# ───────────────────────── 06 CARLA × 6DOF
dict(
 slug="carla-6dof", no="06", name="CARLA × 6DOF", kicker="AutomotiveUI ’26 · UROP · 시뮬레이터", period="2026.04–07",
 tagline="SOTIF 오류 상황 탑승자 설명 HMI 테스트베드",
 intro="규칙을 다 지키는 완전자율주행차도 회전교차로에서 계속 머뭇거리거나 물웅덩이에서 미끄러질 수 있어요. 탑승자는 왜 그런지 몰라 답답하고 불안해져요. 차가 자기 오류를 스스로 설명하는 HMI를 설계하고, 사람 실험 전에 그 자극을 검증하는 Passenger-in-the-Loop 테스트베드를 만들었어요.",
 img="carla.jpg", alt="6-DOF 시뮬레이터 안 운전석과 터치스크린, 전면 스크린에 CARLA 주행 장면", cap="Passenger-in-the-Loop 테스트베드 내부",
 role="CARLA 시나리오 · UDP/WebSocket 실시간 연동 (11인 공저)",
 links=[("AutomotiveUI ’26 Adjunct · DOI 10.1145/3828158.3834805 ↗","https://doi.org/10.1145/3828158.3834805"),("Zenodo 코드·시나리오 ↗","https://doi.org/10.5281/zenodo.21068534")],
 awards=["AutomotiveUI ’26 Student Research Track 게재"],
 chips=["CARLA 0.9.15","Python","UDP","WebSocket","React","Google STT/TTS","JSONL","6-DOF 모션 플랫폼","ISO 21448 SOTIF"],
 arch=dict(title="Passenger-in-the-Loop 테스트베드",
  cols=[
   ("D1","시나리오","CARLA 0.9.15",[("고정 시드","자차·주변 차량 스폰까지 재현"),("C1 회전교차로 데드락","답답함 유도"),("C2 수막현상","불안 유도, 세 번의 미끄러짐")]),
   ("D2","몸","6-DOF 플랫폼",[("UDP","차체 움직임을 플랫폼으로"),("그립 상실 임펄스","CARLA에 없는 수막현상을 신호로 근사"),("≈11Hz 떨림","미끄러짐의 촉감 단서")]),
   ("D3","설명","HMI",[("WebSocket ≈24Hz","차량 상태와 이벤트 스트리밍"),("시각","React 오버레이, 15인치 터치스크린"),("음성","Google STT/TTS"),("SA 2줄 구조","Zoom-In(인지·이해) · Zoom-Out(예측)")]),
   ("D4","검증","QA",[("JSONL 로그","세션 하나 = 파일 하나"),("QA 스크립트","6개 지표를 오프라인으로 재계산"),("동결 기준","결정적 C1: CV < 10–15%")]),
  ], note="CARLA를 다시 돌리지 않아도 로그만으로 모든 지표를 재현할 수 있어요"),
 sections=[
  dict(h="시나리오 화면", lead="", blocks=[("figs",[("carla-scene-1.jpg","CARLA 시나리오 주행 화면"),("carla-scene-2.jpg","CARLA 시나리오 주행 화면 (노면 이벤트)")])]),
  dict(h="배경", lead="고장이나 법규 위반이 아닌데도 탑승 경험이 나빠지는 상황을 다뤘어요.",
   blocks=[("insight","답답함과 불안은 차가 틀려서가 아니라 탑승자가 왜 그러는지 몰라서 생겨요. 그래서 오류를 없애는 대신, 차가 자기 기능 불충분(FI)을 스스로 설명하게 만드는 쪽으로 문제를 다시 정의했어요."),
("cards",[("Problem","탑승자의 상황 인식 저하","차가 왜 그러는지 모르면 탑승자는 단서를 인지하지도, 이해하지도, 다음을 예측하지도 못해요. 상황 인식(SA)을 잃어요."),("Frame","SOTIF의 기능 불충분","이런 행동은 ISO 21448 SOTIF가 말하는 기능·출력 불충분(FI/OI)이에요."),("Gap","탑승자 대상 설명의 부재","기존 자연어 설명은 운전자를 향하거나 모델 해석에서 멈춰요. 차가 자기 오류를 탑승자에게 설명하는 설계는 드물어요.")])]),
  dict(h="시나리오", lead="SOTIF 불충분 중 위험하지 않은 경우(C1)와 위험 행동으로 이어지는 경우(C2)를 하나씩 골랐어요.",
   blocks=[("cards",[("C1 · Frustration","회전교차로 데드락","너무 보수적인 간격 기준 때문에 진입·차선 변경·진출이 계속 미뤄져요. 진입 지연, 차선 변경 실패로 인한 회전, 강제 정지, 출구 놓침의 4단계."),("C2 · Anxiety","수막현상","노면 마찰 저하를 감지하지 못해 제동거리와 제어를 잃어요. 평지·오르막·내리막 전환에서 점점 커지는 세 번의 미끄러짐(E1 < E2 < E3).")])]),
  dict(h="설명 문장 설계", lead="VLA 모델의 추론 흐름(SimLingo, Alpamayo-R1)을 Endsley의 SA 3단계에 맞춰 문장으로 만들었어요. 실험에서는 미리 쓴 문장을 Wizard-of-Oz로 띄워요.",
   blocks=[("insight","설명은 두 줄 구조로 고정했어요. 위 줄(Zoom-In)은 지금 무엇을 봤고 무슨 뜻인지(SA 1–2), 아래 줄(Zoom-Out)은 다음에 무엇을 할지(SA 3)예요. 시각과 음성에서 글자 하나까지 같게 해서, 두 모달리티를 비교할 때 내용 차이가 섞이지 않게 했어요."),
("table",["단계","Zoom-In · 원인 (SA 1–2)","Zoom-Out · 다음 행동 (SA 3)"],[["C1-5 ★","제 차선 변경 간격 기준이 너무 보수적이에요.","간격이 생기면 차선을 바꿔 볼게요."],["C2-3 ★","제 센서가 도로 위 물웅덩이를 미리 식별하지 못했어요.","노면을 더 주의 깊게 읽을게요."]]),
           ("p","★ = 차가 자기 기능 불충분을 거슬러 추론한 원인 문장. 오류 구간의 문장은 시각과 음성에서 글자 하나까지 같아요.")]),
  dict(h="하드웨어", lead="핸들을 뗀 Driver-in-the-Loop 리그를 6-DOF 모션 플랫폼 위에 올리고 15인치 터치스크린을 달았어요.",
   blocks=[("fig","carla-platform.jpg","6-DOF 모션 플랫폼"),("fig","carla-hmi.jpg","수막현상 장면의 시각 HMI: “센서가 물웅덩이를 미리 파악하지 못했습니다. 노면 상태를 더 민감하게 읽겠습니다.”")]),
  dict(h="무인 검증", lead="시나리오마다 100번씩 사람 없이 재생해 자극이 의도대로 안정적으로 나오는지 확인했어요.",
   blocks=[("math","변동계수  CV = σ / μ × 100 %        (C1 동결 기준: 6개 지표 모두 CV < 10–15 %)\n최소 충돌 시간  TTC = d / (v_ego − v_lead)        (v_ego > v_lead일 때)\n저크  j = da / dt,   요레이트 · 횡가속도 최대값,  제동 반응 지연,  오버슈트 · 회복 시간,  차선 이탈"),
           ("insight","결정적인 자극(C1)과 확률적인 자극(C2)은 같은 잣대로 동결할 수 없었어요. CARLA가 수막현상을 모델링하지 않아 미끄러짐을 스크립트 임펄스로 넣었고, PhysX가 매번 연산 순서를 바꿔 고정 시드에서도 C2 결과가 흔들렸어요. 그래서 C1은 CV 하나로, C2는 여러 번 돌린 분포로 특성화했어요."),
           ("insight","세션마다 JSONL 파일 하나로 로그를 남기니, CARLA를 다시 돌리지 않고도 모든 지표 오류를 오프라인에서 재현할 수 있었어요."),
("stats",[("100 × 2","시나리오별 무인 재생"),("CV ≤ 0.4%","C1 · 6개 지표 모두, 충돌 0"),("≈24Hz","CARLA → HMI 스트리밍 (24.7 · 23.7Hz)"),("89 / 100","C2 분석 가능 재생")]),
           ("p","6개 지표: 최소 TTC, 최대 저크, 최대 요레이트·횡가속도, 제동 반응 지연, 오버슈트·회복, 차선 이탈. C2는 미끄러짐이 스크립트 임펄스라 실행마다 달라져서, 한 점이 아니라 분포로 특성화했어요.")]),
  dict(h="후속 실험", lead="시각·음성 모달리티와 시나리오를 교차하는 피험자 내 실험을 No-HMI 기준과 비교할 예정이에요.",
   blocks=[("steps",[("신뢰","Jian 신뢰 척도"),("불안","STAI-S"),("상황 인식","SART"),("작업 부하","NASA-TLX"),("시선 · 멀미","시선 추적 · SSQ")])]),
 ]),
]

ARCHIVE_PAGES = [
# ───────────────────────── Archive: 논리회로
dict(
 slug="logic-counter", no="Archive", name="4스위치 카운터 · 레지스터", kicker="디지털논리회로실험 · 프로젝트", period="2026.06",
 tagline="스위치 4개로 LED 3개와 7-세그먼트 2개를 제어하는 논리회로",
 intro="기준값 PS(0–7)를 LED 3개에 2진수로, D1과 D2(각각 0–PS)를 7-세그먼트 2개에 표시하는 회로예요. 설계 기준은 IC 개수를 줄이는 것이었고, D1 + D2 = PS라는 불변식을 이용해 D2 하나만 저장하고 D1은 ALU로 계산하는 구조로 74 시리즈 IC 13개(납땜 편의상 14개)로 전체 명세를 구현했어요. LogicWorks로 설계·시뮬레이션하고 만능기판에 직접 납땜했어요.",
 img="logic-board.jpg", alt="만능기판 위 IC와 7-세그먼트 두 개가 켜진 완성 회로", cap="완성한 회로 앞면",
 role="설계 · 시뮬레이션 · 납땜 (개인 프로젝트)", links=[], awards=[],
 chips=["LogicWorks","74181 × 2","7474","74157","7447 × 2","만능기판 납땜"],
 arch=dict(title="스위치에서 표시까지", cols=[
   ("D1","입력","스위치",[("S1 (푸시)","PS +1, D1 ← PS, D2 ← 0"),("S2 (토글)","D1 −1, D2 +1"),("S3 (토글)","D1 +1, D2 −1"),("S4 (푸시)","D1 ← 0, D2 ← PS")]),
   ("D2","저장","7474",[("PS 카운터","7474 × 3비트 비동기 카운터"),("D2 레지스터","7474 × 3비트, 공통 CLK · CLR̄")]),
   ("D3","다음 상태","ALU2 + 74157",[("ALU2 (74181)","D2 ± 1"),("MUX (74157)","D2 ± 1 또는 PS 선택"),("CLR̄","S̄1 · F̄3")]),
   ("D4","계산 · 표시","ALU1 + 7447",[("ALU1 (74181)","D1 = PS − D2, F3 = (D2 > PS)"),("7447 × 2","D1 · D2 → 7-세그먼트"),("LED × 3","PS 2진 표시")]),
 ], note="D1은 저장하지 않고 매 순간 PS − D2로 계산해요"),
 sections=[
  dict(h="동작 명세", lead="",
   blocks=[("table",["스위치","형태","동작"],[["S1","푸시 버튼","PS +1, 동시에 D1 ← PS, D2 ← 0"],["S2","토글","D1 −1, D2 +1 (D1이 0이면 D1 ← PS)"],["S3","토글","D1 +1, D2 −1 (D1이 PS면 D1 ← 0)"],["S4","푸시 버튼","D1 ← 0, D2 ← PS"]])]),
  dict(h="설계 아이디어", lead="같은 기능이면 게이트를 몇 개 더 쓰더라도 칩 수가 적은 쪽을 골랐어요.",
   blocks=[("cards",[("Idea 1","D1 + D2 = PS","어떤 순서로 눌러도 합은 항상 PS예요. S2·S3는 두 값을 반대로 1씩 움직이고, S1·S4도 합을 PS로 만들어요. 그래서 D2만 저장하고 D1은 ALU가 PS − D2로 계산해요."),
                     ("Idea 2","D2 관점으로 다시 쓰기","S1은 'D2 ← 0', S4는 'D2 ← PS'예요. 앞은 레지스터의 비동기 CLEAR 핀 하나로, 뒤는 어차피 wrap에 필요한 PS 로드 경로로 해결돼요."),
                     ("Idea 3","wrap은 기존 경로 재사용","S3 wrap(D2: 0 → PS)은 S4와 같은 MUX 채널을, S2 wrap(D2: PS → 0)은 S1과 같은 CLEAR 경로를 써요. wrap에 새로 든 게이트는 AND 1개와 NOT 1개뿐이에요."),
                     ("Idea 4","ALU의 F3를 비교기로","PS − D2를 4비트 2의 보수로 계산하면, D2 ≤ PS일 때 결과는 0–7이라 F3 = 0, D2가 PS를 넘는 순간 음수가 되어 F3 = 1이에요. 부호 비트가 그대로 'D2 > PS' 비교기가 돼요.")]),
           ("insight","네 아이디어의 공통점은 '이미 있는 기능을 다시 쓰기'였어요. 불변식으로 저장할 값을 줄이고, CLEAR 핀·MUX 채널·ALU 부호 비트를 재사용하니 기능이 같아도 칩 수가 줄었어요."),
           ("math","D1 = PS − D2        CLR̄(D2) = S̄1 · F̄3        SEL = S4 ∨ (S3 · [D2 = 0])")]),
  dict(h="회로도", lead="", blocks=[("fig","logic-schematic.png","LogicWorks 회로도")]),
  dict(h="블록별 구성", lead="",
   blocks=[("cards",[("PS","7474 비동기 카운터","D 입력을 자기 Q̄에 연결해 토글로 만들고, 앞 단의 Q̄를 다음 단 클럭에 이었어요. 자리올림용 AND가 필요 없고, 사람이 누르는 느린 입력이라 리플 지연도 문제되지 않아요. 출력은 LED와 ALU1·MUX로 나뉘어요."),
                     ("D2","7474 3비트 레지스터","세 플립플롭이 클럭과 비동기 CLR̄을 공유하고, D 입력은 74157 출력에 물려 있어요. S1을 누르면 CLR̄로 D2 = 0이 되고, ALU가 D1 = PS − 0 = PS를 바로 계산해요."),
                     ("ALU1","74181: PS − D2","뺄셈 모드(S3–S0 = 0110, M = 0, 캐리 인가)로 고정했어요. F0–F2가 D1이 되어 7447로 바로 들어가고, F3는 비교기로 써요."),
                     ("ALU2","74181: D2 ± 1","A = D2, B = 0으로 두고 S0–S3와 Cn 다섯 핀을 S3 신호 한 가닥에 묶었어요. 0이면 S = 0000 + 캐리로 D2 + 1, 1이면 S = 1111로 D2 − 1이에요. 가감산기를 게이트로 만들 칩 여러 개를 ALU 하나로 대신했어요."),
                     ("MUX","74157 다음 상태 선택","A에 D2 ± 1, B에 PS를 넣고 SEL = S4 ∨ (S3 · [D2 = 0])로 골라요. D2 = 0 검출은 OR 2개와 인버터로 만들었어요."),
                     ("Wrap","자기 해제 클리어","S2로 D2가 PS + 1로 래치되는 순간 F3 = 1이 되어 CLR̄이 D2를 0으로 지워요. 그러면 F3가 다시 0이 되어 클리어가 스스로 풀려요. 이 과도 상태는 게이트 지연(ns) 수준이라 표시에 보이지 않아요.")])]),
  dict(h="제작", lead="LogicWorks 회로를 만능기판에 옮겨 납땜했어요. 7474는 플립플롭 6개라 3칩이면 되지만, 배선을 나누려고 PS용과 D2용을 따로 써서 칩 14개가 됐어요.",
   blocks=[("fig","logic-wiring.jpg","뒷면 배선")]),
  dict(h="한계", lead="",
   blocks=[("insight","디바운싱 회로는 일부러 넣지 않았어요. 바운스를 인지했지만 일정 안에 구현과 검증까지 끝낼 수 있는 범위를 먼저 정했어요. 이상적인 시뮬레이션과 실제 하드웨어의 차이를 알고 범위를 좁히는 것도 설계 판단이었어요."),("cards",[("Bounce","스위치 바운스","시뮬레이션에서는 스위치가 한 번 깔끔하게 바뀌지만, 실제 기계식 스위치는 접점이 튀어요. 그래서 초기 상태와 누르는 타이밍이 맞을 때만 명세대로 동작해요."),("Next","디바운스 래치","보통은 NAND SR 래치로 신호를 잡아 주는데, 납땜이 훨씬 복잡해져 기한 안에 만들기 어렵다고 보고 넣지 않았어요. 다음에는 입력단에 디바운스 래치를 넣을 거예요.")])]),
 ]),

]

CSS = r"""
:root{--bg:#fff;--ink:#191f28;--sub:#4e5968;--mute:#8b95a1;--line:#e5e8eb;--gray:#f2f4f6;--blue:#3182f6;--bluebg:#e8f3ff}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Pretendard,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;-webkit-font-smoothing:antialiased;word-break:keep-all;overflow-x:clip}
a{color:inherit;text-decoration:none}
.wrap{max-width:1140px;margin:0 auto;padding:0 max(5vw,20px)}
header{position:sticky;top:0;z-index:30;background:rgba(255,255,255,.92);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;justify-content:space-between;height:60px;gap:16px}
.back{font-weight:700;font-size:15px;color:var(--sub);padding:8px 12px;margin-left:-12px;border-radius:10px}
.back:hover{background:var(--gray);color:var(--ink)}
.logo{font-weight:800;font-size:17px;letter-spacing:-.03em}.logo i{font-style:normal;color:var(--blue)}

.top{padding:72px 0 40px}
.eyebrow{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}
.eyebrow span{font-size:13.5px;font-weight:700;color:var(--sub);background:var(--gray);padding:6px 11px;border-radius:999px}
.eyebrow .n{background:var(--ink);color:#fff}
h1{margin:0;font-size:clamp(48px,9vw,120px);line-height:1;letter-spacing:-.055em;font-weight:800;overflow-wrap:anywhere}
.tag{margin:22px 0 0;font-size:clamp(22px,2.6vw,30px);font-weight:800;letter-spacing:-.03em;line-height:1.35;text-wrap:balance}
.intro{margin:22px 0 0;max-width:760px;color:var(--sub);font-size:18.5px;line-height:1.75}
.role{margin-top:22px;font-size:15.5px;font-weight:600;color:var(--sub)}.role b{color:var(--ink);margin-right:10px}
.chiprow{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.chiprow a,.chiprow span{font-size:14.5px;font-weight:700;padding:9px 14px;border-radius:12px;line-height:1.3}
.chiprow a{background:var(--bluebg);color:var(--blue)}.chiprow a:hover{background:#d4e7ff}
.chiprow .aw{background:var(--ink);color:#fff}
.chiprow.tech span{background:var(--gray);color:var(--sub);font-weight:600;font-size:13.5px;padding:7px 11px;border-radius:9px}

figure.hero{margin:24px 0 0}
figure.hero img{display:block;width:100%;max-height:72vh;object-fit:cover;border-radius:32px;background:var(--gray)}
figure.hero figcaption{margin-top:12px;font-size:14px;color:var(--mute)}

.arch{margin-top:72px;background:var(--gray);border-radius:32px;padding:clamp(22px,3.4vw,40px)}
.arch h2{margin:0 0 4px;font-size:14px;font-weight:800;color:var(--blue);letter-spacing:0}
.arch .t{margin:0 0 26px;font-size:clamp(22px,2.4vw,28px);font-weight:800;letter-spacing:-.03em}
.flow{display:flex;gap:10px;align-items:stretch}
.col{flex:1 1 0;background:#fff;border-radius:22px;padding:20px;display:flex;flex-direction:column;gap:10px}
.col.thin{flex:.55 1 0;background:transparent;border:2px dashed #cfd6de}
.col .h{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.col .h b{font-size:13px;font-weight:800;color:#fff;background:var(--blue);padding:3px 8px;border-radius:7px}
.col.thin .h b{background:var(--mute)}
.col .h strong{font-size:18px;letter-spacing:-.02em}
.col .h em{font-style:normal;font-size:13px;color:var(--mute);font-weight:600;width:100%}
.node{border:1px solid var(--line);border-radius:14px;padding:11px 13px}
.col.thin .node{background:#fff}
.node b{display:block;font-size:15px;letter-spacing:-.01em}
.node span{display:block;font-size:13.5px;color:var(--sub);line-height:1.5;margin-top:2px}
.flow.many{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px}
.flow.many .col .h b:after{content:""}
.archblk{margin:8px 0 24px}.archblk h2{margin:0 0 4px!important;font-size:14px!important;font-weight:800;color:var(--blue);letter-spacing:0!important}.archblk .t{font-size:clamp(20px,2.2vw,26px)}
.arrow{align-self:center;color:var(--mute);font-weight:800;font-size:18px;flex:none}
.arch .note{margin:20px 0 0;font-size:15px;font-weight:700;color:var(--ink)}
.arch .note:before{content:"→ ";color:var(--blue)}

section.blk{padding-top:96px}
.num{font-size:15px;font-weight:800;color:var(--blue);font-variant-numeric:tabular-nums}
section.blk h2{margin:6px 0 10px;font-size:clamp(28px,3.6vw,42px);letter-spacing:-.04em;line-height:1.2;font-weight:800;text-wrap:balance}
.lead{margin:0 0 28px;color:var(--sub);font-size:18px;max-width:780px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px;margin:0 0 20px}
.card{background:var(--gray);border-radius:22px;padding:22px 22px 24px}
a.card.lk{display:flex;flex-direction:column;transition:transform .2s,background .2s}a.card.lk:hover{transform:translateY(-3px);background:#e8ebee}.card .more{margin-top:auto;padding-top:14px;font-size:14px;font-weight:700;color:var(--blue)}
.card .k{font-size:13px;font-weight:800;color:var(--blue)}
.card h3{margin:6px 0 8px;font-size:19px;letter-spacing:-.02em;line-height:1.35}
.card p{margin:0;color:var(--sub);font-size:15.5px;line-height:1.65}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:0 0 24px}
.stats div{border:1px solid var(--line);border-radius:22px;padding:24px}
.stats b{display:block;font-size:clamp(32px,4vw,48px);font-weight:800;letter-spacing:-.04em;line-height:1.05;color:var(--blue);font-variant-numeric:tabular-nums}
.stats span{display:block;margin-top:10px;font-size:14.5px;color:var(--sub);font-weight:600}
.steps{display:flex;gap:10px;margin:0 0 24px;counter-reset:s}
.steps li{list-style:none;flex:1 1 0;background:var(--gray);border-radius:20px;padding:18px;position:relative;counter-increment:s}
.steps li:before{content:counter(s,decimal-leading-zero);display:block;font-size:13px;font-weight:800;color:var(--blue);margin-bottom:6px}
.steps li b{display:block;font-size:16px;letter-spacing:-.02em}
.steps li span{display:block;font-size:14px;color:var(--sub);line-height:1.55;margin-top:4px}
.steps li:not(:last-child):after{content:"→";position:absolute;right:-11px;top:50%;transform:translateY(-50%);color:var(--mute);font-weight:800;z-index:1;background:#fff;border-radius:50%;width:14px;text-align:center;font-size:13px}
.steps{padding:0}
p.body{margin:0 0 20px;color:var(--sub);font-size:17.5px;max-width:820px;line-height:1.8}
.math{margin:0 0 20px;padding:18px 22px;background:#f8f9fa;border:1px solid var(--line);border-radius:16px;font:600 16px/1.7 "SF Mono",Menlo,Consolas,Pretendard,monospace;color:var(--ink);overflow-x:auto;white-space:pre}
.insight{margin:0 0 22px;padding:24px;background:#fff;border:1px solid var(--line);border-radius:22px;font-size:14.5px;line-height:1.7;color:var(--ink);max-width:860px}.insight b{display:block;font-size:13px;font-weight:800;color:var(--blue);margin-bottom:6px}
dl.spec{margin:0 0 20px;border-top:2px solid var(--ink);max-width:820px}dl.spec div{display:grid;grid-template-columns:140px minmax(0,1fr);gap:16px;padding:13px 0;border-bottom:1px solid var(--line)}dl.spec dt{color:var(--mute);font-weight:700;font-size:15px}dl.spec dd{margin:0;font-weight:600;font-size:16px}
@media(max-width:600px){dl.spec div{grid-template-columns:96px minmax(0,1fr);gap:10px}}
.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin:0 0 24px}.figs figure{margin:0;background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px}.figs img{display:block;width:100%;height:240px;object-fit:contain}.figs figcaption{margin-top:8px;font-size:13.5px;color:var(--mute);line-height:1.5}
figure.fig{margin:0 0 24px}figure.fig img{display:block;width:100%;border-radius:22px;background:var(--gray)}figure.fig figcaption{margin-top:10px;font-size:14px;color:var(--mute)}
.tbl{overflow-x:auto;margin:0 0 20px;border-top:2px solid var(--ink)}
table{border-collapse:collapse;width:100%;min-width:520px}
th,td{text-align:left;padding:14px 12px 14px 0;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:13.5px;color:var(--mute);font-weight:700}
td{font-size:16px;font-weight:600}
td:first-child{color:var(--blue);font-weight:800;white-space:nowrap;font-variant-numeric:tabular-nums}

.pager{margin-top:120px;border-top:1px solid var(--line);display:grid;grid-template-columns:1fr 1fr;gap:12px;padding-top:28px}
.pager a{background:var(--gray);border-radius:22px;padding:20px 22px;display:block}
.pager a:hover{background:#e8ebee}
.pager small{display:block;font-size:13px;font-weight:700;color:var(--mute)}
.pager b{font-size:22px;letter-spacing:-.03em}
.pager .nx{text-align:right}
footer{margin-top:80px;padding:40px 0 56px;color:var(--mute);font-size:14px}

.rv{opacity:0;transform:translateY(28px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}}
@media(max-width:900px){
  .flow{flex-direction:column}.arrow{transform:rotate(90deg)}
  .col.thin{flex:auto}
  .steps{flex-direction:column}
  .steps li:not(:last-child):after{content:"↓";right:auto;left:50%;top:auto;bottom:-12px;transform:translateX(-50%)}
}
@media(max-width:600px){
  .top{padding-top:44px}
  figure.hero img{border-radius:22px}
  .arch{border-radius:24px}
  .pager{grid-template-columns:1fr}.pager .nx{text-align:left}
}
"""

JS = """const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}}),{threshold:.08});
document.querySelectorAll(".rv").forEach(el=>io.observe(el));"""

def block(b):
    t = b[0]
    if t == "p":
        return f'<p class="body">{E(b[1])}</p>'
    if t == "cards":
        return '<div class="cards">' + "".join(
            f'<div class="card"><span class="k">{E(k)}</span><h3>{E(h)}</h3><p>{E(p)}</p></div>' for k, h, p in b[1]) + '</div>'
    if t == "stats":
        return '<div class="stats">' + "".join(f'<div><b>{E(n)}</b><span>{E(l)}</span></div>' for n, l in b[1]) + '</div>'
    if t == "steps":
        return '<ol class="steps">' + "".join(f'<li><b>{E(h)}</b><span>{E(s)}</span></li>' for h, s in b[1]) + '</ol>'
    if t == "insight":
        return f'<div class="insight"><b>인사이트</b>{E(b[1])}</div>'
    if t == "math":
        return f'<div class="math">{E(b[1])}</div>'
    if t == "linkcards":
        return '<div class="cards">' + "".join(f'<a class="card lk" href="{E(u)}"><span class="k">{E(k)}</span><h3>{E(h)}</h3><p>{E(p)}</p><span class="more">자세히 보기 →</span></a>' for k, h, p, u in b[1]) + '</div>'
    if t == "spec":
        return '<dl class="spec">' + "".join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in b[1]) + '</dl>'
    if t == "links":
        return '<div class="chiprow">' + "".join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(l)}</a>' for l, u in b[1]) + '</div>'
    if t == "figs":
        return '<div class="figs">' + "".join(f'<figure><img src="../../img/{E(src)}" alt="{E(c)}" loading="lazy" decoding="async"><figcaption>{E(c)}</figcaption></figure>' for src, c in b[1]) + '</div>'
    if t == "fig":
        return f'<figure class="fig"><img src="../../img/{E(b[1])}" alt="{E(b[2])}" loading="lazy" decoding="async"><figcaption>{E(b[2])}</figcaption></figure>'
    if t == "video":
        return f'<figure class="fig"><video src="../../img/{E(b[1])}" poster="../../img/{E(b[2])}" aria-label="{E(b[3])}" controls muted loop playsinline preload="none" style="display:block;width:100%"></video><figcaption>{E(b[3])}</figcaption></figure>'
    if t == "table":
        head = "".join(f"<th>{E(h)}</th>" for h in b[1])
        rows = "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in b[2])
        return f'<div class="tbl"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
    if t == "arch":
        return arch(b[1], inline=True)
    raise ValueError(t)

def arch(a, inline=False):
    if not a: return ""
    parts = []
    many = len(a["cols"]) > 4
    for i, (tag, title, sub, nodes) in enumerate(a["cols"]):
        thin = " thin" if tag == "BLE" else ""
        nd = "".join(f'<div class="node"><b>{E(n)}</b><span>{E(s)}</span></div>' for n, s in nodes)
        parts.append(f'<div class="col{thin}"><div class="h"><b>{E(tag)}</b><strong>{E(title)}</strong><em>{E(sub)}</em></div>{nd}</div>')
        if i < len(a["cols"]) - 1 and not many:
            parts.append('<div class="arrow" aria-hidden="true">→</div>')
    note = f'<p class="note">{E(a["note"])}</p>' if a.get("note") else ""
    fl = "flow many" if many else "flow"
    if inline:
        return f'<div class="arch archblk"><h2>{E(a.get("label","구성도"))}</h2><p class="t">{E(a["title"])}</p><div class="{fl}">{"".join(parts)}</div>{note}</div>'
    return f'<section class="arch rv" aria-label="시스템 구성"><h2>시스템 구성</h2><p class="t">{E(a["title"])}</p><div class="{fl}">{"".join(parts)}</div>{note}</section>'

import hashlib
CSSV = hashlib.md5(CSS.encode()).hexdigest()[:8]

def page(p, prev, nxt, back=("../../#work","← 포트폴리오")):
    links = "".join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(l)}</a>' for l, u in p["links"])
    aws = "".join(f'<span class="aw">{E(a)}</span>' for a in p["awards"])
    chips = "".join(f"<span>{E(c)}</span>" for c in p["chips"])
    hero = ""
    if p.get("img"):
        cap = f'<figcaption>{E(p["cap"])}</figcaption>' if p.get("cap") else ""
        hero = f'<figure class="hero rv"><img src="../../img/{E(p["img"])}" alt="{E(p["alt"])}" decoding="async">{cap}</figure>'
    secs = ""
    for i, s in enumerate(p["sections"], 1):
        lead = f'<p class="lead">{E(s["lead"])}</p>' if s.get("lead") else ""
        secs += f'<section class="blk rv"><span class="num">{i:02d}</span><h2>{E(s["h"])}</h2>{lead}{"".join(block(b) for b in s["blocks"])}</section>'
    pager = (f'<nav class="pager" aria-label="다른 프로젝트">'
             f'<a href="../{prev["slug"]}/"><small>← 이전 · {prev["no"]}</small><b>{E(prev["name"])}</b></a>'
             f'<a class="nx" href="../{nxt["slug"]}/"><small>다음 · {nxt["no"]} →</small><b>{E(nxt["name"])}</b></a></nav>')
    desc = f'{p["name"]} — {p["tagline"]}'
    og = f'<meta property="og:image" content="https://eunchae13.me/img/{p["img"]}">' if p.get("img") else ""
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(p["name"])} — 송은채</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(p["name"])} — 송은채">
<meta property="og:description" content="{E(p["tagline"])}">
<meta property="og:type" content="article">
{og}
<meta name="theme-color" content="#ffffff">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="../work.css?v={CSSV}">
</head>
<body>
<header><div class="wrap nav"><a class="back" href="{back[0]}">{back[1]}</a><a class="logo" href="../../">eunchae13<i>.</i>me</a></div></header>
<main class="wrap">
  <div class="top">
    <div class="eyebrow rv"><span class="n">{E(p["no"])}</span><span>{E(p["period"])}</span><span>{E(p["kicker"])}</span></div>
    <h1 class="rv">{E(p["name"])}</h1>
    <p class="tag rv">{E(p["tagline"])}</p>
    <p class="intro rv">{E(p["intro"])}</p>
    <div class="role rv"><b>맡은 일</b>{E(p["role"])}</div>
    {f'<div class="chiprow rv">{links}{aws}</div>' if links or aws else ''}
    <div class="chiprow tech rv">{chips}</div>
  </div>
  {hero}
  {arch(p.get("arch"))}
  {secs}
</main>
<footer><div class="wrap">© 2026 송은채 · <a href="../../">eunchae13.me</a></div></footer>
<script>{JS}</script>
</body>
</html>
"""

def main():
    os.makedirs(os.path.join(ROOT, "work"), exist_ok=True)
    with open(os.path.join(ROOT, "work", "work.css"), "w") as f:
        f.write(CSS.strip() + "\n")
    n = len(PROJECTS)
    for i, p in enumerate(PROJECTS):
        d = os.path.join(ROOT, "work", p["slug"]); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(page(p, PROJECTS[(i - 1) % n], PROJECTS[(i + 1) % n]))
        print("work/" + p["slug"])
    from archive_pages import ARCHIVE_EXTRA
    for p in ARCHIVE_PAGES + ARCHIVE_EXTRA:
        d = os.path.join(ROOT, "work", p["slug"]); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(page(p, p, p, back=("../../#archive", "← Archive")))
        print("work/" + p["slug"])
    from atom_subs import ATOM_SUBS
    m = len(ATOM_SUBS)
    for i, p in enumerate(ATOM_SUBS):
        d = os.path.join(ROOT, "work", p["slug"]); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(page(p, ATOM_SUBS[(i - 1) % m], ATOM_SUBS[(i + 1) % m], back=("../atom/", "← ATOM")))
        print("work/" + p["slug"])

if __name__ == "__main__":
    main()
