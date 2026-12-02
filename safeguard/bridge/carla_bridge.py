#!/usr/bin/env python3
"""
Safe Guard HMI — CARLA 브리지
================================
CARLA 시뮬레이터와 브라우저 실험 콘솔(hmi.eunchae13.me)을 이어 줍니다.

  CARLA  <->  이 스크립트 (ws://localhost:8770)  <->  PC 콘솔  <->  아이패드

하는 일
- 자차(ego)에 충돌 센서를 붙여 충돌이 나면 콘솔에 알립니다 → 콘솔이 아이패드에 sg02 를 띄웁니다
- 0.5초마다 자차 속도·시뮬레이터 시간·프레임을 보냅니다
- 콘솔 명령을 받습니다
    rear_end      자차 뒤에 차를 소환해 살짝 들이받게 합니다 (후방 추돌 연출)
    hold          자차를 세웁니다 (오토파일럿 끔 + 브레이크)
    resume        자차 오토파일럿을 다시 켭니다
    record_start  CARLA 녹화 시작 (블록 시작 때 콘솔이 자동으로 보냄)
    record_stop   CARLA 녹화 종료
    mark          표시만 남깁니다 (시뮬레이터 시간과 함께 CSV 기록)
- 모든 이벤트를 시뮬레이터 시간과 함께 bridge_log_YYYYMMDD.csv 로 남깁니다
- 다른 스크립트(시나리오 러너 등)도 같은 주소로 접속해
  {"t":"event","name":"deadlock_start"} 처럼 보내면 콘솔 로그에 같이 찍힙니다

실행
  pip install websockets          (CARLA 쪽은 시뮬레이터 버전에 맞는 carla 패키지)
  python carla_bridge.py                       # localhost:2000 CARLA, role_name=hero 자차
  python carla_bridge.py --role ego_vehicle    # 자차 role_name 이 다를 때
  python carla_bridge.py --mock                # CARLA 없이 연결 테스트
"""
import argparse, asyncio, csv, json, math, os, threading, time
from datetime import datetime

try:
    import websockets
except ImportError:
    raise SystemExit("websockets 패키지가 필요해요:  pip install websockets")

ap = argparse.ArgumentParser(description="Safe Guard HMI CARLA bridge")
ap.add_argument("--host", default="localhost", help="CARLA 서버 주소")
ap.add_argument("--port", type=int, default=2000, help="CARLA 서버 포트")
ap.add_argument("--tm-port", type=int, default=8000, help="Traffic Manager 포트")
ap.add_argument("--role", default="hero", help="자차 role_name (없으면 첫 번째 차량)")
ap.add_argument("--ws-port", type=int, default=8770, help="콘솔이 접속할 포트")
ap.add_argument("--no-control", action="store_true", help="hold/resume 으로 자차를 직접 조종하지 않기 (시나리오 러너가 조종할 때)")
ap.add_argument("--stop-on-collision", action="store_true", help="충돌하면 자차를 바로 세우기")
ap.add_argument("--rec-dir", default="", help="CARLA 녹화 파일을 둘 폴더(서버 기준 절대경로). 비우면 CARLA 기본 위치")
ap.add_argument("--mock", action="store_true", help="CARLA 없이 가짜 데이터로 테스트")
args = ap.parse_args()

CLIENTS = set()
LOOP = None
QUEUE = None
LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"bridge_log_{datetime.now():%Y%m%d}.csv")


def log_csv(row):
    new = not os.path.exists(LOG_PATH)
    with open(LOG_PATH, "a", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["wall_time", "kind", "name", "detail", "sim_time", "frame"])
        w.writerow([datetime.now().isoformat(timespec="milliseconds"), row.get("t"), row.get("name", row.get("cmd", "")),
                    json.dumps({k: v for k, v in row.items() if k not in ("t", "name", "sim_time", "frame")}, ensure_ascii=False),
                    row.get("sim_time", ""), row.get("frame", "")])


def emit(msg, log=True):
    """CARLA 쓰레드 어디서든 호출해도 되는 송신"""
    if log and msg.get("t") != "state":
        log_csv(msg)
    if LOOP and QUEUE:
        LOOP.call_soon_threadsafe(QUEUE.put_nowait, msg)


# ---------------------------------------------------------------- CARLA 쪽
class Sim:
    def __init__(self):
        self.ego = None
        self.sensor = None
        self.last_col = 0.0
        self.recording = None
        self.spawned = []

    def now(self):
        return {"sim_time": None, "frame": None}

    def start(self):
        pass

    def command(self, m):
        pass


