@echo off
rem safeguard-carla 의 rear_end_scenario.py 와 같이 쓰는 브리지
rem  - 자차 role_name = rear_end_ego 에만 충돌 센서를 붙여요 (주변 차 충돌은 무시)
rem  - 차 조종과 추돌은 시나리오 스크립트가 하므로 콘솔의 정지/재개/후방 추돌 버튼은 무시해요
cd /d "%~dp0"
python carla_bridge.py --role rear_end_ego --no-control %*
pause
