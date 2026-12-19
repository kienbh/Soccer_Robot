# Pick your parts

The robot is a **platform**: the mechanics, the protocol and the Python library stay the same,
and you choose the controller, the motor driver and the brain that fit your budget, your parts
drawer and your course. Everything below runs the same firmware and the same `soccerbot` code.

## Three ready-made recipes

| | 🟢 Starter | 🟡 Maker | 🔴 Competition |
|---|---|---|---|
| Controller | Arduino Uno / Nano or STM32 Blue Pill | ESP32 DevKitC | STM32 on the VJU-BCSE control shield |
| Motor drivers | 3 × L298N module | 3 × TB6612FNG module | 6 × A4950 on the shield |
| Brain | Raspberry Pi / Jetson, or a laptop | Raspberry Pi 4/5 | Raspberry Pi 5 or Jetson Orin Nano |
| Sensors | – | camera | camera + 4 × SRF05 ultrasonic |
| Wiring | jumper wires | jumper wires / perfboard | one PCB, plug-in connectors |
| Firmware env | `pio run -e uno` / `-e bluepill` | `pio run -e esp32` | `pio run -e stm32_shield` |
| Good for | first robot, classes, workshops | wireless roadmap, more PWM pins | RoboCup-style matches |

Mix freely: a Mega with TB6612 drivers, an ESP32 with a Jetson, a laptop driving the shield over USB.

## Microcontroller

| Board | Profile | Logic | PWM pins | Ultrasonic | Notes |
|---|---|---|---|---|---|
| Arduino Uno / Nano | `uno_l298n.h` | 5 V | 6 | – (pins run out) | cheapest; the classic teaching board |
| Arduino Mega 2560 | `mega_l298n.h` | 5 V | 15 | 4 | plenty of pins, same code as Uno |
| ESP32 DevKitC | `esp32_tb6612.h` | 3.3 V | any | – (add in profile) | Wi-Fi / BLE on the roadmap; 3.3 V talks to a Pi directly |
| STM32F103 Blue Pill + modules | `bluepill_l298n.h` | 3.3 V | many timers | – | cheap, Pi UART connects directly |
| STM32F103 on the control shield | `bluepill_shield.h` | 3.3 V | many timers | 4 | the team's PCB |

Use a 5 V board with a Raspberry Pi **only over USB**, or put a level shifter on the UART:
the Pi's GPIO pins are 3.3 V and are not 5 V tolerant.

New board? Copy the closest file in [`firmware/include/boards/`](../firmware/include/boards/),
change the pin numbers, add an env in `platformio.ini`. That is the whole port.

## Motor driver

Each module drives two motors; the robot needs **five** motor channels (4 wheels + dribbler), and the
sixth channel can fire a small kicker solenoid – so three dual modules cover everything.
The 3S battery is **12.6 V when full**, so the driver must accept more than that.

| Driver | Max motor V | Current / ch. | Firmware mode | Verdict |
|---|---|---|---|---|
| L298N module | 46 V | 2 A | `InInEn` | cheap and tough, but loses ~2 V as heat; fine for learning |
| TB6612FNG | 15 V | 1.2 A (3.2 A peak) | `InInEn` (+ STBY high) | efficient and small; **recommended** for JGA25 motors |
| A4950 | 40 V | 3.5 A | `DirPwmInvert` | on the VJU-BCSE control shield |
| DRV8871 | 45 V | 3.6 A | `DirPwmInvert` | one motor per board, very robust |
| BTS7960 (IBT-2) | 27 V | 40 A | `PwmPwm` | overkill for JGA25; for bigger motors |
| DRV8833 | **10.8 V** | 1.5 A | `PwmPwm` | ⚠️ too low for 3S – only with a 2S battery |
| L9110S | 12 V | 0.8 A | `PwmPwm` | ⚠️ at its limit on a full 3S pack |

Check your motor's **stall current** against the driver's rating: a motor stuck against a wall
draws it continuously.

## Brain (high-level computer)

| | Laptop / PC | Raspberry Pi 4 / 5 | Jetson Orin Nano |
|---|---|---|---|
| Rides on the robot | no (USB tether or Wi-Fi bridge) | yes | yes (heavier, needs more power) |
| Colour ball tracking | ✅ | ✅ real time at 320×240 | ✅ |
| Neural detectors (YOLO) | ✅ | slow (unless a Hailo / Coral accelerator) | ✅ real-time with TensorRT |
| Power | – | 5 V, 3 A (Pi 4) / 5 A (Pi 5) | dev kit 19 V input, 7–25 W modes |
| Start here | `pip install -e host` | [docs/raspberry-pi.md](raspberry-pi.md) | same as the Pi, with JetPack |

You can also run with **no brain at all**: a USB gamepad on a laptop is enough to drive the robot
with `python -m soccerbot.teleop --port COM5`.

## Drive base

| | Version 1 · Omni X (recommended) | Version 2 · Mecanum |
|---|---|---|
| CAD | `hardware/mechanical/omni/` | `hardware/mechanical/mecanum/` |
| Wheels | 4 × 58–60 mm omni | 4 × 60 mm mecanum |
| Firmware | default | `-D DRIVE_MECANUM` |
| Sim | `--model omni` | `--model mecanum` |

Differences are explained in [principles.md](principles.md#1-holonomic-drive-four-omni-wheels-in-an-x).
