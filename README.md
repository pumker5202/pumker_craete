# pumker_craete — 라즈베리(센서) + 로컬 PC(Cartographer) 분리 실행

이 레포는 **라즈베리파이에서는 센서·TF·토픽만** 올리고, **무거운 Cartographer SLAM 계산은 로컬 PC**에서 돌리기 위한 **PC 전용 패키지**와 설명을 담습니다.

원격 저장소: [https://github.com/pumker5202/pumker_craete](https://github.com/pumker5202/pumker_craete)

---

## 역할 분담

| 머신 | 실행 | 하는 일 |
|------|------|-----------|
| **라즈베리 Pi** | `~/Desktop/run_real_sensors.sh` (Pi의 `real_robot_driver` + `slampibot_slam_bridge` 설치) | `/scan`, `/tf_static`, (설정에 따라) `/odom`, `/imu`, `/cmd_vel` 등 **센서 발행** |
| **로컬 PC** | 이 레포의 `pc_cartographer_bringup` | `cartographer_node` + occupancy grid → **`/map`**, **`map`/`odom` TF** 등 SLAM |

Pi에서 **`run_real_slam.sh`** 를 켜면 Pi 위에서 Cartographer까지 돌아갑니다. **PC로만 계산을 옮길 때는 Pi에서는 `run_real_sensors.sh`만** 실행하세요.

---

## PC 요구사항

- Ubuntu 22.04 + **ROS 2 Humble**
- `sudo apt install ros-humble-cartographer-ros`
- Pi와 같은 LAN, DDS 방화벽 허용

---

## PC: 클론 후 빌드

```bash
git clone https://github.com/pumker5202/pumker_craete.git
cd pumker_craete
mkdir -p ~/pumker_craete_ws/src
ln -sf "$(pwd)/pc_cartographer_bringup" ~/pumker_craete_ws/src/pc_cartographer_bringup
cd ~/pumker_craete_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pc_cartographer_bringup
source install/setup.bash
```

---

## ROS_DOMAIN_ID (필수)

Pi·PC **같은 값** (예: 둘 다 `0` 또는 둘 다 `42`).

```bash
export ROS_DOMAIN_ID=0
```

---

## 실행 순서

### 1) Pi (먼저)

```bash
source /opt/ros/humble/setup.bash
source ~/robot_ws/install/setup.bash
source ~/Desktop/slampibot_slam_bridge/install/setup.bash
~/Desktop/run_real_sensors.sh
```

### 2) PC (그 다음)

```bash
export ROS_DOMAIN_ID=0
source /opt/ros/humble/setup.bash
source ~/pumker_craete_ws/install/setup.bash
ros2 launch pc_cartographer_bringup pc_cartographer.launch.py
```

또는 `scripts/run_pc_cartographer.sh` 사용 시 `PC_CARTO_WS` 로 install 경로 지정.

---

## Lua (`pc_cartographer_bringup/config/robot_cartographer.lua`)

- `use_odometry = true` 이면 **`/odom` 필요** (Pi `hw_topics` 휠 오돔 켜기).
- 라이다만 쓰려면 Lua와 Pi 설정을 **함께** 라이다 전용으로 바꿀 것.

---

## RViz / TF

- Fixed frame: `map`
- PC에서 **같은 링크에 URDF 정적 TF를 또 쏘지 말 것** (Pi 정적 TF와 중복 시 튐).

---

## Pi는 이 레포를 안 써도 됨

Pi는 기존 `robot_ws` + `run_real_sensors.sh` 만 유지. **PC만 이 GitHub를 클론.**

---

## 푸시 방법 (`git push`가 멈춘 것처럼 보일 때)

HTTPS 원격(`https://github.com/...`)은 **처음 push 시 사용자 인증**이 필요합니다.  
입력 프롬프트가 잘 안 보이면 **아무 반응 없이 대기**한 뒤 `^C`로 끊긴 것처럼 보일 수 있습니다.

### 방법 A — Personal Access Token (PAT, 권장)

1. GitHub 웹 → **Settings → Developer settings → Personal access tokens** 에서 토큰 생성 (repo 권한).
2. 터미널에서:

```bash
cd ~/Desktop/pumker_craete
git push https://pumker5202@github.com/pumker5202/pumker_craete.git main
```

- **Username:** `pumker5202`
- **Password:** 비밀번호가 아니라 **방금 만든 PAT 문자열**을 붙여 넣기 (입력 시 화면에 안 보이는 것이 정상).

한 번 성공하면 캐시 설정(선택):

```bash
git config --global credential.helper store
```

### 방법 B — SSH 원격으로 바꾸기

PC에 SSH 공개키를 GitHub 계정에 등록한 뒤:

```bash
cd ~/Desktop/pumker_craete
git remote set-url origin git@github.com:pumker5202/pumker_craete.git
git push origin main
```

### 이미 커밋만 하면 될 때

```bash
cd ~/Desktop/pumker_craete
git status    # ahead 1 이면 이미 커밋됨 → 바로 git push
git push origin main
```

`pumker5202` 저장소에 **쓰기 권한**이 있는 계정으로 push 해야 합니다.

---

## 레포 구조

- `pc_cartographer_bringup/` — ament_python 패키지 (launch + lua)
- `scripts/run_pc_cartographer.sh` — PC 실행 보조
