"""First contact: ping the robot, read its status, wiggle forward and back.

    python examples/hello_robot.py /dev/ttyUSB0
Put the robot on a stand with the wheels off the floor the first time.
"""
import sys
import time

from soccerbot import Robot

port = sys.argv[1] if len(sys.argv) > 1 else "/dev/ttyUSB0"
with Robot(port) as bot:
    print(bot.ping())
    print(bot.status())
    for vx in (0.3, -0.3):
        bot.drive(vx, 0, 0)
        time.sleep(1.0)
    bot.stop()
