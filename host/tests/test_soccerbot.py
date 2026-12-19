import io
import time

from soccerbot import Robot, Status
from soccerbot.behaviors import ChaseBall, State
from soccerbot.vision import Ball


class FakeLink(io.BytesIO):
    """Stands in for a serial port: records writes, answers $P and $?."""

    def __init__(self):
        super().__init__()
        self.sent = []
        self._reply = b""

    def write(self, b):
        line = b.decode().strip()
        self.sent.append(line)
        if line == "$P":
            self._reply = b"PONG test\n"
        elif line == "$?":
            self._reply = b"T bat=11.80 low=0 wheels=0.10,0.20,0.30,0.40 drib=1.00 kick_ready=1 sonar_cm=12,0,40,33\n"
        return len(b)

    def readline(self):
        r, self._reply = self._reply, b""
        return r

    def reset_input_buffer(self):
        pass


def test_commands_are_formatted_and_clipped():
    link = FakeLink()
    bot = Robot(link=link, keepalive=10)
    bot.drive(0.5, -2, 0.25)
    bot.dribbler(1)
    bot.kick(20)
    bot.stop()
    assert link.sent[:4] == ["$V 0.500 -1.000 0.250", "$D 1.000", "$K 20", "$S"]


def test_keepalive_repeats_last_drive():
    link = FakeLink()
    bot = Robot(link=link, keepalive=0.02)
    bot.drive(0.3, 0, 0)
    time.sleep(0.12)
    bot.stop()
    assert link.sent.count("$V 0.300 0.000 0.000") >= 3


def test_status_parsing():
    bot = Robot(link=FakeLink(), keepalive=10)
    assert bot.ping().startswith("PONG")
    s = bot.status()
    assert s.battery_v == 11.8 and s.kick_ready and s.wheels[3] == 0.4 and s.sonar_cm == [12, 0, 40, 33]
    assert Status.parse("T bat=9.10 low=1").battery_low


def test_chase_state_machine():
    brain = ChaseBall()
    assert brain.decide(None, 10.0).w > 0 and brain.state == State.SEARCH
    act = brain.decide(Ball(x=0.5, y=0, radius=0.03, area_px=50), 10.1)
    assert brain.state == State.APPROACH and act.w < 0 and act.vx > 0
    act = brain.decide(Ball(x=0.0, y=0.5, radius=0.12, area_px=900), 10.2)
    assert brain.state == State.CAPTURE and act.dribbler == 1.0
    act = brain.decide(Ball(x=0.0, y=0.7, radius=0.2, area_px=2000), 10.3)
    assert act.kick and brain.state == State.KICK


def test_webapp_api_and_client_watchdog():
    import json
    import threading
    import urllib.request
    from http.server import ThreadingHTTPServer

    from soccerbot.webapp import Controller, DemoRobot, make_handler

    bot = DemoRobot()
    ctrl = Controller(bot, max_speed=0.5)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(ctrl))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"

    def post(path, obj):
        req = urllib.request.Request(base + path, data=json.dumps(obj).encode(), method="POST")
        return json.loads(urllib.request.urlopen(req).read())

    assert b"Soccer Robot" in urllib.request.urlopen(base + "/").read()
    assert post("/api/cmd", {"vx": 1, "vy": 0, "w": 0, "dribbler": 1, "speed": 1})["ok"]
    assert bot.v == (0.5, 0.0, 0.0) and bot.drib == 1          # clipped to max_speed
    status = json.loads(urllib.request.urlopen(base + "/api/status").read())
    assert status["connected"] and status["board"] == "demo"
    time.sleep(0.8)                                            # page goes quiet -> server stops
    assert bot.v == (0.0, 0.0, 0.0) and bot.drib == 0
    srv.shutdown()


def test_camera_demo_stream_finds_the_ball():
    import pytest

    pytest.importorskip("cv2")
    from soccerbot.webapp import Camera

    cam = Camera(None, ball_color="orange", fps=30)
    jpg = next(cam.frames())
    assert jpg[:2] == b"\xff\xd8"                 # a JPEG
    deadline = time.time() + 2
    while cam.ball is None and time.time() < deadline:
        time.sleep(0.05)
    assert cam.ball is not None and -1 <= cam.ball["x"] <= 1