class CarlaSim(Sim):
    def __init__(self):
        super().__init__()
        import carla  # noqa: 시뮬레이터 PC 에만 있으면 됩니다
        self.carla = carla
        self.client = carla.Client(args.host, args.port)
        self.client.set_timeout(10.0)
        self.world = self.client.get_world()
        self.snap = None

    def now(self):
        s = self.snap or self.world.get_snapshot()
        return {"sim_time": round(s.timestamp.elapsed_seconds, 3), "frame": s.frame}

    def find_ego(self):
        vs = self.world.get_actors().filter("vehicle.*")
        for v in vs:
            if v.attributes.get("role_name") == args.role:
                return v
        # --role 을 따로 준 경우(예: rear_end_ego)엔 그 차가 생길 때까지 기다려요.
        # 아무 차에나 붙으면 시나리오의 주변 차량 충돌이 sg02 로 잘못 넘어가요.
        if args.role != "hero":
            return None
        return vs[0] if len(vs) else None

    def attach(self):
        self.ego = self.find_ego()
        if not self.ego:
            return False
        bp = self.world.get_blueprint_library().find("sensor.other.collision")
        self.sensor = self.world.spawn_actor(bp, self.carla.Transform(), attach_to=self.ego)
        self.sensor.listen(self.on_collision)
        emit({"t": "event", "name": "ego_found", "ego": self.ego.type_id, "id": self.ego.id, **self.now()})
        return True

    def on_collision(self, ev):
        t = time.time()
        if t - self.last_col < 2.0:  # 한 번 부딪힐 때 센서가 여러 번 울리므로 2초 묶음
            return
        self.last_col = t
        imp = ev.normal_impulse
        emit({"t": "event", "name": "collision", "other": ev.other_actor.type_id if ev.other_actor else "",
              "intensity": round(math.sqrt(imp.x ** 2 + imp.y ** 2 + imp.z ** 2), 1),
              "sim_time": round(ev.timestamp, 3), "frame": ev.frame})
        if args.stop_on_collision:
            self.hold()

    def loop(self):
        while True:
            try:
                if not self.ego or not self.ego.is_alive:
                    if self.sensor:
                        try:
                            self.sensor.destroy()
                        except Exception:
                            pass
                    if not self.attach():
                        emit({"t": "state", "ego": False}, log=False)
                        time.sleep(2)
                        continue
                self.snap = self.world.get_snapshot()
                v = self.ego.get_velocity()
                tr = self.ego.get_transform()
                emit({"t": "state", "ego": True, "speed_kmh": round(3.6 * math.sqrt(v.x ** 2 + v.y ** 2 + v.z ** 2), 1),
                      "x": round(tr.location.x, 1), "y": round(tr.location.y, 1), "recording": self.recording, **self.now()}, log=False)
            except Exception as e:  # 서버 재시작·맵 변경 등
                emit({"t": "event", "name": "carla_error", "detail": str(e)[:200]})
                self.ego = None
                time.sleep(2)
                try:
                    self.world = self.client.get_world()
                except Exception:
                    pass
            time.sleep(0.5)

    def start(self):
        threading.Thread(target=self.loop, daemon=True).start()

    def hold(self):
        if args.no_control or not self.ego:
            return
        try:
            self.ego.set_autopilot(False, args.tm_port)
        except Exception:
            pass
        self.ego.apply_control(self.carla.VehicleControl(throttle=0.0, brake=1.0, hand_brake=True))

    def resume(self):
        if args.no_control or not self.ego:
            return
        self.ego.apply_control(self.carla.VehicleControl(throttle=0.0, brake=0.0, hand_brake=False))
        self.ego.set_autopilot(True, args.tm_port)

    def rear_end(self):
        if args.no_control:  # 시나리오 스크립트가 추돌을 직접 만들 때는 콘솔 버튼을 무시
            return "시나리오 스크립트가 추돌을 만들어요 (--no-control 실행 중)"
        if not self.ego:
            return "자차를 못 찾았어요"
        c = self.carla
        tr = self.ego.get_transform()
        fwd = tr.get_forward_vector()
        loc = tr.location - fwd * 9.0 + c.Location(z=0.4)
        bps = self.world.get_blueprint_library().filter("vehicle.*model3*") or self.world.get_blueprint_library().filter("vehicle.*")
        other = self.world.try_spawn_actor(bps[0], c.Transform(loc, tr.rotation))
        if not other:
            return "뒤쪽에 차를 둘 자리가 없어요"
        self.spawned.append(other)
        ev = self.ego.get_velocity()
        other.set_target_velocity(c.Vector3D(ev.x + fwd.x * 6.0, ev.y + fwd.y * 6.0, 0))

        def cleanup():
            time.sleep(20)
            try:
                other.destroy()
            except Exception:
                pass
        threading.Thread(target=cleanup, daemon=True).start()
        return None

    def command(self, m):
        cmd = m.get("cmd")
        if cmd == "hold":
            self.hold()
        elif cmd == "resume":
            self.resume()
        elif cmd == "rear_end":
            err = self.rear_end()
            if err:
                emit({"t": "event", "name": "rear_end_failed", "detail": err, **self.now()})
        elif cmd == "record_start":
            name = "".join(ch for ch in m.get("name", "block") if ch.isalnum() or ch in "_-") or "block"
            fn = os.path.join(args.rec_dir, name + ".log") if args.rec_dir else name + ".log"
            if self.recording:
                self.client.stop_recorder()
            info = self.client.start_recorder(fn, True)
            self.recording = fn
            emit({"t": "recorder", "state": "on", "file": fn, "bk": m.get("bk"), "info": str(info)[:200], **self.now()})
        elif cmd == "record_stop":
            if self.recording:
                self.client.stop_recorder()
                emit({"t": "recorder", "state": "off", "file": self.recording, "bk": m.get("bk"), **self.now()})
                self.recording = None


