# VJU-BCSE DC Motor Control Shield

<p align="center"><img src="../../../media/diagrams/control-shield-schematic.png" width="900" alt="Control shield schematic"></p>

One board that sits under the Raspberry Pi and does everything real-time: six motor channels,
the kicker switch, power regulation, battery sensing and level-shifted ultrasonic inputs.

* **Schematic:** [`schematic.pdf`](schematic.pdf) (KiCad, rev 1.0, 2024-11-11)
* **KiCad sources, Gerbers, BOM and pick-and-place:** to be added to `source/` and `manufacturing/`
  (see [the release checklist](#release-checklist)). Until then, the schematic is the reference.
* **Get a board:** [PCB order request](https://github.com/kienbh/Soccer_Robot/issues/new?template=pcb-order.yml), or email buihuykien1311@gmail.com / Mr. Đức (MeanLab) meanlabvietnam@gmail.com
* **Firmware profile:** [`firmware/include/boards/bluepill_shield.h`](../../../firmware/include/boards/bluepill_shield.h), env `stm32_shield`

## Blocks

| Block | Parts on the schematic | Notes |
|---|---|---|
| Input | barrel jack, 3S Li-ion 11.1 V | |
| 5 V rail | TPS54331 buck | powers the Raspberry Pi through its 40-pin header |
| 3.3 V rail | MIC5219 LDO | STM32 and logic |
| 5 V reference | AMS1117-5 | for 5 V sensors |
| MCU | STM32F103C8T6, 8 MHz crystal | SWD header for ST-Link, USB mini-B |
| Motor drivers | 6 × A4950ELJTR, 0.2 Ω sense resistors | 4 wheels + dribbler + 1 spare |
| Kicker | MMBT3904 NPN → SUD08P06-155L P-MOSFET, 1N4148 flyback | "RELAY" net |
| Ultrasonic | 4 × SRF05 connectors through TXS0108E level shifters | |
| Raspberry Pi | 40-pin header: UART, I²C; OLED I²C header | |
| Battery sense | 47 k / 4.7 k divider to PA1 | |
| Status | 4 LEDs | |

## Pin map (STM32F103C8T6)

| Function | Pins | Timer |
|---|---|---|
| MOTOR 1 (DIR, PWM) | PA6, PA7 | TIM3 |
| MOTOR 2 | PB0, PB1 | TIM3 |
| MOTOR 3 | PB10, PB11 | TIM2 |
| MOTOR 4 | PB13, PB14 | TIM1 |
| MOTOR 5 (dribbler) | PB15, PA8 | TIM1 |
| MOTOR 6 (spare) | PA9, PA10 | TIM1 |
| Kicker | PB12 | |
| Battery ADC | PA1 | |
| SRF05 #1–#4 TRIG | PA4, PB3, PB5, PA2 | |
| SRF05 #1–#4 ECHO | PA5, PB4, PA15, PA3 | |
| UART to the Pi | PB6 (TX), PB7 (RX) | USART1 remap |
| SWD | PA13, PA14 | |

PB3, PB4 and PA15 are JTAG pins after reset; the firmware frees them and keeps SWD.

## Bring-up

1. Without the Pi, power the board from a bench supply at 12 V with a **current limit of 0.5 A**.
   Check 5 V and 3.3 V.
2. Flash with an ST-Link: `pio run -e stm32_shield -t upload`.
3. Open the serial port and send `$P` → `PONG stm32-control-shield`.
4. Wheels off the floor: `$T 0` … `$T 3`. Each wheel must turn so that the robot would rotate
   **counter-clockwise** seen from above. Swap entries in `WHEEL_PINS` or set `invert` until it does.
5. `$?` and compare `bat=` with a multimeter on the battery.
6. Kicker last, with the plunger free and fingers away: `$K 20`.

The full checklist for any build is in [docs/bring-up.md](../../../docs/bring-up.md).

## Release checklist

- [x] Schematic PDF
- [ ] KiCad project (`.kicad_pro`, `.kicad_sch`, `.kicad_pcb`) in `source/`
- [ ] Gerbers + drill files, BOM and CPL for JLCPCB in `manufacturing/`
- [ ] 3D render of the board
- [ ] Measured: buck temperature at 3 A, motor current per channel, kicker pulse on a scope
