# Electronics

<p align="center"><img src="../../media/option-a-vs-b.jpg" width="100%" alt="Option A: Arduino and three L298N modules; Option B: the control shield PCB"></p>

Two ways to wire the robot. Both run the same [firmware](../../firmware/), speak the same
[protocol](../../docs/protocol.md) and are driven by the same [Python library and web app](../../docs/control-app.md).

| | **A · Driver modules** | **B · Control shield PCB** (recommended) |
|---|---|---|
| Parts | Arduino Uno (or Blue Pill / ESP32) + 3 × L298N | one board: STM32 + 6 × A4950 + kicker switch + power |
| Cost, time | lowest, an afternoon | buy or order the PCB, then plug in |
| Wiring | ~40 jumper and power wires | plug-in connectors |
| Good for | learning, workshops, first prototype | competitions, robots that get handled a lot |
| Risk | loose wires, shorts, overheated modules | low, if the battery is handled correctly |

## A · Driver modules (quick and simple)

<p align="center"><img src="../../media/diagrams/option-a-wiring.svg" width="900" alt="Module wiring: Pi or Jetson to Arduino Uno over USB, Uno to three L298N, L298N to four wheel motors, dribbler and solenoid"></p>

One L298N drives two DC motors, so **three L298N modules give six channels: four wheels, the
dribbler and the kicker solenoid**. The Raspberry Pi or Jetson sends commands to the Arduino over
UART (a USB cable is the easiest UART); the Arduino turns them into GPIO and PWM signals for the
drivers; you drive from a phone, a laptop or a gamepad through the [control app](../../docs/control-app.md).

> [!WARNING]
> **Modules are easy, but a nest of wires shorts and burns easily.** Most robot fires start with
> a loose wire on a lithium battery.
> * Put a **10 A fuse** and a **switch** right at the battery. Use XT30/XT60 plugs, never bare twisted wires.
> * Use **thick wire (AWG 18–20)** from the battery to the L298N 12 V terminals; thin jumpers only for signals.
> * Check **polarity twice** before connecting the battery. A full 3S pack is 12.6 V, at the limit of the L298N's
>   on-board 5 V regulator: remove the module's 5V-EN jumper and feed its 5 V pin from the Arduino's 5 V instead.
> * Tighten every screw terminal, tin or ferrule the wire ends, tie the wires away from wheels and the belt.
> * Never let wires touch the L298N heatsinks; they get hot.
> * Disconnect the battery before touching any wiring. Charge Li-ion packs only with a balance charger, never unattended.
> * Join all grounds (battery −, every L298N, the Arduino and the computer), but run **5 V for the computer from its own buck converter**.

### Arduino Uno / Nano + 3 × L298N

Profile [`uno_l298n.h`](../../firmware/include/boards/uno_l298n.h) · `pio run -e uno -t upload`

| Function | IN1 | IN2 | EN (PWM) | Module |
|---|---|---|---|---|
| Wheel FL | D2 | D4 | D3 | L298N #1, A |
| Wheel FR | D7 | D8 | D5 | L298N #1, B |
| Wheel RL | D12 | D13 | D6 | L298N #2, A |
| Wheel RR | A0 | A1 | D9 | L298N #2, B |
| Dribbler | A2 | A3 | D10 | L298N #3, A |
| **Kicker solenoid** | **D11 → IN3** | IN4 → GND | ENB jumper **on** | L298N #3, B |
| Battery sense | A5 through 47 k / 4.7 k | | | |

