"""Self-hosted web controller: drive the robot from a phone or laptop browser.

Run it on the robot's Raspberry Pi / Jetson, then open http://<robot-ip>:8000 on any device
on the same Wi-Fi. Touch joysticks, keyboard (W A S D, Q E, Space, R) and any gamepad the
browser sees (USB or Bluetooth, via the Gamepad API) all work. The robot's camera is streamed
live in the middle of the page (needs OpenCV), with the ball detector drawn on top.

    python -m soccerbot.webapp --port /dev/ttyAMA0 --camera 0   # real robot + camera
    python -m soccerbot.webapp --demo                            # no robot: try the interface

Only standard-library modules are used for the server. HTTP API (also handy for your own apps):

    POST /api/cmd     {"vx": 0.4, "vy": 0, "w": 0, "dribbler": 1, "kick": false}
    GET  /api/status  {"connected": true, "board": "...", "battery_v": 11.8, "ball": {...}, ...}
    POST /api/stop
    GET  /stream.mjpg live camera (MJPEG, works in an <img> tag)

Safety: if the page stops sending (tab closed, Wi-Fi lost) the server stops the robot after
0.5 s, and the firmware's own 300 ms watchdog stops it if this program dies.
"""
from __future__ import annotations

import argparse
import json
import socket
import threading
import time
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .robot import Robot, Status

WEB_DIR = Path(__file__).with_name("web")
CLIENT_TIMEOUT_S = 0.5


class DemoRobot:
    """Stands in for the robot so the interface can be tried without hardware."""

    def __init__(self):
        self.v = (0.0, 0.0, 0.0)
        self.drib = 0.0
        self.last_kick = 0.0

    def drive(self, vx, vy, w):
        self.v = (vx, vy, w)

    def dribbler(self, d):
        self.drib = d

    def kick(self, ms=0):
        self.last_kick = time.monotonic()

    def stop(self):
        self.v = (0.0, 0.0, 0.0)

    def ping(self):
        return "PONG demo"

    def status(self):
        vx, vy, w = self.v
        s = 0.70710678
        wheels = [-s * vx + s * vy + w, s * vx + s * vy + w, s * vx - s * vy + w, -s * vx - s * vy + w]
        peak = max(1.0, *(abs(x) for x in wheels))
        return Status(battery_v=11.7, wheels=[round(x / peak, 2) for x in wheels], dribbler=self.drib,
                      kick_ready=time.monotonic() - self.last_kick > 0.7, sonar_cm=[42, 0, 87, 120])

    def close(self):
        pass


