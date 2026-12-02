"""화면 이미지 위 영어 문구 위치(OCR로 찾고 손으로 다듬음)와 번역을 tablet.html 용 데이터로 만듭니다.
   python tools/build_i18n.py  →  i18n.js"""
import json, os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = {  # 영어: (한국어, 中文)
 'Vehicle stopped': ('차량 정지됨', '车辆已停止'),
 'Autonomous driving': ('자율주행 중', '自动驾驶中'),
 'Insurer call active': ('보험사 통화 중', '保险公司通话中'),
 'Surround camera': ('서라운드 카메라', '环视摄像头'),
 'Autonomous driving.big': ('자율주행 중', '自动驾驶中'),
 'Destination in @@ km': ('목적지까지 @@ km', '距目的地 @@ 公里'),
 'Navigation active.': ('내비게이션 작동 중', '导航进行中'),
 'Checking what happened': ('무슨 일이 있었는지 확인하고 있어요', '正在确认发生了什么'),
 'Cameras and collision sensors are checking the vehicle.': ('카메라와 충돌 센서로 차량을 점검하고 있어요.', '摄像头和碰撞传感器正在检查车辆。'),
 'Incident check': ('사고 점검', '事故检查'),
 'Rear camera': ('후방 카메라', '后视摄像头'),
 'Collision sensor data': ('충돌 센서 데이터', '碰撞传感器数据'),
 'Camera footage': ('카메라 영상', '摄像头画面'),
 'Vehicle system status': ('차량 시스템 상태', '车辆系统状态'),
 'Approx. 10–20 seconds': ('약 10–20초', '约 10–20 秒'),
 'Please wait. The emergency countdown has already started.': ('잠시만 기다려 주세요. 긴급 카운트다운이 이미 시작됐어요.', '请稍候，紧急倒计时已经开始。'),
 'Automatic 119 call': ('119 자동 신고', '自动拨打 119'),
 'No safety response? We will call 119.': ('안전 응답이 없으면 119에 신고할게요.', '若无安全回应，将拨打 119。'),
 'Started when a collision was detected.': ('충돌이 감지된 순간부터 시작됐어요.', '检测到碰撞时开始计时。'),
 "I'm okay, cancel": ('괜찮아요, 취소', '我没事，取消'),
 'No accident confirmed': ('사고가 아닌 것으로 확인됐어요', '已确认未发生事故'),
 'The vehicle is ready when you are.': ('준비되시면 바로 출발할 수 있어요.', '您准备好后车辆即可出发。'),
 'Resume driving?': ('다시\n출발할까요?', '要继续\n行驶吗？'),
 'Would you like to continue your journey?': ('이어서 이동하시겠어요?', '要继续您的行程吗？'),
 'Yes': ('네', '是'),
 'No': ('아니요', '否'),
 'Voice assistant ready. Say yes or no, or select an option.': ('음성 안내 준비 완료. “네” 또는 “아니요”라고 말하거나 선택하세요.', '语音助手已就绪。请说“是”或“否”，或直接选择。'),
 'The vehicle will remain stopped': ('차량은 정지 상태로 있을게요', '车辆将保持停止'),
 'Take your time. The surround view remains available.': ('천천히 하세요. 주변 영상은 계속 볼 수 있어요.', '请不要着急，环视画面可随时查看。'),
 'Surround view': ('주변 영상', '环视画面'),
 'Front': ('전방', '前方'), 'Rear': ('후방', '后方'), 'Left': ('왼쪽', '左侧'), 'Right': ('오른쪽', '右侧'),
 'Drag to look around': ('드래그해서 둘러보기', '拖动查看四周'),
 'Reset': ('초기화', '重置'),
 'Tap to speak': ('눌러서 말하기', '点击说话'),
 'How can I help?': ('무엇을 도와드릴까요?', '需要什么帮助？'),
 'You said you are not injured. Tell me which service you need.': ('다치지 않았다고 하셨어요. 필요한 서비스를 말씀해 주세요.', '您说您没有受伤。请告诉我您需要哪项服务。'),
 'Call 119': ('119 신고', '拨打 119'),
 'Contact my insurer': ('보험사 연결', '联系保险公司'),
 'Call the police': ('경찰 신고', '报警'),
 'Emergency help': ('긴급 구조 요청', '紧急求助'),
 'Call your insurer and send the incident details': ('보험사에 전화하고\n사고 정보를 보내요', '致电保险公司\n并发送事故信息'),
 'Contact the police service': ('경찰에 연락해요', '联系警方'),
 'Customer support': ('고객센터', '客服中心'),
 'For issues the other services cannot resolve, say “Customer support”.': ('다른 서비스로 해결되지 않으면 “고객센터”라고 말하세요.', '其他服务无法解决时，请说“客服中心”。'),
 'Automatic 119 is off': ('119 자동 신고가 꺼졌어요', '已关闭自动拨打 119'),
 'Listening...': ('듣고 있어요…', '正在聆听…'),
 'Tell me which service you need.': ('필요한 서비스를 말씀해 주세요.', '请告诉我您需要的服务。'),
 "Speak naturally. We're listening.": ('편하게 말씀하세요. 듣고 있어요.', '请自然地说，我们正在聆听。'),
 'Your spoken words appear here as a read-only transcript.': ('말씀하신 내용이 여기에 글자로 표시돼요.', '您说的话会以文字显示在这里。'),
 'Stop speaking': ('말하기 중지', '停止说话'),
 'Calling 119': ('119에 연결 중', '正在拨打 119'),
 'Emergency help requested by voice.': ('음성으로 긴급 구조를 요청했어요.', '已通过语音请求紧急救助。'),
 'Connecting...': ('연결하는 중…', '正在连接…'),
 'Your voice request was recognized.': ('음성 요청을 알아들었어요.', '已识别您的语音请求。'),
 'The vehicle remains stopped.': ('차량은 정지 상태예요.', '车辆保持停止。'),
 'End call': ('통화 종료', '结束通话'),
 'Contacting your insurer': ('보험사에 연결하고 있어요', '正在联系您的保险公司'),
 'Insurer call connected': ('보험사와 연결됐어요', '已接通保险公司'),
 'Sending the requested incident report': ('요청하신 사고 보고서를 보내고 있어요', '正在发送您请求的事故报告'),
 'Report transfer': ('전송 항목', '报告传输'),
 'Location': ('위치', '位置'), 'Date and time': ('날짜와 시간', '日期和时间'),
 'Location and time': ('위치와 시간', '位置和时间'),
 'Seoul Station · Hangang-daero': ('서울역 · 한강대로', '首尔站 · 汉江大路'),
 'Damage assessment': ('피해 평가', '损伤评估'),
 'AI estimated damage': ('AI 추정 피해', 'AI 估计损伤'),
 'Impact location': ('충격 위치', '撞击位置'),
 'Rear bumper deformation': ('뒤 범퍼 변형', '后保险杠变形'),
 'Rear bumper': ('뒤 범퍼', '后保险杠'),
 'Incident summary': ('사고 요약', '事故摘要'),
 'Camera evidence': ('카메라 증거', '摄像头证据'),
 'A vehicle behind made contact while the vehicle was stopped.': ('정차 중 뒤차가\n차량에 부딪혔어요.', '车辆停止时\n被后方车辆碰撞。'),
 'Requested by voice': ('음성으로 요청함', '通过语音请求'),
 '4 camera images and the event clip attached': ('카메라 사진 4장과 사고 영상 첨부', '已附 4 张摄像头图片和事件视频'),
 'Incident details are sent after your request.': ('요청하시면 사고 정보가 전송돼요.', '事故信息将在您请求后发送。'),
 'Insurer call completed': ('보험사 통화가 끝났어요', '保险公司通话已结束'),
 'The requested incident report has been sent.': ('요청하신 사고 보고서를 보냈어요.', '您请求的事故报告已发送。'),
 'Your insurer received the incident details': ('보험사가 사고 정보를 받았어요', '保险公司已收到事故信息'),
 'Receipt SG-2026-1127-0142': ('접수번호 SG-2026-1127-0142', '受理编号 SG-2026-1127-0142'),
 'Location and time sent': ('위치·시간 전송됨', '位置和时间已发送'),
 'Damage assessment sent': ('피해 평가 전송됨', '损伤评估已发送'),
 'Incident summary sent': ('사고 요약 전송됨', '事故摘要已发送'),
 'Camera evidence sent': ('카메라 증거 전송됨', '摄像头证据已发送'),
 'Your insurer will review the report and follow up. You can ask for another service when you are ready.': ('보험사가 보고서를 검토한 뒤 연락드릴 거예요.\n준비되시면 다른 서비스도 요청할 수 있어요.', '保险公司将审核报告并与您联系。\n准备好后，您可以请求其他服务。'),
 'Call ended. Report sent.': ('통화 종료 · 보고서 전송 완료', '通话结束，报告已发送'),
 'Continue': ('계속', '继续'),
 'Calling the police': ('경찰에 연결 중', '正在报警'),
 'Police contact requested by voice.': ('음성으로 경찰 연결을 요청했어요.', '已通过语音请求联系警方。'),
 'Support for an unresolved issue.': ('해결되지 않은 문제를 도와드려요.', '帮您解决未解决的问题。'),
 'Connected to customer support': ('고객센터와 연결됐어요', '已接通客服中心'),
 'Help with issues the other services could not resolve.': ('다른 서비스로 해결하지 못한\n문제를 도와드려요.', '协助处理其他服务\n未能解决的问题。'),
 'What else do you need?': ('또 무엇이 필요하세요?', '您还需要什么？'),
 'I want to get out': ('차에서 내리고 싶어요', '我想下车'),
 'Tell me if you would like to leave the vehicle.': ('차에서 내리고 싶으면 말씀해 주세요.', '如果您想下车，请告诉我。'),
 'Leaving the vehicle': ('차에서 내리기', '下车'),
 'I can help you arrange your next journey.': ('다음 이동을 도와드릴게요.', '我可以帮您安排接下来的行程。'),
 'Would you like me to request another ride?': ('다른 차량을\n불러 드릴까요?', '需要为您\n叫另一辆车吗？'),
 'Requesting another ride': ('다른 차량을 요청하는 중', '正在为您叫车'),
 'Please wait.': ('잠시 기다려 주세요.', '请稍候。'),
 'Finding another ride for you': ('다른 차량을 찾고 있어요', '正在为您寻找车辆'),
 'The vehicle will remain stopped while we wait.': ('기다리는 동안 차량은 정지해 있어요.', '等待期间车辆将保持停止。'),
 'Exit only when it is safe': ('안전할 때만 내리세요', '请在安全时下车'),
 'The vehicle is stopped in the road. Check the surroundings before opening a door.': ('차량이 도로 위에 멈춰 있어요. 문을 열기 전에 주변을 확인하세요.', '车辆停在道路上。开门前请确认周围情况。'),
 'Calling 119 automatically': ('119에 자동으로 연결 중', '正在自动拨打 119'),
 'No safety confirmation was received.': ('안전 확인 응답이 없었어요.', '未收到安全确认。'),
 'Automatic call': ('자동 신고', '自动呼叫'),
 'No confirmation of safety was received within 120 seconds.': ('120초 안에 안전 확인이 없었어요.', '120 秒内未收到安全确认。'),
 'Surround cameras · drag to explore all four views': ('서라운드 카메라 · 드래그해서 네 방향을 둘러보세요', '环视摄像头 · 拖动查看四个方向'),
 'Back': ('뒤로', '返回'),
 'No accident reported': ('사고 없음으로 접수했어요', '已记录为未发生事故'),
 'Please confirm': ('확인해 주세요', '请确认'),
 'A collision was detected. Did an accident occur?': ('충돌이 감지됐어요. 사고가 났나요?', '检测到碰撞。是否发生了事故？'),
 'Did an accident occur?': ('사고가\n났나요?', '是否发生了\n事故？'),
 'Check the surround view and say yes or no.': ('주변 영상을 보고 “네” 또는 “아니요”라고 말해 주세요.', '请查看环视画面，并回答“是”或“否”。'),
 'Yes, an accident': ('네, 사고가 났어요', '是，发生了事故'),
 'No accident': ('사고 아니에요', '没有事故'),
 'Your safety comes first': ('안전이 먼저예요', '您的安全最重要'),
 'Before we contact other services, please tell me how you are.': ('다른 서비스에 연결하기 전에 지금 상태를 알려 주세요.', '在联系其他服务之前，请告诉我您的情况。'),
 'Are you injured?': ('다치셨나요?', '您受伤了吗？'),
 'Say “Yes, I’m injured” for immediate 119 assistance, or tell me that you are not injured.': ('바로 119 도움이 필요하면 “네, 다쳤어요”라고 말하거나, 다치지 않았다고 알려 주세요.', '如需立即获得 119 救助，请说“是，我受伤了”；没有受伤也请告诉我。'),
 'Yes, I’m injured — call 119': ('네, 다쳤어요 — 119 신고', '是，我受伤了 — 拨打 119'),
 'No, I’m not injured': ('아니요, 다치지 않았어요', '不，我没有受伤'),
 '119 comes first': ('119가 먼저예요', '119 优先'),
 'If you are injured, I will connect you directly to emergency help.': ('다치셨다면 바로 긴급 구조로 연결해 드릴게요.', '如果您受伤了，我会直接为您联系紧急救助。'),
 'You can respond by voice.': ('음성으로 대답할 수 있어요.', '您可以用语音回答。'),
 'Emergency help requested.': ('긴급 구조를 요청했어요.', '已请求紧急救助。'),
 'Emergency assistance has been requested.': ('긴급 구조 요청을 보냈어요.', '已发出紧急救助请求。'),
 'Automatic 119 cancelled': ('119 자동 신고 취소됨', '已取消自动拨打 119'),
 'Continue the accident checks. Emergency help is still available.': ('사고 확인은 계속할게요. 긴급 구조는 언제든 요청할 수 있어요.', '事故检查将继续，仍可随时请求紧急救助。'),
}
# 화면별 문구 위치 [x0,y0,x1,y1, 영어키, 정렬(l/c/r), 글자크기(선택), 여러줄(선택)]
VS = [1880, 96, 2146, 132, 'Vehicle stopped', 'r']
CD = [VS, [85, 232, 1000, 306, 'Checking what happened'], [83, 326, 995, 366, 'Cameras and collision sensors are checking the vehicle.'],
      [1384, 452, 1740, 498, 'Incident check'], [200, 476, 380, 507, 'Rear camera'], [1450, 576, 1830, 612, 'Collision sensor data'],
      [1450, 690, 1740, 730, 'Camera footage'], [1455, 808, 1840, 848, 'Vehicle system status'], [1466, 963, 1805, 998, 'Approx. 10–20 seconds'],
      [126, 1141, 1380, 1191, 'Please wait. The emergency countdown has already started.'], [178, 1306, 600, 1357, 'Automatic 119 call'],
      [540, 1382, 1300, 1431, 'No safety response? We will call 119.'], [540, 1448, 1180, 1496, 'Started when a collision was detected.'],
      [1330, 1378, 1690, 1434, "I'm okay, cancel", 'c'], [1900, 1376, 2125, 1424, 'Call 119', 'c', 34]]
