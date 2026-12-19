# Bill of materials

Everything you need to buy for one robot, besides the parts you 3D print and laser-cut
(those are in [`hardware/mechanical/`](../hardware/mechanical/)).

* **Recipes:** `all` = every build; `starter` = Arduino + L298N; `maker` = ESP32 + TB6612 + Pi;
  `competition` = STM32 control shield + Pi/Jetson (see [platform options](../docs/platform-options.md)).
* No prices on purpose: they change by country and month. Most parts are standard maker-shop items.
* Machine-readable: [`bom.csv`](bom.csv) – filter the `recipes` column for your build.


## Drive

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| Wheel gearmotor | JGA25-370 12 V gearmotor (~620 rpm no-load) with D shaft | 4 | all | same motor for all four wheels |
| Omni wheel | 58-60 mm aluminium-hub omni wheel | 4 | all | mecanum build: 4 x 60 mm mecanum wheels instead |
| Wheel coupler | printed (hardware/mechanical/omni/stl/wheel-coupler.stl) + M3 set screw | 4 | all |  |

## Dribbler

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| Dribbler motor | JGA25-370 12 V gearmotor | 1 | all |  |
| Timing belt | S2M (2 mm pitch) closed belt sized to the frame | 1 | all | check length on the assembly before ordering |
| Timing pulley | 20T S2M pulley for the motor and roller shafts | 2 | all |  |
| Ball bearing | small flanged bearing for the roller shaft | 2 | all | match your shaft diameter |
| Roller shaft | steel rod | 1 | all |  |
| Roller surface | silicone / rubber sleeve or TPU print | 1 | all |  |

## Kicker

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| Push solenoid | 12 V push-type solenoid | 1 | all |  |
| MOSFET | logic-level N-MOSFET (e.g. IRLZ44N) + 100 ohm gate + 10k pull-down | 1 | starter, maker | on the shield already |
| Flyback diode | 1N4007 or 1N5819 across the coil | 1 | starter, maker | on the shield already |

## Frame

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| Acrylic sheet | 3 mm acrylic for 3 plates + stiffener (about 250 x 250 mm each) | 4 | all | laser-cut from DXF |
| Filament | PLA / PLA+ (shells) and PETG (mounts) | ~1 kg | all |  |
| Brass standoffs | M3 x 50 mm | 4 | all | tier 1 to tier 2 |
| Brass standoffs | M3 x 60 mm | 2 | all | tier 2 to tier 3 |
| Brass standoffs | M3 x 10 mm | 4 | all | boards |
| Screws and nuts | M3 x 6/8/10/16 mm + M3 nuts and washers | 1 set | all |  |

## Power

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| Battery | 3S Li-ion 11.1 V pack (e.g. 3 x 18650) with BMS | 1 | all | charge with a balance charger |
| Fuse + holder | 10 A blade fuse | 1 | all |  |
| Main switch | rocker switch rated for motor current | 1 | all |  |
| Buck converter | 12 V to 5 V 3 A+ (5 A for Pi 5) | 1 | starter, maker | on the shield already (TPS54331) |
| Voltage divider | 47k + 4.7k resistors | 1 | starter, maker | on the shield already |

## Control

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| Arduino Uno or Nano (or Mega) | ATmega328P / ATmega2560 board | 1 | starter |  |
| Motor driver module | L298N dual H-bridge | 3 | starter | TB6612FNG also works |
| ESP32 DevKitC | ESP32-WROOM-32 | 1 | maker |  |
| Motor driver module | TB6612FNG dual driver | 3 | maker |  |
| VJU-BCSE control shield | STM32F103C8T6 + 6 x A4950 PCB | 1 | competition | hardware/electronics/control-shield |
| ST-Link V2 | SWD programmer | 1 | competition | to flash the shield |

## Brain

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| Single-board computer | Raspberry Pi 4 or 5 (or Jetson Orin Nano) | 1 | maker, competition | starter uses a laptop over USB |
| microSD card | 32 GB+ | 1 | maker, competition |  |
| Camera | 160 degree wide-angle Pi camera (CSI) or USB camera | 1 | maker, competition |  |
| Gamepad | USB or Bluetooth gamepad | 1 | all | for teleop |

## Sensors

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| Ultrasonic sensor | HC-SR04 or SRF05 | 4 | competition | optional on Mega |

## Display

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| OLED | SH1106 1.3 in I2C | 1 | competition | optional |

## Wiring

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| Wires and connectors | JST-XH / Dupont / XT30 for the battery | 1 set | all |  |

## Ball

| Item | Specification | Qty | Recipes | Notes |
|---|---|---|---|---|
| Ball | RoboCup Junior style ball or a light 55-60 mm ball | 1 | all |  |