class Camera:
    """Grabs frames in a thread, draws the ball detector, keeps the latest JPEG for the stream.

    source: a camera index (0), a device or video file path, or None for a synthetic demo feed.
    """

    def __init__(self, source=0, width=640, height=360, ball_color="orange", fps=20):
        import cv2  # optional dependency: pip install opencv-python (or apt install python3-opencv)

        from .vision import BallDetector

        self.cv2 = cv2
        self.size = (width, height)
        self.period = 1.0 / fps
        self.det = getattr(BallDetector, ball_color)() if ball_color else None
        self.cap = None
        if source is not None:
            self.cap = cv2.VideoCapture(int(source) if str(source).isdigit() else source)
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
            if not self.cap.isOpened():
                raise RuntimeError(f"cannot open camera {source!r}")
        self.jpeg = None
        self.ball = None
        self.cond = threading.Condition()
        threading.Thread(target=self._loop, daemon=True).start()

    def _demo_frame(self, t):
        cv2, (w, h) = self.cv2, self.size
        import numpy as np

        img = np.zeros((h, w, 3), np.uint8)
        img[:] = (60, 120, 40)                                   # green carpet (BGR)
        for i in range(0, w, 80):                                # mowing stripes
            img[:, i:i + 40] = (56, 112, 37)
        cv2.line(img, (0, int(h * .38)), (w, int(h * .30)), (235, 235, 235), 3)
        cv2.ellipse(img, (w // 2, int(h * .62)), (int(w * .42), int(h * .16)), 0, 180, 360, (235, 235, 235), 3)
        gx = int(w * (.70 + .05 * np.sin(t * .3)))
        cv2.rectangle(img, (gx - 70, int(h * .08)), (gx + 70, int(h * .30)), (40, 200, 240), 4)   # yellow goal
        bx, by = int(w * (.5 + .32 * np.sin(t * .8))), int(h * (.62 + .12 * np.cos(t * .5)))
        r = int(h * (.07 + .03 * np.cos(t * .5)))
        cv2.circle(img, (bx, by + r // 3), r, (30, 50, 30), -1)                                  # shadow
        cv2.circle(img, (bx, by), r, (20, 110, 250), -1, cv2.LINE_AA)                              # orange ball
        cv2.circle(img, (bx - r // 3, by - r // 3), max(2, r // 4), (140, 200, 255), -1, cv2.LINE_AA)
        cv2.rectangle(img, (int(w * .3), h - 22), (int(w * .7), h), (40, 40, 40), -1)              # dribbler edge
        return img

    def _loop(self):
        cv2, t0 = self.cv2, time.monotonic()
        while True:
            t = time.monotonic()
            if self.cap is None:
                frame = self._demo_frame(t - t0)
            else:
                ok, frame = self.cap.read()
                if not ok:                                   # video file ended: loop it
                    self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    continue
                frame = cv2.resize(frame, self.size)
            ball = self.det.find(frame) if self.det else None
            if ball:
                h, w = frame.shape[:2]
                c = (int((ball.x + 1) * w / 2), int((ball.y + 1) * h / 2))
                cv2.circle(frame, c, int(ball.radius * w) + 4, (32, 206, 247), 2, cv2.LINE_AA)
                cv2.line(frame, (w // 2, h), c, (32, 206, 247), 1, cv2.LINE_AA)
            ok, buf = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 75])
            with self.cond:
                self.jpeg = buf.tobytes() if ok else self.jpeg
                self.ball = None if not ball else {"x": round(ball.x, 3), "y": round(ball.y, 3), "r": round(ball.radius, 3)}
                self.cond.notify_all()
            time.sleep(max(0.0, self.period - (time.monotonic() - t)))

    def frames(self):
        while True:
            with self.cond:
                self.cond.wait(timeout=1.0)
                jpg = self.jpeg
            if jpg:
                yield jpg


class Controller:
    """Owns the robot, applies speed limits and the client watchdog."""

    def __init__(self, robot, max_speed: float = 0.8, camera: "Camera | None" = None):
        self.robot = robot
        self.camera = camera
        self.max_speed = max_speed
        self.lock = threading.Lock()
        self.last_cmd = 0.0
        self.moving = False
        self.board = "?"
        try:
            self.board = robot.ping().replace("PONG", "").strip()
        except Exception as e:  # pragma: no cover - hardware
            self.board = f"no reply ({e})"
        threading.Thread(target=self._watchdog, daemon=True).start()

    def command(self, c: dict) -> None:
        lim = self.max_speed * max(0.0, min(1.0, float(c.get("speed", 1.0))))
        vx, vy, w = (lim * max(-1.0, min(1.0, float(c.get(k, 0.0)))) for k in ("vx", "vy", "w"))
        with self.lock:
            self.last_cmd = time.monotonic()
            self.robot.drive(vx, vy, w)
            self.moving = any(abs(x) > 1e-3 for x in (vx, vy, w))
            if "dribbler" in c:
                self.robot.dribbler(max(-1.0, min(1.0, float(c["dribbler"]))))
            if c.get("kick"):
                self.robot.kick()

    def stop(self) -> None:
        with self.lock:
            self.robot.stop()
            self.robot.dribbler(0.0)
            self.moving = False

    def status(self) -> dict:
        with self.lock:
            try:
                s = asdict(self.robot.status())
                s["connected"] = True
            except Exception as e:  # pragma: no cover - hardware
                s = {"connected": False, "error": str(e)}
        s["board"] = self.board
        s["max_speed"] = self.max_speed
        s["camera"] = self.camera is not None
        s["ball"] = self.camera.ball if self.camera else None
        return s

    def _watchdog(self) -> None:
        while True:
            time.sleep(0.1)
            if self.moving and time.monotonic() - self.last_cmd > CLIENT_TIMEOUT_S:
                self.stop()


def make_handler(ctrl: Controller):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):  # keep the console quiet
            pass

        def _send(self, code: int, body: bytes, ctype: str) -> None:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, obj, code: int = 200) -> None:
            self._send(code, json.dumps(obj).encode(), "application/json")

        def do_GET(self):
            if self.path in ("/", "/index.html"):
                self._send(200, (WEB_DIR / "index.html").read_bytes(), "text/html; charset=utf-8")
            elif self.path == "/api/status":
                self._json(ctrl.status())
            elif self.path.startswith("/stream.mjpg"):
                self._stream()
            else:
                self._json({"error": "not found"}, 404)

        def _stream(self):
            if not ctrl.camera:
                return self._json({"error": "no camera"}, 404)
            self.send_response(200)
            self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            try:
                for jpg in ctrl.camera.frames():
                    self.wfile.write(b"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: "
                                     + str(len(jpg)).encode() + b"\r\n\r\n" + jpg + b"\r\n")
            except (BrokenPipeError, ConnectionResetError):
                pass

        def do_POST(self):
            n = int(self.headers.get("Content-Length", 0) or 0)
            try:
                data = json.loads(self.rfile.read(n) or b"{}")
            except json.JSONDecodeError:
                return self._json({"error": "bad json"}, 400)
            if self.path == "/api/cmd":
                ctrl.command(data)
                self._json({"ok": True})
            elif self.path == "/api/stop":
                ctrl.stop()
                self._json({"ok": True})
            else:
                self._json({"error": "not found"}, 404)

    return Handler


def _lan_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("10.255.255.255", 1))
            return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"


def main() -> None:  # pragma: no cover - entry point
    ap = argparse.ArgumentParser(description="Web gamepad for the Soccer Robot")
    ap.add_argument("--port", default="/dev/ttyUSB0", help="serial port of the microcontroller")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--http", type=int, default=8000, help="web server port")
    ap.add_argument("--host", default="0.0.0.0", help="0.0.0.0 = reachable on the LAN; 127.0.0.1 = this computer only")
    ap.add_argument("--max-speed", type=float, default=0.8, help="top speed sent to the robot, 0..1")
    ap.add_argument("--camera", default=None, help="camera index (0), device or video file; omitted = no stream (demo: synthetic feed)")
    ap.add_argument("--no-camera", action="store_true", help="never stream video")
    ap.add_argument("--ball", default="orange", choices=["orange", "green", "none"], help="ball colour to highlight in the stream")
    ap.add_argument("--demo", action="store_true", help="no robot: try the interface")
    a = ap.parse_args()

    robot = DemoRobot() if a.demo else Robot(a.port, a.baud)
    camera = None
    if not a.no_camera and (a.camera is not None or a.demo):
        try:
            camera = Camera(a.camera, ball_color=None if a.ball == "none" else a.ball)
        except Exception as e:
            print(f"camera disabled: {e}")
    ctrl = Controller(robot, a.max_speed, camera)
    srv = ThreadingHTTPServer((a.host, a.http), make_handler(ctrl))
    print(f"Soccer Robot controller: http://{_lan_ip()}:{a.http}   (board: {ctrl.board})")
    print("Anyone on this network can drive the robot. Ctrl+C to stop.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        ctrl.stop()
        robot.close()


if __name__ == "__main__":  # pragma: no cover
    main()