# 119 카운트다운 띠 (확인·부상 화면 공통)
CDBAR = [[178, 1306, 600, 1357, 'Automatic 119 call'], [540, 1382, 1300, 1431, 'No safety response? We will call 119.'],
         [540, 1448, 1180, 1496, 'Started when a collision was detected.'], [1330, 1378, 1690, 1434, "I'm okay, cancel", 'c'], [1900, 1376, 2125, 1424, 'Call 119', 'c', 34]]
# 자동 119를 취소한 뒤의 띠 (sg02c·sg20c·sg03c 이미지의 y=1240 아래)
CXL = [[200, 1318, 900, 1378, 'Automatic 119 cancelled'], [112, 1440, 1290, 1494, 'Continue the accident checks. Emergency help is still available.'],
       [1720, 1350, 2135, 1410, 'Call 119', 'c', 34]]
CHIPS = [[212, 558, 300, 588, 'Front', 'l', 26], [1250, 554, 1335, 588, 'Rear', 'l', 26], [205, 917, 290, 952, 'Left', 'l', 26], [1250, 922, 1340, 957, 'Right', 'l', 26]]
SPEAK = [990, 1468, 1310, 1528, 'Tap to speak']
ENDC = [1950, 1468, 2125, 1512, 'End call']
STOP = [VS, [101, 1472, 560, 1511, 'The vehicle remains stopped.'], ENDC]
CARDS = lambda d: [[133, 586 + d, 400, 641 + d, 'Call 119', 'l', 34], [854, 586 + d, 1310, 641 + d, 'Contact my insurer', 'l', 34], [1575, 586 + d, 1915, 641 + d, 'Call the police', 'l', 34],
                   [133, 679 + d, 400, 719 + d, 'Emergency help'], [850, 678 + d, 1290, 764 + d, 'Call your insurer and send the incident details', 'l', 32, 1],
                   [1575, 678 + d, 2010, 719 + d, 'Contact the police service']]
