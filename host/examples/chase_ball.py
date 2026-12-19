"""Autonomous demo: chase the ball, catch it with the dribbler, kick.

    python examples/chase_ball.py --port /dev/ttyUSB0 --camera 0 --color orange [--show]

Start in an empty, fenced area with the safety checks in docs/bring-up.md done.
Ctrl+C stops the robot (and the firmware stops it anyway 300 ms after this script dies).
"""
import argparse
import time

import cv2

from soccerbot import Robot
from soccerbot.behaviors import ChaseBall
from soccerbot.vision import BallDetector

ap = argparse.ArgumentParser()
ap.add_argument("--port", default="/dev/ttyUSB0")
ap.add_argument("--camera", type=int, default=0)
ap.add_argument("--color", choices=["orange", "green"], default="orange")
ap.add_argument("--show", action="store_true", help="show the camera image (needs a display)")
a = ap.parse_args()

det = getattr(BallDetector, a.color)()
brain = ChaseBall()
cap = cv2.VideoCapture(a.camera)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)

with Robot(a.port) as bot:
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            ball = det.find(frame)
            act = brain.decide(ball, time.monotonic())
            bot.drive(act.vx, act.vy, act.w)
            bot.dribbler(act.dribbler)
            if act.kick:
                bot.kick()
            if a.show:
                cv2.putText(frame, brain.state.value, (8, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                cv2.imshow("chase", frame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    except KeyboardInterrupt:
        pass
