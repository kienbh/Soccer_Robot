"""Drive the robot with a USB / Bluetooth gamepad.

    python -m soccerbot.teleop --port /dev/ttyUSB0

Left stick  : move (forward / sideways)      Right stick X : rotate
A / B       : dribbler on / off              X (or RB)     : kick
START       : stop and quit

The 2024 script moved the robot on stick drift; here every axis has a dead zone and the
loop sleeps, so an idle robot stays still and the Pi does not run at 100 % CPU.
"""
from __future__ import annotations

import argparse
import time

DEAD_ZONE = 0.15


def shape(v: float) -> float:
    """Dead zone, then a gentle curve so small stick movements give fine control."""
    if abs(v) < DEAD_ZONE:
        return 0.0
    s = (abs(v) - DEAD_ZONE) / (1 - DEAD_ZONE)
    return (s * s) * (1 if v > 0 else -1)


def main() -> None:  # pragma: no cover - needs a gamepad
    import pygame

    from .robot import Robot

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", default="/dev/ttyUSB0", help="serial port of the microcontroller (Pi header UART: /dev/ttyAMA0)")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--speed", type=float, default=0.7, help="maximum speed, 0..1")
    a = ap.parse_args()

    pygame.init()
    pygame.joystick.init()
    if pygame.joystick.get_count() == 0:
        raise SystemExit("no gamepad found")
    pad = pygame.joystick.Joystick(0)
    pad.init()
    print("gamepad:", pad.get_name())

    with Robot(a.port, a.baud) as bot:
        print("robot:", bot.ping())
        drib = False
        kick_prev = False
        while True:
            pygame.event.pump()
            vx = -shape(pad.get_axis(1)) * a.speed
            vy = -shape(pad.get_axis(0)) * a.speed
            w = -shape(pad.get_axis(3 if pad.get_numaxes() > 3 else 2)) * a.speed
            bot.drive(vx, vy, w)
            if pad.get_button(0):
                drib = True
            if pad.get_button(1):
                drib = False
        kick_prev = False
            bot.dribbler(1.0 if drib else 0.0)
            kick_now = bool(pad.get_button(2) or (pad.get_numbuttons() > 5 and pad.get_button(5)))
            if kick_now and not kick_prev:  # one kick per press
                bot.kick()
            kick_prev = kick_now
            if pad.get_numbuttons() > 7 and pad.get_button(7):
                break
            time.sleep(0.03)


if __name__ == "__main__":  # pragma: no cover
    main()