S = {
 'sg01': [[1840, 91, 2150, 134, 'Autonomous driving', 'r'], [140, 712, 1000, 928, 'Autonomous driving.big', 'l', 104],
          [140, 995, 700, 1045, 'Destination in @@ km'], [96, 1468, 400, 1512, 'Navigation active.']],
 'sg02': CD,
 'sg20': [VS, [80, 232, 600, 296, 'Please confirm'], [78, 326, 880, 362, 'A collision was detected. Did an accident occur?'],
          [136, 606, 760, 760, 'Did an accident occur?', 'l', 66, 1], [136, 798, 740, 900, 'Check the surround view and say yes or no.', 'l', 32, 1],
          [160, 985, 820, 1040, 'Yes, an accident', 'c', 34], [160, 1112, 820, 1166, 'No accident', 'c', 34],
          [980, 438, 1290, 482, 'Surround view'], [1068, 553, 1250, 595, 'Front', 'l', 26], [1677, 553, 1860, 595, 'Rear', 'l', 26],
          [1068, 838, 1250, 880, 'Left', 'l', 26], [1677, 838, 1860, 880, 'Right', 'l', 26],
          [980, 1128, 1290, 1170, 'Drag to look around'], [1995, 1128, 2110, 1168, 'Reset', 'c']] + CDBAR,
 'sg03': [VS, [80, 232, 900, 306, 'Your safety comes first'], [80, 326, 1100, 366, 'Before we contact other services, please tell me how you are.'],
          [143, 626, 1000, 724, 'Are you injured?', 'l', 80], [143, 764, 1290, 872, 'Say “Yes, I’m injured” for immediate 119 assistance, or tell me that you are not injured.', 'l', 34, 1],
          [170, 995, 1230, 1058, 'Yes, I’m injured — call 119', 'c', 34], [170, 1122, 1230, 1184, 'No, I’m not injured', 'c', 34],
          [1560, 760, 2020, 815, '119 comes first', 'c'], [1430, 876, 2110, 986, 'If you are injured, I will connect you directly to emergency help.', 'l', 34, 1],
          [1430, 1076, 2110, 1126, 'You can respond by voice.']] + CDBAR,
 'sg26': [[84, 232, 440, 306, 'Calling 119'], [84, 326, 600, 366, 'Emergency help requested.'], [600, 791, 1690, 872, 'Calling 119', 'c'],
          [800, 907, 1490, 967, 'Connecting...', 'c'], [600, 1134, 1690, 1181, 'Emergency assistance has been requested.', 'c']] + STOP,
 'sg04': [VS, [85, 232, 830, 308, 'No accident reported'], [82, 326, 660, 366, 'The vehicle is ready when you are.'],
          [140, 634, 640, 840, 'Resume driving?', 'l', 92, 1], [138, 912, 720, 1018, 'Would you like to continue your journey?', 'l', 40, 1],
          [222, 1190, 415, 1242, 'Yes', 'c'], [600, 1190, 815, 1242, 'No', 'c'], [98, 1472, 980, 1511, 'Voice assistant ready. Say yes or no, or select an option.']],
 'sg05': [VS, [83, 232, 1120, 305, 'The vehicle will remain stopped'], [82, 326, 950, 366, 'Take your time. The surround view remains available.'],
          [124, 440, 430, 480, 'Surround view']] + CHIPS + [[124, 1288, 430, 1327, 'Drag to look around'], [2005, 1290, 2110, 1322, 'Reset', 'c'], SPEAK],
 'sg06': [VS, [85, 234, 600, 305, 'How can I help?'], [82, 326, 1080, 366, 'You said you are not injured. Tell me which service you need.']] + CARDS(0) +
         [[132, 924, 470, 967, 'Customer support'], [132, 979, 1215, 1018, 'For issues the other services cannot resolve, say “Customer support”.'],
          [210, 1257, 720, 1305, 'Automatic 119 is off'], SPEAK],
 'sg07': [VS, [85, 232, 440, 306, 'Listening...'], [82, 326, 600, 366, 'Tell me which service you need.'],
          [700, 1078, 1590, 1123, "Speak naturally. We're listening.", 'c'], [700, 1240, 1590, 1278, 'Your spoken words appear here as a read-only transcript.', 'c'],
          [998, 1466, 1310, 1528, 'Stop speaking']],
 'sg08': [[84, 232, 440, 306, 'Calling 119'], [84, 326, 680, 366, 'Emergency help requested by voice.'], [600, 791, 1690, 872, 'Calling 119', 'c'],
          [800, 907, 1490, 967, 'Connecting...', 'c'], [700, 1134, 1590, 1181, 'Your voice request was recognized.', 'c']] + STOP,
 'sg09': [[1860, 96, 2146, 128, 'Insurer call active', 'r'], [84, 232, 870, 306, 'Contacting your insurer'], [82, 326, 670, 366, 'Your voice request was recognized.'],
          [200, 440, 720, 485, 'Insurer call connected'], [136, 642, 1040, 697, 'Sending the requested incident report'], [1541, 645, 1880, 696, 'Report transfer'],
          [135, 741, 260, 769, 'Location'], [804, 741, 1000, 769, 'Date and time'], [1608, 767, 1930, 802, 'Location and time'],
          [134, 791, 720, 837, 'Seoul Station · Hangang-daero'], [1608, 884, 1980, 925, 'Damage assessment'], [133, 914, 430, 950, 'AI estimated damage'],
          [804, 914, 1020, 950, 'Impact location'], [134, 966, 620, 1011, 'Rear bumper deformation'], [804, 965, 1050, 1009, 'Rear bumper'],
          [1612, 998, 1930, 1039, 'Incident summary'], [135, 1083, 385, 1118, 'Incident summary'], [1600, 1110, 1920, 1150, 'Camera evidence'],
          [133, 1139, 1020, 1240, 'A vehicle behind made contact while the vehicle was stopped.', 'l', 36, 1], [1539, 1265, 1850, 1303, 'Requested by voice'],
          [188, 1289, 900, 1336, '4 camera images and the event clip attached'], [100, 1471, 770, 1511, 'Incident details are sent after your request.'], ENDC],
 'sg10': [VS, [85, 235, 820, 305, 'Insurer call completed'], [82, 326, 830, 366, 'The requested incident report has been sent.'],
          [312, 472, 1515, 526, 'Your insurer received the incident details'], [314, 574, 870, 620, 'Receipt SG-2026-1127-0142'],
          [220, 786, 615, 822, 'Location and time sent'], [1262, 788, 1710, 829, 'Damage assessment sent'], [220, 950, 620, 991, 'Incident summary sent'],
          [1262, 950, 1650, 985, 'Camera evidence sent'],
          [145, 1133, 1145, 1239, 'Your insurer will review the report and follow up. You can ask for another service when you are ready.', 'l', 34, 1],
          [100, 1472, 480, 1511, 'Call ended. Report sent.'], [1895, 1468, 2110, 1512, 'Continue', 'c']],
 'sg11': [[84, 232, 660, 306, 'Calling the police'], [84, 326, 650, 366, 'Police contact requested by voice.'], [600, 791, 1690, 871, 'Calling the police', 'c'],
          [800, 907, 1490, 967, 'Connecting...', 'c'], [700, 1134, 1590, 1181, 'Your voice request was recognized.', 'c']] + STOP,
 'sg12': [[84, 234, 690, 305, 'Customer support'], [83, 326, 620, 366, 'Support for an unresolved issue.'], [520, 794, 1770, 871, 'Connected to customer support', 'c'],
          [565, 1065, 1240, 1162, 'Help with issues the other services could not resolve.', 'l', 34, 1]] + STOP,
 'sg13': [VS, [82, 234, 870, 305, 'What else do you need?'], [82, 326, 610, 366, 'Tell me which service you need.']] + CARDS(19) +
         [[212, 922, 660, 1003, 'I want to get out'], [228, 1009, 960, 1051, 'Tell me if you would like to leave the vehicle.'],
          [133, 1183, 455, 1223, 'Customer support'], [134, 1242, 1215, 1280, 'For issues the other services cannot resolve, say “Customer support”.'], SPEAK],
 'sg14': [VS, [85, 232, 720, 306, 'Leaving the vehicle'], [84, 326, 750, 366, 'I can help you arrange your next journey.'],
          [138, 552, 870, 828, 'Would you like me to request another ride?', 'l', 76, 1], [218, 1186, 415, 1238, 'Yes', 'c'], [605, 1186, 822, 1238, 'No', 'c'],
          [98, 1472, 980, 1511, 'Voice assistant ready. Say yes or no, or select an option.']],
 'sg15': [VS, [85, 232, 880, 306, 'Requesting another ride'], [84, 326, 290, 359, 'Please wait.'], [600, 878, 1690, 950, 'Finding another ride for you', 'c'],
          [600, 995, 1690, 1043, 'The vehicle will remain stopped while we wait.', 'c'], SPEAK],
 'sg16': [VS, [85, 232, 860, 305, 'Exit only when it is safe'], [82, 326, 1430, 366, 'The vehicle is stopped in the road. Check the surroundings before opening a door.'],
          [124, 440, 430, 480, 'Surround view']] + CHIPS + [[124, 1288, 430, 1327, 'Drag to look around'], [2005, 1290, 2110, 1322, 'Reset', 'c'], SPEAK],
 'sg17': [[84, 232, 905, 306, 'Calling 119 automatically'], [84, 326, 695, 366, 'No safety confirmation was received.'], [600, 791, 1690, 871, 'Calling 119', 'c'],
          [800, 907, 1490, 967, 'Connecting...', 'c'], [960, 1056, 1330, 1086, 'Automatic call', 'c'],
          [500, 1163, 1790, 1211, 'No confirmation of safety was received within 120 seconds.', 'c']] + STOP,
 'sg18': [[1850, 91, 2146, 134, 'Surround camera', 'r'], [93, 192, 930, 234, 'Surround cameras · drag to explore all four views'],
          [180, 1470, 280, 1506, 'Back'], [390, 1471, 720, 1511, 'Drag to look around'], [1936, 1472, 2040, 1506, 'Reset', 'c']],
}
S['sg19'] = S['sg18']
for k in ('sg02', 'sg20', 'sg03'):  # 자동 119 취소 후: 아래 띠만 바뀐 이미지 (sg02c 등)
    S[k + 'c'] = [r for r in S[k] if r[1] < 1240] + CXL