class MockSim(Sim):
    """CARLA 없이 연결만 시험할 때. 시속 40km 로 달리다가 rear_end 를 받으면 1.5초 뒤 충돌"""
    def __init__(self):
        super().__init__()
        self.t0 = time.time()
        self.speed = 40.0
        self.frame = 0

    def now(self):
        return {"sim_time": round(time.time() - self.t0, 3), "frame": self.frame}

    def loop(self):
        emit({"t": "event", "name": "ego_found", "ego": "vehicle.mock", "id": 0, **self.now()})
        while True:
            self.frame += 10
            emit({"t": "state", "ego": True, "speed_kmh": round(self.speed, 1), "x": 0, "y": 0, "recording": self.recording, **self.now()}, log=False)
            time.sleep(0.5)

    def start(self):
        threading.Thread(target=self.loop, daemon=True).start()

    def command(self, m):
        cmd = m.get("cmd")
        if cmd == "rear_end":
            def hit():
                time.sleep(1.5)
                emit({"t": "event", "name": "collision", "other": "vehicle.mock.model3", "intensity": 812.4, **self.now()})
                if args.stop_on_collision:
                    self.speed = 0.0
            threading.Thread(target=hit, daemon=True).start()
        elif cmd == "hold":
            self.speed = 0.0
        elif cmd == "resume":
            self.speed = 40.0
        elif cmd == "record_start":
            self.recording = m.get("name", "block") + ".log"
            emit({"t": "recorder", "state": "on", "file": self.recording, "bk": m.get("bk"), **self.now()})
        elif cmd == "record_stop" and self.recording:
            emit({"t": "recorder", "state": "off", "file": self.recording, "bk": m.get("bk"), **self.now()})
            self.recording = None


# ---------------------------------------------------------------- WebSocket 쪽
SIM = None


async def handler(ws, path=None):
    CLIENTS.add(ws)
    print(f"[연결] {ws.remote_address}  (접속 {len(CLIENTS)}개)")
    try:
        await ws.send(json.dumps({"t": "hello", "mock": args.mock, "role": args.role}))
        async for raw in ws:
            try:
                m = json.loads(raw)
            except Exception:
                continue
            if m.get("cmd"):
                print(f"[명령] {m.get('cmd')} {m.get('name', '') or m.get('label', '')}")
                log_csv({"t": "cmd", **m, **SIM.now()})
                await asyncio.get_running_loop().run_in_executor(None, SIM.command, m)
            elif m.get("t") == "event":  # 다른 스크립트가 보낸 사용자 이벤트를 모두에게 전달
                m = {**m, **{k: v for k, v in SIM.now().items() if m.get(k) is None}}
                log_csv(m)
                await QUEUE.put(m)
    except websockets.ConnectionClosed:
        pass
    finally:
        CLIENTS.discard(ws)
        print(f"[끊김] 남은 접속 {len(CLIENTS)}개")


async def pump():
    while True:
        msg = await QUEUE.get()
        if msg.get("t") == "event":
            print(f"[이벤트] {msg.get('name')} {msg.get('other', '')} sim={msg.get('sim_time')}")
        data = json.dumps(msg, ensure_ascii=False)
        for c in list(CLIENTS):
            try:
                await c.send(data)
            except Exception:
                CLIENTS.discard(c)


async def main():
    global LOOP, QUEUE, SIM
    LOOP = asyncio.get_running_loop()
    QUEUE = asyncio.Queue()
    SIM = MockSim() if args.mock else CarlaSim()
    SIM.start()
    async with websockets.serve(handler, "localhost", args.ws_port):
        print(f"Safe Guard HMI CARLA 브리지 · ws://localhost:{args.ws_port}  ({'MOCK' if args.mock else f'CARLA {args.host}:{args.port}, role={args.role}'})")
        print(f"로그: {LOG_PATH}")
        print("콘솔(hmi.eunchae13.me)에서 'CARLA 연결'을 누르세요.  끝내려면 Ctrl+C")
        await pump()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n종료")