Remove the ENA/ENB jumpers everywhere the EN pin takes PWM (#1, #2 and #3-A).

**The kicker on an L298N channel:** D11 pulses IN3 for 30–60 ms; the module's built-in diodes
catch the coil's spike. The channel is rated **2 A**, so choose a 12 V solenoid that draws **under 2 A**
(coil resistance above ~6 Ω) – or switch a bigger solenoid with a logic-level MOSFET (IRLZ44N) and a
flyback diode instead, on the same pin. The firmware limits the pulse and enforces a cooldown either way.

**Link to the Pi / Jetson:** a USB cable (port `/dev/ttyUSB0` or `/dev/ttyACM0`). To use the Uno's
pins 0/1 instead, unplug USB, connect Pi TX (pin 8) → Uno RX (D0) directly, and Uno TX (D1) → Pi RX (pin 10)
**through a divider (1 k + 2 k)**, because the Uno's 5 V would damage the Pi's 3.3 V input.

### Arduino Mega 2560 + 3 × L298N (+ 4 ultrasonic sensors)

Profile [`mega_l298n.h`](../../firmware/include/boards/mega_l298n.h) · `pio run -e mega -t upload`

| Function | IN1 | IN2 | EN (PWM) |
|---|---|---|---|
| Wheel FL / FR / RL / RR | 22 / 24 / 26 / 28 | 23 / 25 / 27 / 29 | 2 / 3 / 4 / 5 |
| Dribbler | 30 | 31 | 6 |
| Kicker (L298N #3 IN3 or MOSFET gate) | 7 | | |
| Battery sense | A0 | | |
| Sonar front / left / rear / right | TRIG 32 / 34 / 36 / 38 | ECHO 33 / 35 / 37 / 39 | |

### STM32 Blue Pill + 3 × L298N

Profile [`bluepill_l298n.h`](../../firmware/include/boards/bluepill_l298n.h) · `pio run -e bluepill -t upload` (ST-Link).
3.3 V logic: the L298N inputs accept it and the Pi's UART connects **directly**, no divider.

| Function | IN1 | IN2 | EN (PWM) | Module |
|---|---|---|---|---|
| Wheel FL | PB12 | PB13 | PA0 | L298N #1, A |
| Wheel FR | PB14 | PB15 | PA1 | L298N #1, B |
| Wheel RL | PA4 | PA5 | PA2 | L298N #2, A |
| Wheel RR | PB10 | PB11 | PA3 | L298N #2, B |
| Dribbler | PA6 | PA7 | PB0 | L298N #3, A |
| Kicker solenoid | PB5 → IN3 | IN4 → GND | ENB jumper on | L298N #3, B |
| Battery sense | PB1 through 47 k / 4.7 k | | | |
| Pi / Jetson UART | PA9 (TX) → Pi pin 10 | PA10 (RX) ← Pi pin 8 | GND ↔ GND | |

### ESP32 DevKitC + 3 × TB6612FNG

Profile [`esp32_tb6612.h`](../../firmware/include/boards/esp32_tb6612.h) · `pio run -e esp32 -t upload`.
TB6612 modules are smaller and waste less power than L298N (VM = battery, VCC = 3.3 V).

| Function | IN1 | IN2 | PWM | Module |
|---|---|---|---|---|
| Wheel FL / FR | 26 / 21 | 33 / 22 | 25 / 32 | driver 1, A / B |
| Wheel RL / RR | 14 / 16 | 27 / 17 | 13 / 4 | driver 2, A / B |
| Dribbler | 19 | 5 | 18 | driver 3, A |
| STBY (all drivers) | 23 | | | |
| Kicker (MOSFET gate, 10 k pull-down) | 2 | | | |
| Battery sense | 36 (VP) | | | |

## B · Control shield PCB (the better way)

<p align="center"><img src="../../media/control-shield.jpg" width="100%" alt="VJU-BCSE control shield: KiCad 3D view and the board inside the robot"></p>

The team's own board replaces the Arduino, the three modules and most of the wires: STM32F103,
six A4950 motor drivers (3.5 A each), the kicker switch with its flyback diode, a 12 V → 5 V buck for
the Raspberry Pi, battery sensing, level-shifted ultrasonic inputs and the Pi's 40-pin header.
Schematic, pin map and bring-up: [`control-shield/`](control-shield/README.md).

### Get a board

Assembled and tested boards are available from the team. **To order, open a
[PCB order request](https://github.com/kienbh/Soccer_Robot/issues/new?template=pcb-order.yml)**
(quantity, shipping country, whether you also want a robot kit) and the maintainer
[@kienbh](https://github.com/kienbh) will reply with a quote. You can also build your own from the
published schematic – the design is MIT licensed.

Prefer email? Write to either:

| Contact | Email |
|---|---|
| Dr. Bùi Huy Kiên (VJU-BCSE) | [buihuykien1311@gmail.com](mailto:buihuykien1311@gmail.com) |
| Mr. Đức (MeanLab) | [meanlabvietnam@gmail.com](mailto:meanlabvietnam@gmail.com) |

## Power, for every build

```
 3S Li-ion 11.1 V ── fuse 10 A ── switch ──┬── motor drivers (L298N "12V" / VM / shield input)
                                           ├── solenoid (through its driver channel or MOSFET)
                                           └── buck 12 V → 5 V 3–5 A ── Raspberry Pi / Jetson
 battery + ── 47 k ──┬── 4.7 k ── GND
                     └── battery ADC pin (÷ 11, 1.15 V at 12.6 V)
 All grounds joined.
```

The full list of connections is in [`wiring/connection-register.csv`](wiring/connection-register.csv).
