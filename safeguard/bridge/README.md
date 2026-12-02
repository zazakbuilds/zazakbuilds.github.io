# CARLA 브리지

CARLA 시뮬레이터, PC 실험 콘솔(hmi.eunchae13.me), 참가자 아이패드(hmi.eunchae13.me/tablet.html)를 한 흐름으로 묶어요.

```
CARLA 서버 ── carla_bridge.py (ws://localhost:8770) ── PC 콘솔(Chrome) ── PeerJS ── 아이패드
```

## 준비 (시뮬레이터 PC, 한 번만)

```bash
pip install websockets
# carla 파이썬 패키지는 CARLA 서버 버전과 같은 것 (예: pip install carla==0.9.15)
```

콘솔은 **CARLA 를 돌리는 그 PC 의 Chrome** 에서 여세요. 브리지가 `localhost` 에서만 열리기 때문이에요.

## 실험 순서

1. CARLA 서버와 평소 쓰는 시나리오(자차 스폰)를 켜요.
2. 브리지를 켜요.
   ```bash
   python bridge/carla_bridge.py                    # 자차 role_name 이 hero 일 때
   python bridge/carla_bridge.py --role ego_vehicle # role_name 이 다를 때
   python bridge/carla_bridge.py --stop-on-collision   # 충돌하면 자차를 바로 세우기
   python bridge/carla_bridge.py --no-control          # 시나리오 러너가 자차를 조종할 때 (정지/재개 명령 무시)
   python bridge/carla_bridge.py --rec-dir C:/carla_rec # 녹화 파일 위치 (CARLA 서버 기준 절대경로)
   ```
3. 콘솔 오른쪽 위 **CARLA 연결** → 초록색이면 연결된 거예요. Chrome 이 "로컬 네트워크 접근" 허용을 물으면 허용하세요.
4. 콘솔 오른쪽 위 **태블릿 연결** → 아이패드에서 `hmi.eunchae13.me/tablet.html` 열고 6자리 코드 입력.
5. 세션을 시작하고 **블록 시작**을 누르면 CARLA 녹화가 자동으로 시작돼요. 녹화 파일 이름은 블록의 "시뮬레이터 로그" 칸에 자동으로 들어가요.

## 자동으로 이어지는 것

| 일어난 일 | 결과 |
|---|---|
| CARLA 에서 자차 충돌 (센서 감지) | 아이패드에 sg02(카운트다운) 자동 표시 · 콘솔 기록에 시뮬레이터 시간 |
| 콘솔 **후방 추돌 만들기** | 자차 9m 뒤에 차를 소환해 들이받게 함 → 위와 같이 진행 |
| 아이패드 sg04 에서 참가자가 **Yes**(주행 재개) | CARLA 자차 오토파일럿 재개 |
| 아이패드 sg04 에서 **No** | 자차 정지 유지 |
| 콘솔 **블록 시작 / 종료** | CARLA `start_recorder` / `stop_recorder` |
| 콘솔 마커(멀미·기술 문제 등) | 브리지 CSV 에 시뮬레이터 시간과 함께 기록 |

"충돌 나면 아이패드에 sg02 자동 표시" 체크를 끄면 충돌은 기록만 하고 화면은 연구자가 직접 넘겨요.

## 기록

- 콘솔 **기록 → 터치·전환 로그 CSV**: 참가자 터치, 화면 전환, CARLA 이벤트가 한 표에 시간순으로 있고 `carla_sim_time`, `carla_frame` 열로 CARLA 녹화와 맞출 수 있어요.
- 브리지 폴더의 `bridge_log_YYYYMMDD.csv`: 브리지가 받은 명령과 CARLA 이벤트 (시뮬레이터 시간 포함).

## safeguard-carla 후방 추돌 시나리오와 같이 쓰기

[safeguard-carla](https://github.com/choimail2017/safeguard-carla) 의 `rear_end_scenario.py` 는 CARLA 와 6DOF 만 다루고 콘솔에는 아무것도 안 보내요.
브리지를 옆에 같이 켜 두면 브리지가 그 시나리오의 자차(`role_name = rear_end_ego`)에 충돌 센서를 붙여서, 뒤차가 들이받는 순간 아이패드에 sg02 가 떠요. 시나리오 코드는 고칠 필요 없어요.

1. CARLA 서버 켜기
2. safeguard-carla 폴더에서 `RUN_REAR_END.bat` (시나리오 시작 → 자차 생성)
3. 이 폴더의 `RUN_WITH_REAR_END.bat` 더블클릭 (= `python carla_bridge.py --role rear_end_ego --no-control`)
   - 시나리오보다 먼저 켜도 돼요. 자차가 생길 때까지 기다렸다가 붙어요.
4. 콘솔 **CARLA 연결** → "충돌 나면 아이패드에 sg02 자동 표시" 체크

주의: 이 모드에선 차 조종을 시나리오가 하므로 콘솔의 **후방 추돌 만들기 / 차 세우기 / 자율주행 재개** 버튼과 아이패드 sg04 의 "주행 재개"는 CARLA 에 아무 영향이 없어요.

## 내 시나리오 스크립트에서 이벤트 보내기

시나리오 러너(예: 교차로 교착, 회전교차로 상태 머신)에서 상태가 바뀔 때 알려 주면 콘솔 로그에 같이 찍혀요.

```python
import json, websocket   # pip install websocket-client
ws = websocket.create_connection("ws://localhost:8770")
ws.send(json.dumps({"t": "event", "name": "intersection_deadlock_start"}))
```

## CARLA 없이 시험

```bash
python bridge/carla_bridge.py --mock --stop-on-collision
```
가짜 차가 시속 40km 로 달리고, 콘솔에서 **후방 추돌 만들기**를 누르면 1.5초 뒤 충돌이 나요.
