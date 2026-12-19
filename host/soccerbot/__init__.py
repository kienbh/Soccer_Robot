"""soccerbot - host-side library for the VJU-BCSE Soccer Robot.

Runs on a Raspberry Pi, a Jetson or a PC and talks to the robot's microcontroller
(Arduino, ESP32 or STM32) over a serial port.
"""
from .robot import Robot, Status

__all__ = ["Robot", "Status"]
__version__ = "0.1.0"
