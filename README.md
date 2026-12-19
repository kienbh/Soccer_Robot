<p align="center">
  <img src="media/banner.png" alt="Soccer Robot – an open, build-it-yourself platform for RoboCup-style soccer robots" width="100%">
</p>

<p align="center">
  <a href="https://kienbh.github.io/Soccer_Robot/"><img src="https://img.shields.io/badge/▶_Try_it-in_your_browser-f7ce20?style=for-the-badge" alt="Try it in your browser"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2ea44f?style=for-the-badge" alt="MIT License"></a>
  <a href="https://github.com/kienbh/Soccer_Robot/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/kienbh/Soccer_Robot/ci.yml?style=for-the-badge&label=CI" alt="CI"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README.vi.md">Tiếng Việt</a>
</p>

**Soccer Robot** is a small omni-wheel robot that drives in any direction, holds the ball with a
spinning roller and shoots it with a solenoid. Everything is open – **CAD, 3D-print and laser-cut
files, the control PCB, firmware for Arduino / ESP32 / STM32, a Python library for Raspberry Pi and
Jetson, a browser simulator and a physics model** – so a school, a club or a student can build one,
learn from it and take it further, all the way to an autonomous team.

Made at **Vietnam Japan University (VNU)** by the **VJU-BCSE team** (Bachelor of Computer Science and Engineering),
co-designed with **MeanLab**.

<p align="center">
  <img src="media/hero-3v3.gif" width="560" alt="3 vs 3 match in the simulator: passing, tackling and a goal"><br>
  <sub>3 vs 3 in the simulator · full videos in <a href="media/videos/">media/videos</a></sub>
</p>

## ✨ What's inside

| | |
|---|---|
| 🔩 **Mechanics** | 4-tier round chassis, 37 team-designed parts (Version 1 omni X, Version 2 mecanum) as STL + STEP, DXF for laser-cut plates · [hardware/mechanical](hardware/mechanical/) |
| ⚡ **Electronics** | wiring for driver modules **or** the team's STM32 control shield (6 motor drivers, kicker switch, power) · [hardware/electronics](hardware/electronics/) |
| 💾 **Firmware** | one code base for **Arduino Uno/Nano/Mega, ESP32, STM32**, omni or mecanum, with safety built in · [firmware](firmware/) |
| 📱 **Control app** | self-hosted web gamepad for phones, Bluetooth / USB gamepads, HTTP API · [docs/control-app](docs/control-app.md) |
| 🐍 **Python** | `soccerbot`: drive, teleop, ball vision, chase-and-kick behaviour · [host](host/) |
| 🎮 **Simulation** | three.js 3D viewer you can drive, URDF + PyBullet physics · [simulation](simulation/) |
| 🧾 **BOM & docs** | parts list, assembly, bring-up, principles, roadmap · [docs](docs/) |

## 📍 Status today

