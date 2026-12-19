"""Colour-based ball detection with OpenCV - the first step towards autonomy.

    det = BallDetector.orange()
    ball = det.find(frame)          # None, or Ball(x, y, radius) with x, y in [-1, 1]

x = -1 is the left edge of the image, +1 the right edge; y = -1 top, +1 bottom.
Tune the HSV range for your ball and your lighting with `python -m soccerbot.vision --tune`.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

try:
    import cv2  # type: ignore
except ImportError:  # pragma: no cover
    cv2 = None


@dataclass
class Ball:
    x: float       # horizontal position, -1 (left) .. 1 (right)
    y: float       # vertical position, -1 (top) .. 1 (bottom)
    radius: float  # radius as a fraction of the image width
    area_px: int


class BallDetector:
    def __init__(self, lower_hsv, upper_hsv, min_radius_px: int = 4):
        if cv2 is None:
            raise RuntimeError("pip install opencv-python")
        self.lower = np.array(lower_hsv, dtype=np.uint8)
        self.upper = np.array(upper_hsv, dtype=np.uint8)
        self.min_radius_px = min_radius_px

    @classmethod
    def orange(cls) -> "BallDetector":
        return cls((5, 120, 120), (22, 255, 255))

    @classmethod
    def green(cls) -> "BallDetector":
        return cls((29, 86, 6), (64, 255, 255))

    def mask(self, frame_bgr):
        blurred = cv2.GaussianBlur(frame_bgr, (11, 11), 0)
        hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)
        m = cv2.inRange(hsv, self.lower, self.upper)
        m = cv2.erode(m, None, iterations=2)
        return cv2.dilate(m, None, iterations=2)

    def find(self, frame_bgr) -> Ball | None:
        """Return the largest blob of the ball colour, or None."""
        h, w = frame_bgr.shape[:2]
        contours, _ = cv2.findContours(self.mask(frame_bgr), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            return None
        c = max(contours, key=cv2.contourArea)
        (cx, cy), r = cv2.minEnclosingCircle(c)
        if r < self.min_radius_px:
            return None
        return Ball(x=2 * cx / w - 1, y=2 * cy / h - 1, radius=r / w, area_px=int(cv2.contourArea(c)))


def _tune(camera: int = 0) -> None:  # pragma: no cover - interactive
    cap = cv2.VideoCapture(camera)
    names = ["H min", "S min", "V min", "H max", "S max", "V max"]
    init = [5, 120, 120, 22, 255, 255]
    cv2.namedWindow("tune")
    for n, v in zip(names, init):
        cv2.createTrackbar(n, "tune", v, 255 if n[0] != "H" else 179, lambda _: None)
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        vals = [cv2.getTrackbarPos(n, "tune") for n in names]
        det = BallDetector(vals[:3], vals[3:])
        ball = det.find(frame)
        if ball:
            h, w = frame.shape[:2]
            cv2.circle(frame, (int((ball.x + 1) * w / 2), int((ball.y + 1) * h / 2)), int(ball.radius * w), (0, 255, 255), 2)
        cv2.imshow("tune", np.hstack([frame, cv2.cvtColor(det.mask(frame), cv2.COLOR_GRAY2BGR)]))
        if cv2.waitKey(1) & 0xFF in (27, ord("q")):
            print("lower =", tuple(vals[:3]), " upper =", tuple(vals[3:]))
            break


if __name__ == "__main__":  # pragma: no cover
    import sys

    if "--tune" in sys.argv:
        _tune()