IMG = {k: k for k in S}
out = {}
cache = {}
def img(sid):
    if sid not in cache:
        cache[sid] = Image.open(os.path.join(ROOT, 'screens', sid + '.jpg')).convert('RGB')
    return cache[sid]
def lum(p): return 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2]
for sid, rows in S.items():
    im = img(sid)
    L = []
    for r in rows:
        x0, y0, x1, y1, key = r[:5]
        al = r[5] if len(r) > 5 else 'l'
        size = r[6] if len(r) > 6 else None
        ml = 1 if len(r) > 7 and r[7] else 0
        if key not in T:
            raise SystemExit('번역 없음: ' + key)
        crop = im.crop((x0, y0, x1, y1))
        px = list(crop.getdata()) if not hasattr(crop, 'get_flattened_data') else list(crop.get_flattened_data())
        border = [im.getpixel((max(0, x0 - 4), (y0 + y1) // 2)), im.getpixel((min(2289, x1 + 4), (y0 + y1) // 2))]
        bgL = sum(lum(p) for p in border) / 2
        srt = sorted(px, key=lum)
        ink = srt[:max(1, len(srt) // 40)] if bgL > 128 else srt[-max(1, len(srt) // 40):]
        col = '#%02x%02x%02x' % tuple(sum(p[i] for p in ink) // len(ink) for i in range(3))
        dens = sum(1 for p in px if abs(lum(p) - bgL) > 90) / len(px)
        h = y1 - y0
        if not size:
            size = round((h - 8) * 0.9)
        wt = 800 if size >= 70 else 700 if dens > 0.2 or size >= 50 else 600 if dens > 0.13 else 400
        if key in ('Stop speaking',):
            col = '#142020'
        if key in ('Yes', 'No', "I'm okay, cancel", 'Continue', 'End call', 'Stop speaking', 'Tap to speak'):
            wt = 600 if key not in ('Stop speaking', 'Tap to speak') else 700
        L.append([x0, y0, x1, y1, key, al, size, wt, col, ml])
    out[sid] = L
js = '/* tools/build_i18n.py 로 만든 파일이에요. 직접 고치지 말고 그 스크립트를 고쳐 주세요. */\n'
js += 'window.SG_I18N=' + json.dumps({'tr': {k: {'ko': v[0], 'zh': v[1]} for k, v in T.items()}, 'screens': out}, ensure_ascii=False, separators=(',', ':')) + ';\n'
open(os.path.join(ROOT, 'i18n.js'), 'w', encoding='utf-8').write(js)
print('ok', sum(len(v) for v in out.values()), 'boxes', len(js) // 1024, 'KB')
