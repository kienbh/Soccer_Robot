# How it works

The ideas behind the robot, kept short. Each section points to the code that implements it.

## 1. Holonomic drive: four omni wheels in an X

An omni wheel has small rollers around its rim. It drives along its rolling direction and slides
freely sideways. Put four of them at 45° to the body (an **X**) and the robot can move in any
direction and spin at the same time – it does not need to turn before it moves. That is why
RoboCup Small-Size and Junior soccer robots almost all use omni wheels.

<p align="center"><img src="../media/diagrams/omni-kinematics.svg" width="520" alt="Omni X wheel layout"></p>

Body velocity: `vx` forward (towards the dribbler), `vy` left, `w` counter-clockwise.
Wheel *i* sits at angle *Aᵢ* around the centre (FL 45°, FR −45°, RL 135°, RR −135°). Its speed is

```
wheel_i = −sin(Aᵢ)·vx + cos(Aᵢ)·vy + R·w            (then ÷ r to get rad/s)
```

with **R ≈ 101 mm** (centre to wheel contact) and **r ≈ 29.8 mm** (wheel radius) on the standard
chassis. If any wheel would exceed 100 %, all four are scaled down by the same factor so the robot
still goes in the commanded direction, only slower.
Code: [`firmware/lib/soccer/src/soccer/Kinematics.h`](../firmware/lib/soccer/src/soccer/Kinematics.h),
the same equations drive the [web simulator](../simulation/web/).

**Version 2 · Mecanum.** Mecanum wheels have rollers at 45° to the axle and are mounted like a car's:

```
FL = vx − vy − (a+b)·w     FR = vx + vy + (a+b)·w
RL = vx + vy − (a+b)·w     RR = vx − vy + (a+b)·w
```

with *a* = half wheelbase (76 mm) and *b* = half track (90 mm). Build with `-D DRIVE_MECANUM`.

| | Version 1 · Omni X (recommended) | Version 2 · Mecanum |
|---|---|---|
| Strafe speed | same in every direction | slower sideways (roller slip) |
| Pushing power forward | ~0.7× of one wheel per wheel | full, like a car |
| Floor | works on carpet and mats | needs a flat, hard floor |
| Footprint | round body, fits a ball mouth | rectangular wheel base |

**Speed, roughly.** The drive motors are **DC 12 V JGA25-370 gearmotors, 280 rpm** (no load). On a
29.8 mm wheel that is ~0.87 m/s at the rim and, through the 45° geometry, ~1.2 m/s forward at most,
**no load, in theory**.
Real speed is lower; the firmware limits commands to 60 % (`SPEED_LIMIT` in `config.h`) while you learn
to drive. Without encoders, commands are fractions of full speed; add encoders to close the loop
(see the [roadmap](autonomy-roadmap.md)).

## 2. Dribbler: backspin keeps the ball

A rubber-coated roller across the ball mouth spins *backwards* relative to the ball's travel,
pulling the ball against the robot. The roller is driven by a small motor through an **S2M timing
belt and two 20-tooth pulleys**, so the motor sits out of the way of the ball. Too fast and the
ball climbs over the roller; too slow and it bounces off. Start at full duty (`$D 1`) and tune down.

**Why catching the ball is the hard part.** On the real robot the dribbler is the weakest link today,
for three reasons:

* **Grip is not constant.** It depends on the rubber wrapped around the roller (hardness, thickness,
  wear, dust) and on the floor (carpet, mat, smooth tiles), so a duty that holds the ball on one pitch
  loses it on another.
* **The collision comes first.** If the robot arrives at speed *v*, the ball bounces off the front at
  roughly *e·v* (*e* = coefficient of restitution of the ball against the robot) and rolls away before the
  roller has time to pull it in. Doubling the approach speed doubles that push.
* **The roller only works in contact.** It can only add backspin while the ball touches it, a few
  centimetres in front of the robot.

The fix is mostly in **how the robot approaches**: fast while the ball is far, then slow down so the
relative speed at contact is small, and turn the roller on before contact. Hard-coding that profile is a
start (`behaviors/chase.py` already slows down as the ball grows in the image); learning it with
reinforcement learning in simulation, with friction and restitution randomised, is the next step – see
the [roadmap](autonomy-roadmap.md#dribbling-and-reinforcement-learning). Mechanical ideas help too: a softer,
grippier roller sleeve (silicone or TPU), a slightly concave roller that centres the ball, and a compliant
(sprung) dribbler mount that absorbs the impact instead of bouncing the ball.

## 3. Kicker: a pulsed solenoid

A 12 V push solenoid drives a printed kicker plate into the ball. The MCU never powers the coil
directly: it switches it through a driver – a spare **L298N channel** in the module build (its built-in
diodes absorb the spike; keep the coil under 2 A), a logic-level **MOSFET** with a **flyback diode**, or
the high-side P-MOSFET driven by an NPN on the control shield.

* Pulse length sets kick strength: default **30 ms**, firmware maximum **60 ms**.
* **700 ms cooldown** between kicks protects the coil and the battery.
* The kicker pin is driven low first thing at boot, and kicking is refused when the battery is low.

A solenoid held on for seconds gets hot and can burn out – that is why the time limits live in
the firmware, not in the brain's code.

## 4. Power

| Rail | From | Feeds |
|---|---|---|
| 11.1 V nominal (3S Li-ion, 12.6 V full) | battery | motor drivers, solenoid |
| 5 V | buck converter (TPS54331 on the shield) | Raspberry Pi / Jetson, sensors |
| 3.3 V | LDO | STM32 / ESP32 logic |

The battery voltage is read through a 47 k / 4.7 k divider (÷ 11). Below **9.6 V** (3.2 V per cell)
the firmware stops the wheels and the kicker to protect the cells; it re-enables above 10.0 V.
Use a separate 5 V buck for the computer: motor current spikes on a shared 5 V rail reset a Pi.

## 5. Two brains

| | Real-time controller (MCU) | High-level brain (Pi / Jetson / PC) |
|---|---|---|
| Job | PWM, kinematics, timing, safety | vision, decisions, strategy, learning |
| Code | `firmware/` (C++) | `host/` (Python) |
| If it crashes | motors stop (watchdog) | MCU stops the motors after 300 ms |

Splitting the work this way keeps the motors safe even when the Linux side is busy or crashes,
and lets you swap either half: an Arduino can replace the STM32, a laptop can replace the Pi.
The link between them is [a tiny text protocol](protocol.md).

## 6. Seeing the ball

The first vision step is colour: convert the camera image to HSV, keep the pixels in the ball's
hue range, clean up with erosion and dilation, take the biggest blob and fit a circle. Its centre
tells the robot where to turn; its size tells how close the ball is.
Code: [`host/soccerbot/vision.py`](../host/soccerbot/vision.py). Tune the range with
`python -m soccerbot.vision --tune`. Learned detectors (YOLO on a Jetson) are the next step.
