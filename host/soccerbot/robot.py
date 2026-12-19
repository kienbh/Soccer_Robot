"""Talk to the robot's microcontroller over a serial port.

Works the same on a Raspberry Pi, a Jetson or a laptop, with any supported board
(Arduino, ESP32 or the STM32 control shield). Protocol: docs/protocol.md

    from soccerbot import Robot
    with Robot("/dev/ttyUSB0") as bot:
        bot.drive(0.4, 0, 0)      # forward at 40 % of full speed
        bot.dribbler(1.0)
        bot.kick()
"""
from __future__ import annotations

import re
import threading
import time
from dataclasses import dataclass, field

try:  # pyserial is only needed when talking to real hardware
    import serial  # type: ignore
except ImportError:  # pragma: no cover
    serial = None


def _clip(v: float) -> float:
    return max(-1.0, min(1.0, float(v)))


@dataclass
class Status:
    battery_v: float = 0.0
    battery_low: bool = False
    wheels: list[float] = field(default_factory=lambda: [0.0] * 4)
    dribbler: float = 0.0
    kick_ready: bool = False
    sonar_cm: list[int] = field(default_factory=list)

    @classmethod
    def parse(cls, line: str) -> "Status":
        """Parse a firmware status line such as 'T bat=11.82 low=0 wheels=0.00,... drib=0.00 kick_ready=1 sonar_cm=12,0,40,33'."""
        kv = dict(re.findall(r"(\w+)=([^\s]+)", line))
        s = cls()
        s.battery_v = float(kv.get("bat", 0))
        s.battery_low = kv.get("low") == "1"
        if "wheels" in kv:
            s.wheels = [float(x) for x in kv["wheels"].split(",")]
        s.dribbler = float(kv.get("drib", 0))
        s.kick_ready = kv.get("kick_ready") == "1"
        if "sonar_cm" in kv:
            s.sonar_cm = [int(x) for x in kv["sonar_cm"].split(",")]
        return s


class Robot:
    """Serial client with a keep-alive thread.

    The firmware stops the motors when it hears nothing for 300 ms. This class re-sends the
    last drive command every `keepalive` seconds, so motion continues while your program
    runs and stops by itself if your program crashes.
    """

    def __init__(self, port: str | None = "/dev/ttyUSB0", baud: int = 115200, keepalive: float = 0.1, link=None):
        if link is None:
            if serial is None:
                raise RuntimeError("pip install pyserial")
            link = serial.Serial(port, baud, timeout=0.2)
            time.sleep(2.0)  # Uno/Nano reset when the port opens
        self._io = link
        self._lock = threading.Lock()
        self._last = "$S"
        self._keepalive = keepalive
        self._alive = True
        self._thread = threading.Thread(target=self._pump, daemon=True)
        self._thread.start()

    # ---- commands -------------------------------------------------------------------
    def drive(self, vx: float, vy: float, w: float) -> None:
        """Body velocity as a fraction of full speed: vx forward, vy left, w counter-clockwise."""
        self._last = f"$V {_clip(vx):.3f} {_clip(vy):.3f} {_clip(w):.3f}"
        self._send(self._last)

    def wheels(self, fl: float, fr: float, rl: float, rr: float) -> None:
        self._last = f"$M {_clip(fl):.3f} {_clip(fr):.3f} {_clip(rl):.3f} {_clip(rr):.3f}"
        self._send(self._last)

    def dribbler(self, duty: float) -> None:
        self._send(f"$D {_clip(duty):.3f}")

    def kick(self, ms: int = 0) -> None:
        """Fire the solenoid. The firmware clamps the pulse and enforces a cooldown."""
        self._send(f"$K {int(ms)}" if ms else "$K")

    def stop(self) -> None:
        self._last = "$S"
        self._send("$S")

    def ping(self) -> str:
        return self._ask("$P", "PONG")

    def status(self) -> Status:
        return Status.parse(self._ask("$?", "T "))

    # ---- plumbing -------------------------------------------------------------------
    def _send(self, line: str) -> None:
        with self._lock:
            self._io.write((line + "\n").encode("ascii"))

    def _ask(self, line: str, prefix: str, timeout: float = 0.5) -> str:
        with self._lock:
            self._io.reset_input_buffer()
            self._io.write((line + "\n").encode("ascii"))
            end = time.monotonic() + timeout
            while time.monotonic() < end:
                reply = self._io.readline().decode("ascii", "replace").strip()
                if reply.startswith(prefix):
                    return reply
        raise TimeoutError(f"no reply to {line!r}")

    def _pump(self) -> None:
        while self._alive:
            time.sleep(self._keepalive)
            if self._last != "$S":
                try:
                    self._send(self._last)
                except Exception:  # pragma: no cover - port closed under us
                    return

    def close(self) -> None:
        self._alive = False
        try:
            self.stop()
        finally:
            self._io.close()

    def __enter__(self) -> "Robot":
        return self

    def __exit__(self, *exc) -> None:
        self.close()