| | |
|---|---|
| ✅ **Gamepad driving** | the real robot drives very smoothly with a gamepad (Pi → MCU over UART) |
| ✅ **Kicking** | the solenoid kicker shoots well |
| 🟡 **Dribbler** | needs work: grip changes with the roller's rubber wrap and the floor, and when the robot runs into the ball its momentum pushes the ball away before the roller can catch it – see [why](docs/principles.md#2-dribbler-backspin-keeps-the-ball) |
| 🧪 **Phone web app with live camera** | a *proposal*: code and tests run in demo mode, not yet tried on the real robot |
| 🔜 **Autonomous play** | slowing down near the ball, capture and kicking are being studied with reinforcement learning in **Isaac Sim / MuJoCo** – see the [roadmap](docs/autonomy-roadmap.md#dribbling-and-reinforcement-learning) |

## 📸 The real robot

<p align="center">
  <img src="media/gallery-real.jpg" width="100%" alt="The robot: front, three-quarter, camera mast, inside with the control shield">
</p>

<p align="center">
  <img src="media/evolution.jpg" width="72%" alt="Three generations: V1 prototype, V2 printed shell, V3 with control shield and camera"><br>
  <sub>Three generations of the robot</sub>
</p>

## 🤖 Choose your version

There are **two robot versions, designed separately – 3D-printed parts and laser-cut plates alike.
Do not mix their parts.** Every file name starts with its version code.

| | Version 1 · Omni X ⭐ | Version 2 · Mecanum (Dec 2026) |
|---|---|---|
| Files | [`hardware/mechanical/omni/`](hardware/mechanical/omni/) · `OX-*` | [`hardware/mechanical/mecanum/`](hardware/mechanical/mecanum/) · `MC-*` |
| Wheels | 4 omni wheels at 45° | 4 mecanum wheels, car-style, plus eye displays |
| Status | **recommended: drives smoothest and most precisely, fully tested, matches the firmware, simulator and guides** | newer design, exported from its STEP assembly; mecanum wheels need a flat, hard floor |

👉 **Building your first robot? Take Version 1 · Omni X.**

## 🧩 Build it your way

<p align="center"><img src="media/option-a-vs-b.jpg" width="100%" alt="Option A: Arduino Uno and three L298N modules. Option B: the control shield PCB"></p>

**A · Driver modules – quick and simple.** One L298N drives two motors, so **three L298N run all
five motors and the kicker solenoid**. The Raspberry Pi or Jetson sends commands to an Arduino Uno
(or an STM32 Blue Pill) over UART, the Arduino drives the L298N inputs from its GPIO, and you drive
from a phone browser or a Bluetooth gamepad. Easy to source – but a nest of wires on a lithium
battery shorts and burns easily: fuse, thick power wires, polarity checks
([safety notes](hardware/electronics/README.md#a--driver-modules-quick-and-simple)).

**B · Control shield PCB – the better way.** One board with the STM32, six motor drivers, the kicker
switch and the Pi's power and header: plug in and go. **[Order an assembled board](https://github.com/kienbh/Soccer_Robot/issues/new?template=pcb-order.yml)**
from the team (or email [buihuykien1311@gmail.com](mailto:buihuykien1311@gmail.com) · Mr. Đức, MeanLab [meanlabvietnam@gmail.com](mailto:meanlabvietnam@gmail.com)),
or build your own from the [open schematic](hardware/electronics/control-shield/).

| | 🟢 Starter (A) | 🟡 Maker (A) | 🔴 Competition (B) |
|---|---|---|---|
| Controller | Arduino Uno / Nano or Blue Pill | ESP32 | STM32 control shield (PCB) |
| Motor drivers | 3 × L298N | 3 × TB6612FNG | 6 × A4950 on board |
| Brain | Raspberry Pi / Jetson or a laptop | Raspberry Pi 4/5 | Raspberry Pi 5 / Jetson Orin Nano |
| Flash | `pio run -e uno` / `-e bluepill` | `pio run -e esp32` | `pio run -e stm32_shield` |

Arduino Mega, other H-bridges (DRV8871, BTS7960…) and the Version 2 mecanum chassis are supported too –
see **[platform options](docs/platform-options.md)**, the **[wiring](hardware/electronics/)** and the **[bill of materials](bom/)**.

## 📱 Drive it from your phone (proposal)

<p align="center"><img src="media/web-controller.png" width="720" alt="Web controller: live camera, joysticks, kick, dribbler, stop"><br><sub>demo mode, synthetic camera feed</sub></p>

```bash
python -m soccerbot.webapp --port /dev/ttyUSB0 --camera 0   # on the robot's Pi / Jetson
# open http://<robot-ip>:8000 on any phone or laptop on the same Wi-Fi
```

*Proposed, demo-tested only – today the team drives with a gamepad.* **Live camera in the middle** with the ball highlighted, touch joysticks, keyboard and any USB or
Bluetooth gamepad, battery on screen; the robot stops by itself if the phone disconnects. Bluetooth gamepad on the Pi, HC-05 straight to the Arduino
and an HTTP API for your own app: **[control app](docs/control-app.md)**.

## 🏗 How it fits together

<p align="center"><img src="media/architecture.svg" width="860" alt="Architecture: brain, real-time controller, power stage"></p>

The microcontroller does the real-time work (PWM, wheel mixing, kicker timing) and stops the motors
by itself if the brain goes quiet for 300 ms. The brain only sends one line:

```python
from soccerbot import Robot
with Robot("/dev/ttyUSB0") as bot:
    bot.drive(vx=0.4, vy=0.0, w=0.2)   # forward while turning left
    bot.dribbler(1.0)
    bot.kick()
```

## 🚀 Quick start

**Try it now (no hardware):** open the **[3D simulator](https://kienbh.github.io/Soccer_Robot/)**, press *Drive*, use `W A S D` `Q E` and `Space`.

**On your PC:**

```bash
git clone https://github.com/kienbh/Soccer_Robot.git && cd Soccer_Robot
pip install pybullet && python simulation/pybullet/run_pybullet.py --model omni
```

**Build one:** [getting started](docs/getting-started.md) → [print & cut](hardware/mechanical/) → [assemble](docs/assembly.md) → [wire](hardware/electronics/) → [flash](docs/firmware.md) → [power up safely](docs/bring-up.md) → drive:

```bash
pip install -e "./host[gamepad]"
python -m soccerbot.teleop --port /dev/ttyUSB0
```

## 🗺 Roadmap: towards autonomous soccer

```mermaid
flowchart LR
  L0["✅ L0 Simulate"] --> L1["✅ L1 Teleop"] --> L2["🟡 L2 Chase the ball"] --> L3["L3 Localise"] --> L4["L4 Play alone"] --> L5["L5 Team play"] --> L6["L6 Learn (sim→real)"]
```

Level 2 is already in the repo: `python host/examples/chase_ball.py` finds an orange ball with the
camera, drives to it, catches it with the dribbler and kicks. Encoders, an IMU, goal detection,
Wi-Fi team play, ROS 2 and reinforcement learning are next –
**[see the roadmap and pick a task](docs/autonomy-roadmap.md)**.

## 📚 Documentation

[Getting started](docs/getting-started.md) ·
[Control app](docs/control-app.md) ·
[Platform options](docs/platform-options.md) ·
[How it works](docs/principles.md) ·
[Mechanical](hardware/mechanical/README.md) ·
[Assembly](docs/assembly.md) ·
[Electronics](hardware/electronics/README.md) ·
[Control shield](hardware/electronics/control-shield/README.md) ·
[BOM](bom/README.md) ·
[Firmware](docs/firmware.md) ·
[Protocol](docs/protocol.md) ·
[Raspberry Pi / Jetson](docs/raspberry-pi.md) ·
[Bring-up & safety](docs/bring-up.md) ·
[Simulation](simulation/README.md) ·
[Roadmap](docs/autonomy-roadmap.md)

```
Soccer_Robot/
├── hardware/mechanical/   omni/ (V1, recommended) · mecanum/ (V2) · archive/   STL · STEP · DXF
├── hardware/electronics/  wiring tables · control-shield/ (schematic)
├── firmware/              PlatformIO: Arduino · ESP32 · STM32
├── host/                  soccerbot Python library + examples
├── simulation/            web/ (three.js) · urdf/ · pybullet/ · assembly/
├── legacy/                2024 Raspberry Pi scripts
└── bom/  docs/  media/  tools/
```

## 🤝 Contribute

Built one? Ported it to a new board? Designed a better kicker? Open a
[build report](https://github.com/kienbh/Soccer_Robot/issues/new?template=build-report.yml) or a pull request –
see [CONTRIBUTING](CONTRIBUTING.md). ⭐ Star the repo if you'd like to see more open robotics from Vietnam.

## 📄 License

[MIT](LICENSE) for everything the team made: code, firmware, CAD, PCB, docs and media.
Vendor CAD and other third-party material are listed in [THIRD_PARTY.md](THIRD_PARTY.md).
If you use the platform in teaching or research, please [cite it](CITATION.cff).

<p align="center"><sub>VJU-BCSE · Vietnam Japan University · Vietnam National University, Hanoi</sub></p>
