#!/usr/bin/env bash
# 로컬 PC에서 실행: Pi가 run_real_sensors.sh 로 토픽·TF를보낸 뒤, 같은 ROS_DOMAIN_ID에서 실행.
set -eo pipefail
set +u
source /opt/ros/humble/setup.bash
# 아래 WS는 PC에서 이 레포를 colcon build 한 install 경로로 바꿀 것
source "${PC_CARTO_WS:-$HOME/pumker_craete_ws}/install/setup.bash"
set -u

exec ros2 launch pc_cartographer_bringup pc_cartographer.launch.py "$@"
