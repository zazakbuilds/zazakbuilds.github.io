# -*- coding: utf-8 -*-
"""eunchae13.me 프로젝트 상세 페이지 생성기.
실행: python3 _tools/build_work.py  →  work/<slug>/index.html 생성
내용은 아래 PROJECTS에서 고치면 된다.
"""
import html, os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = lambda s: html.escape(str(s), quote=True)

PROJECTS = [
# ───────────────────────── 01 LightOn
dict(
 slug="lighton-steering", no="01", name="LightOn", kicker="학생 포뮬러 · 조향 · 발주",
 period="2025–26",
 tagline="포뮬러 조향계를 설계하고, 가공비를 다시 짰어요",
 intro="학생 포뮬러팀 라이트온의 LEF-26에서 조향·서스펜션 부품을 맡았어요. 너클·힌지·캠버심을 Siemens NX로 설계하고, CNC·레이저 가공 발주를 총괄하면서 새 가공업체를 직접 찾아 계약했어요.",
 img="lighton.jpg", alt="라이트온 팀원들이 젖은 서킷 위 포뮬러 두 대 앞에서 찍은 단체사진",
 cap="KSAE 대학생 자작자동차대회, 라이트온 팀",
 role="조향·서스펜션 부품 설계 · 가공 발주 총괄",
 links=[], awards=["KSAE 2026 내구레이스 완주","KSAE 2025 동적 이벤트 전 종목 참가"],
 chips=["Siemens NX","CNC 가공","레이저 가공","BOM 관리","업체 소싱","IMU 데이터 분석"],
 arch=dict(title="부품이 차에 달리기까지",
  cols=[
   ("D1","설계","Siemens NX",[("너클","조향 링크와 휠 허브를 잇는 부품"),("힌지","서스펜션 링크 체결부"),("캠버심","심 두께로 캠버 각 조정")]),
   ("D2","발주","BOM · 견적",[("BOM 정리","가공 방식별로 부품을 묶어 견적"),("업체 비교","기존 업체 대비 단가 재협상"),("신규 계약","새 가공업체를 직접 찾아 계약")]),
   ("D3","가공","CNC · 레이저",[("CNC 절삭","너클·힌지 등 블록 가공 부품"),("레이저 절단","판재 부품·캠버심"),("규격품 조달","M6 왼나사 잼너트 등 MISUMI")]),
   ("D4","검증","조립 · 주행",[("차량 조립","LEF-26 조향계 장착"),("주행 데이터","교내 주행 IMU 로그 분석"),("대회","KSAE 내구레이스 완주")]),
  ], note="BOM 기준 가공비 389만원 → 296만원, 23.9% 줄였어요"),
 sections=[
  dict(h="가공비를 다시 짰어요", lead="같은 도면, 같은 품질 기준으로 업체와 발주 묶음을 다시 짰어요.",
   blocks=[("stats",[("389만원","기존 BOM 기준 가공비"),("296만원","재발주 가공비"),("−23.9%","절감률")]),
           ("p","부품을 가공 방식별로 다시 묶어 견적을 받고, 기존 업체 대신 새 가공업체를 직접 찾아 계약했어요. 왼나사 잼너트 같은 규격품은 가공 발주에서 빼고 따로 조달했어요.")]),
  dict(h="주행 데이터에서 찾은 병목", lead="교내 주행 IMU 로그를 뜯어보다가, 문제는 센서가 아니라 로깅이라는 걸 찾았어요.",
   blocks=[("steps",[("로그 분석","횡가속도 열 매핑부터 데이터 품질 점검까지"),("이상 발견","실제 샘플링 약 10.75Hz, 큰 타임스탬프 공백, 자이로 이상치"),("원인","LabVIEW 로깅 파이프라인이 샘플링 병목"),("요구사항 전달","100Hz Timed Loop · TDMS · Producer-Consumer 큐")]),
           ("p","필터는 Butterworth 저역통과와 Madgwick 자세 필터를 쓰도록 제안했어요.")]),
  dict(h="대회 기록", lead="",
   blocks=[("table",["연도","대회","결과"],[["2026","KSAE 대학생 자작자동차대회 · LEF-26","내구레이스 완주"],["2025","KSAE 대학생 자작자동차대회","동적 이벤트 전 종목 참가"]])]),
 ]),
# ───────────────────────── 02 Reboot
dict(
 slug="reboot", no="02", name="Reboot", kicker="의료기기 · 기구 · PCB", period="2026",
 tagline="파킨슨 환자의 첫걸음을 돕는 스마트 지팡이",
 intro="사용자별 IMU 데이터를 받는 의료용 지팡이예요. 키에 맞춰 늘어나는 카본 몸통과 반으로 열리는 손잡이를 설계하고, 손잡이와 끝단에 들어가는 커스텀 PCB 두 장의 아트웍을 맡았어요.",
 img="reboot.jpg", alt="사용자 발 옆에 놓인 Reboot 스마트 지팡이, 내부 회로와 LED가 보이는 손잡이",
 cap="손잡이 안쪽 보드와 LED가 보이는 시제품",
 role="길이 조절 기구 · 분할형 손잡이 · 센서 보드 PCB",
 links=[], awards=["홍익대 창의적 종합설계경진대회 2위 (창의상)","고려대 주관 컨소시엄 예선 우수상","공학페스티벌 특별상 (한국이공학진흥원장상)"],
 chips=["Fusion 360","KiCad","ESP32-S3","카본 튜브","IMU","로드셀","서보","LED 띠"],
 arch=dict(title="지팡이 한 자루에 들어간 것",
  cols=[
   ("D1","몸통","카본 튜브",[("슬라이드 끼워맞춤","카본 튜브끼리 미끄러져 80mm 조절"),("하단 고정","아래쪽 카본은 접착 고정"),("카본 슬리브","상단 칼라를 알루미늄 대신 카본으로")]),
   ("D2","손잡이","분할형",[("반으로 열리는 손잡이","보드를 넣고 꺼낼 수 있는 구조"),("보드 H","ESP32-S3 커스텀 PCB"),("표시","LED 띠")]),
   ("D3","끝단","센서",[("보드 S","끝단 커스텀 PCB"),("하네스","서보 · LED 띠 · 로드셀"),("데이터","사용자별 IMU 데이터")]),
  ], note="보드 두 장과 하네스를 직접 조립하고 디버깅했어요"),
 sections=[
  dict(h="키에 맞춰 늘어나는 몸통", lead="쓰는 사람마다 키가 다르니, 지팡이 길이도 맞춰져야 해요.",
   blocks=[("cards",[("Slide","슬라이드 끼워맞춤","카본 튜브 두 개가 서로 미끄러지며 80mm 범위에서 길이가 바뀌어요."),("Fix","아래는 접착, 위는 슬리브","하단 카본은 접착으로 고정하고, 상단은 알루미늄 칼라 대신 카본 슬리브를 썼어요."),("Tool","Fusion 360","끼워맞춤 공차와 슬리브 형상을 Fusion에서 모델링했어요.")])]),
  dict(h="보드 두 장, 하네스 한 벌", lead="손잡이와 끝단에 각각 커스텀 PCB를 넣고, 그 사이를 하네스로 이었어요.",
   blocks=[("cards",[("Board H","손잡이 보드","ESP32-S3 기반 커스텀 PCB. KiCad로 아트웍했어요."),("Board S","끝단 보드","지팡이 끝에 들어가는 커스텀 PCB예요."),("Harness","서보 · LED 띠 · 로드셀","하네스를 직접 만들고 조립·디버깅했어요.")])]),
  dict(h="수상", lead="",
   blocks=[("table",["연도","대회","결과"],[["2026","제20회 홍익대 창의적 종합설계경진대회","창의상 (2위)"],["2026","창의적 종합설계 컨소시엄 예선 (고려대 주관)","우수상"],["2026","공학페스티벌","특별상 (한국이공학진흥원장상)"]]),
           ("p","2026년 2학기에는 UROP 학부생 연구로 이어서 개발하고 있어요.")]),
 ]),
# ───────────────────────── 03 ATOM
dict(
 slug="atom", no="03", name="ATOM", kicker="메이커 동아리 · 임원진", period="2025–26",
 tagline="160명 메이커 동아리를 운영하면서 만든 것들",
 intro="홍익대 중앙 메이커 동아리 ATOM에서 2025년 관리부장, 2026년 기술부장을 맡았어요. 방학마다 팀 프로젝트를 기획하고 직접 만들면서 로봇·자율주행·로켓 프로젝트를 이어 왔어요.",
 img="atom.jpg", alt="강의실을 가득 채운 ATOM 동아리원들이 노트북으로 세션을 듣는 모습",
 cap="ATOM 세션",
 role="동아리 운영 · 프로젝트 기획과 제작",
 links=[], awards=["2025 관리부장","2026 기술부장"],
 chips=["SolidWorks","Fusion 360","ROS 2","Nav2","Orange Pi 5","LeRobot","3D 프린팅"],
 arch=None,
 sections=[
  dict(h="운영하면서 한 일", lead="",
   blocks=[("cards",[("2025","관리부장","동아리 살림과 운영을 맡았어요."),("2026","기술부장","기술 세션과 프로젝트를 이끌었어요."),("Vacation","방학 팀 프로젝트","방학마다 팀 프로젝트를 기획하고 함께 만들었어요.")])]),
  dict(h="같이 만든 것들", lead="로봇팔부터 로켓까지.",
   blocks=[("cards",[
     ("Robot arm","하모닉 드라이브 6축 로봇팔","감속기를 자체 설계하고 있어요. 진행 중."),
     ("Quadruped","ALP 17자유도 강아지형 로봇","KRoC 2027 RED Show에 출품했어요."),
     ("Quadruped","4족 보행 로봇개","실리콘 발바닥을 주조해 보행을 안정화했어요."),
     ("Autonomy","ATOM Car","ROS 2 기반 자율주행 차량."),
     ("Autonomy","SLAM Bot","Orange Pi 5 + YDLidar, Nav2."),
     ("Learning","LeRobot 로봇팔","모방학습으로 동작을 가르쳤어요."),
     ("Fabrication","3D 프린터 직접 제작","프린터를 직접 만들었어요."),
     ("Rocket","로켓단","라이트온 × 아톰, R2SK 2026 출전.")])]),
 ]),
# ───────────────────────── 04 Pre-Aligner
dict(
 slug="wafer", no="04", name="Pre-Aligner", kicker="캡스톤 · 반도체 장비", period="2026.1학기",
 tagline="이송 암 하나로 웨이퍼 정렬까지",
 intro="별도 프리얼라이너 모듈 없이, 웨이퍼를 옮기는 이송 암 안에서 정렬까지 끝내는 200mm 웨이퍼 POC예요. 5축 스테퍼 모션 시스템의 기구를 설계하고 제작했어요.",
 img=None, alt="", cap="",
 role="5축 모션 기구 설계 · 프로토타입 제작",
 links=[], awards=[],
 chips=["ATmega128A","스테퍼 모터 ×5","레이저","포토다이오드","200mm 웨이퍼"],
 arch=dict(title="정렬이 일어나는 경로",
  cols=[
   ("D1","감지","광학",[("레이저","웨이퍼 가장자리에 빛을 쏨"),("포토다이오드","가려지는 빛의 세기를 읽음")]),
   ("D2","제어","ATmega128A",[("신호 처리","포토다이오드 값으로 정렬 기준 탐색"),("모션 명령","5축 스테퍼 구동")]),
   ("D3","기구","이송 암",[("5축 모션","옮기면서 돌리고 맞춤"),("별도 모듈 없음","프리얼라이너 장비를 따로 두지 않음")]),
  ], note="정렬 오차가 목표 ±0.5°에 근접했어요"),
 sections=[
  dict(h="숫자로 보면", lead="",
   blocks=[("stats",[("1/10","산업용 프리얼라이너($30,000) 대비 비용"),("±0.5°","정렬 오차 목표, 근접"),("5축","스테퍼 모션 시스템")])]),
 ]),
# ───────────────────────── 05 PawTouch
dict(
 slug="pawtouch", no="05", name="PawTouch", kicker="HCI 논문 · 햅틱 하드웨어", period="2025–26",
 tagline="급가속하는 순간, 허벅지 위 발바닥이 살며시 쥐어요",
 intro="급가속·급제동은 전기차 배터리 수명을 깎는 주요 원인이지만, 운전 중에는 알아차리기 어려워요. PawTouch는 페달 입력으로 급한 조작을 실시간 감지하고, 운전자 허벅지에 얹은 실리콘 발바닥이 부드럽게 쥐어 알려 주는 햅틱 인터페이스예요.",
 img=None, alt="", cap="",
 role="햅틱 피드백 하드웨어 제작 · 아이디어 디벨롭 (5인 공동연구)",
 links=[("HCII 2026 · DOI 10.1007/978-3-032-30819-1_27 ↗","https://doi.org/10.1007/978-3-032-30819-1_27")],
 awards=["HCI International 2026 Posters (Springer CCIS 3049) 게재"],
 chips=["ESP32 ×2","BLE","포텐셔미터 페달","서보 ×4","텐던 구동","실리콘 몰딩","LED 띠","IRB 승인 실험"],
 arch=dict(title="페달에서 허벅지까지",
  cols=[
   ("D1","감지 노드","ESP32 #1",[("페달 모듈","가속·브레이크 페달, 포텐셔미터"),("정규화","페달별 동적 min-max → x ∈ [0,1]"),("20Hz 샘플링","Δt = 0.05s, 1차 후방차분 Δx"),("이벤트 판정","임계치 초과 + 쿨다운")]),
   ("BLE","무선","1바이트",[("‘1’","급가속"),("‘2’","급제동")]),
   ("D2","구동 노드","ESP32 #2",[("서보 ×4","텐던(케이블) 구동 4손가락"),("쥐기 제스처","안으로 접혀 쥐고, 잠시 머문 뒤 복귀"),("LED 띠","파랑 → 빨강 → 파랑"),("실리콘 장갑","전체를 감싸는 부드러운 발바닥")]),
  ], note="햅틱이 주 채널, 조명은 보조 신호예요"),
 sections=[
  dict(h="왜 발바닥인가", lead="경고음 대신, 놀라지 않을 만큼 부드러운 넛지를 원했어요.",
   blocks=[("cards",[("Problem","배터리는 운전 습관에 닳는다","급가속·급제동 같은 고부하 운전은 전기차 배터리 수명을 줄이는 주요 원인이에요."),("Barrier","사후 피드백은 늦다","기존 운전 평가는 운전이 끝난 뒤 화면으로 보여 줘요. 그 순간의 조작을 바꾸긴 어려워요."),("Idea","허벅지 위의 동물 발","페달 조작을 방해하지 않는 왼쪽 허벅지에, 위협적이지 않은 동물 발 모양의 촉각 인터페이스를 얹었어요.")])]),
  dict(h="급한 조작을 잡아내는 법", lead="20Hz로 페달 값을 읽고, 변화량이 임계치를 넘으면 이벤트로 봐요. 임계치는 두 방식으로 실험했어요.",
   blocks=[("cards",[("Fixed","고정 임계치","가속 Δx ≥ 0.09 이면서 페달 ≥ 0.40, 브레이크 Δx ≥ 0.08. 한 번의 조작이 여러 번 잡히지 않게 0.4초 쿨다운."),("Personalized","개인화 임계치","15초 보정 동안 모은 양의 Δx에서 95번째 백분위를 임계치로(0.02–0.30로 제한). EMA(α = 0.3)로 노이즈를 거르고 쿨다운 0.25초.")])]),
  dict(h="쥐었다가 놓기까지", lead="이벤트 하나가 손길 하나가 돼요.",
   blocks=[("steps",[("신호 수집","페달 값 20Hz 샘플링"),("신호 계산","Δx와 임계치 비교"),("상태 전환","BLE로 ‘1’ 또는 ‘2’ 전송"),("촉각 피드백","네 손가락이 안으로 접혀 허벅지를 살짝 쥠 · LED 빨강"),("복귀","손가락을 펴고 LED 파랑으로")])]),
  dict(h="18명이 직접 밟아 봤어요", lead="급가속·급제동이 잦은 주행 영상을 보며 페달을 밟는 고정형 시뮬레이터 실험이에요. 홍익대 IRB 승인을 받았어요.",
   blocks=[("steps",[("동의 · 적응","페달 감도와 영상 반응 방식에 익숙해지기"),("보정","개인화 조건만 15초"),("기준 주행","피드백 없이 약 84초"),("피드백 주행","같은 시나리오, PawTouch 착용"),("설문","15문항")]),
           ("p","고정 임계치 13명, 개인화 임계치 5명. 언제 작동하는지는 미리 알려 주지 않았어요. 고부하 시간, 누적 강도, 이벤트 수, RMS 저크로 변화를 봤어요.")]),
  dict(h="세기를 줄였어요", lead="급한 조작 자체가 사라지진 않았지만, 그 세기와 거칠기가 줄었어요.",
   blocks=[("stats",[("p = .007","고정 · 누적 강도 감소 (dz 0.898)"),("p = .031","고정 · RMS 저크 감소 (dz 0.676)"),("p = .043","개인화 · 고부하 시간 감소 (t-test, 탐색적)")]),
           ("p","고정 임계치는 조작의 세기와 거칠기를, 개인화 임계치는 고부하 상태에서 빠져나오는 시간을 줄이는 쪽으로 작용했어요. 막는 장치가 아니라 조작을 다듬는 넛지에 가까워요."),
           ("cards",[("Liked","직관적이고 방해되지 않음","참가자들은 촉각 신호가 직관적이고 허벅지 위치가 거슬리지 않는다고 했어요."),("Limit","두꺼운 옷 · 서보 소리","두꺼운 옷이나 높은 과제 부하에서는 촉감이 약했고, 서보 소리가 의도치 않은 청각 신호가 됐어요."),("Next","실차에 가까운 환경으로","고충실도 시뮬레이터나 실차에서, 소음을 없앤 하드웨어로 팔·안전벨트 같은 다른 위치도 시험할 계획이에요.")])]),
 ]),
# ───────────────────────── 06 CARLA × 6DOF
dict(
 slug="carla-6dof", no="06", name="CARLA × 6DOF", kicker="AutomotiveUI ’26 · UROP · 시뮬레이터", period="2026.04–07",
 tagline="자율주행차가 자기 실수를 직접 설명하게",
 intro="규칙을 다 지키는 완전자율주행차도 회전교차로에서 계속 머뭇거리거나 물웅덩이에서 미끄러질 수 있어요. 탑승자는 왜 그런지 몰라 답답하고 불안해져요. 차가 자기 오류를 스스로 설명하는 HMI를 설계하고, 사람 실험 전에 그 자극을 검증하는 Passenger-in-the-Loop 테스트베드를 만들었어요.",
 img=None, alt="", cap="",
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
  dict(h="규칙을 지켜도 답답한 차", lead="고장도 위반도 아닌데 승차감이 무너지는 상황을 다뤘어요.",
   blocks=[("cards",[("Problem","블랙박스 앞의 탑승자","차가 왜 그러는지 모르면 탑승자는 단서를 인지하지도, 이해하지도, 다음을 예측하지도 못해요. 상황 인식(SA)을 잃어요."),("Frame","SOTIF의 기능 불충분","이런 행동은 ISO 21448 SOTIF가 말하는 기능·출력 불충분(FI/OI)이에요."),("Gap","탑승자를 향한 자기 설명","기존 자연어 설명은 운전자를 향하거나 모델 해석에서 멈춰요. 차가 자기 오류를 탑승자에게 설명하는 설계는 드물어요.")])]),
  dict(h="두 개의 시나리오", lead="SOTIF 불충분의 양 끝, 위험하지 않은 것과 위험에 닿는 것을 하나씩 골랐어요.",
   blocks=[("cards",[("C1 · Frustration","회전교차로 데드락","너무 보수적인 간격 기준 때문에 진입·차선 변경·진출이 계속 미뤄져요. 진입 지연, 차선 변경 실패로 인한 회전, 강제 정지, 출구 놓침의 4단계."),("C2 · Anxiety","수막현상","노면 마찰 저하를 감지하지 못해 제동거리와 제어를 잃어요. 평지·오르막·내리막 전환에서 점점 커지는 세 번의 미끄러짐(E1 < E2 < E3).")])]),
  dict(h="차가 스스로 말해요", lead="VLA 모델의 추론 흐름(SimLingo, Alpamayo-R1)을 Endsley의 SA 3단계에 맞춰 문장으로 만들었어요. 실험에서는 미리 쓴 문장을 Wizard-of-Oz로 띄워요.",
   blocks=[("table",["단계","Zoom-In · 원인 (SA 1–2)","Zoom-Out · 다음 행동 (SA 3)"],[["C1-5 ★","제 차선 변경 간격 기준이 너무 보수적이에요.","간격이 생기면 차선을 바꿔 볼게요."],["C2-3 ★","제 센서가 도로 위 물웅덩이를 미리 식별하지 못했어요.","노면을 더 주의 깊게 읽을게요."]]),
           ("p","★ = 차가 자기 기능 불충분을 거슬러 추론한 원인 문장. 오류 구간의 문장은 시각과 음성에서 글자 하나까지 같아요.")]),
  dict(h="사람 없이 먼저 검증했어요", lead="시나리오마다 100번씩 사람 없이 재생해, 자극이 의도대로 안정적으로 나오는지 봤어요.",
   blocks=[("stats",[("100 × 2","시나리오별 무인 재생"),("CV ≤ 0.4%","C1 · 6개 지표 모두, 충돌 0"),("≈24Hz","CARLA → HMI 스트리밍 (24.7 · 23.7Hz)"),("89 / 100","C2 분석 가능 재생")]),
           ("p","6개 지표: 최소 TTC, 최대 저크, 최대 요레이트·횡가속도, 제동 반응 지연, 오버슈트·회복, 차선 이탈. C2는 미끄러짐이 스크립트 임펄스라 실행마다 달라져서, 한 점이 아니라 분포로 특성화했어요.")]),
  dict(h="다음 실험", lead="시각·음성 모달리티와 시나리오를 교차하는 피험자 내 실험을 No-HMI 기준과 비교할 예정이에요.",
   blocks=[("steps",[("신뢰","Jian 신뢰 척도"),("불안","STAI-S"),("상황 인식","SART"),("작업 부하","NASA-TLX"),("시선 · 멀미","시선 추적 · SSQ")])]),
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
.arrow{align-self:center;color:var(--mute);font-weight:800;font-size:18px;flex:none}
.arch .note{margin:20px 0 0;font-size:15px;font-weight:700;color:var(--ink)}
.arch .note:before{content:"→ ";color:var(--blue)}

section.blk{padding-top:96px}
.num{font-size:15px;font-weight:800;color:var(--blue);font-variant-numeric:tabular-nums}
section.blk h2{margin:6px 0 10px;font-size:clamp(28px,3.6vw,42px);letter-spacing:-.04em;line-height:1.2;font-weight:800;text-wrap:balance}
.lead{margin:0 0 28px;color:var(--sub);font-size:18px;max-width:780px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px;margin:0 0 20px}
.card{background:var(--gray);border-radius:22px;padding:22px 22px 24px}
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
    if t == "table":
        head = "".join(f"<th>{E(h)}</th>" for h in b[1])
        rows = "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in b[2])
        return f'<div class="tbl"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
    raise ValueError(t)

def arch(a):
    if not a: return ""
    parts = []
    for i, (tag, title, sub, nodes) in enumerate(a["cols"]):
        thin = " thin" if len(nodes) <= 2 and not tag.startswith("D") else ""
        nd = "".join(f'<div class="node"><b>{E(n)}</b><span>{E(s)}</span></div>' for n, s in nodes)
        parts.append(f'<div class="col{thin}"><div class="h"><b>{E(tag)}</b><strong>{E(title)}</strong><em>{E(sub)}</em></div>{nd}</div>')
        if i < len(a["cols"]) - 1:
            parts.append('<div class="arrow" aria-hidden="true">→</div>')
    note = f'<p class="note">{E(a["note"])}</p>' if a.get("note") else ""
    return f'<section class="arch rv" aria-label="시스템 구성"><h2>시스템 구성</h2><p class="t">{E(a["title"])}</p><div class="flow">{"".join(parts)}</div>{note}</section>'

def page(p, prev, nxt):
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
<link rel="stylesheet" href="../work.css">
</head>
<body>
<header><div class="wrap nav"><a class="back" href="../../#work">← 포트폴리오</a><a class="logo" href="../../">eunchae13<i>.</i>me</a></div></header>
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
  {pager}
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

if __name__ == "__main__":
    main()
