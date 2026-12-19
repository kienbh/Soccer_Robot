"""Level-2 autonomy demo: find the ball, drive to it, catch it with the dribbler, kick.

A small state machine, written to be read and modified by students:

    SEARCH  -> spin slowly until the camera sees the ball
    APPROACH-> turn towards the ball and drive closer, slowing down as it grows
    CAPTURE -> dribbler on, creep forward until the ball fills the bottom of the image
    KICK    -> fire the solenoid, back off, start again

`decide()` is a pure function of (state, ball, time) so it can be unit-tested without a robot.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from ..vision import Ball


class State(Enum):
    SEARCH = "search"
    APPROACH = "approach"
    CAPTURE = "capture"
    KICK = "kick"


@dataclass
class Tuning:
    search_spin: float = 0.25    # spin speed while searching
    turn_gain: float = 0.9       # how hard to turn towards the ball (x error -> w)
    approach_speed: float = 0.45
    capture_radius: float = 0.11 # ball radius / image width at which we switch to CAPTURE
    kick_radius: float = 0.16    # ... and fire
    capture_speed: float = 0.18
    lost_timeout: float = 0.6    # seconds without the ball before searching again


@dataclass
class Action:
    vx: float = 0.0
    vy: float = 0.0
    w: float = 0.0
    dribbler: float = 0.0
    kick: bool = False


class ChaseBall:
    def __init__(self, tuning: Tuning | None = None):
        self.t = tuning or Tuning()
        self.state = State.SEARCH
        self.last_seen = -1e9
        self.kick_time = -1e9

    def decide(self, ball: Ball | None, now: float) -> Action:
        t = self.t
        if ball is not None:
            self.last_seen = now
        lost = now - self.last_seen > t.lost_timeout

        if self.state == State.KICK:
            if now - self.kick_time < 0.5:
                return Action(vx=-0.2)            # back off after the kick
            self.state = State.SEARCH
        if lost:
            self.state = State.SEARCH
            return Action(w=t.search_spin)
        if ball is None:                         # briefly lost: keep the last plan, stop moving
            return Action(dribbler=1.0 if self.state == State.CAPTURE else 0.0)

        turn = -t.turn_gain * ball.x             # ball on the right (x > 0) -> turn clockwise (w < 0)
        if ball.radius >= t.kick_radius and abs(ball.x) < 0.15:
            self.state = State.KICK
            self.kick_time = now
            return Action(dribbler=0.0, kick=True)
        if ball.radius >= t.capture_radius:
            self.state = State.CAPTURE
            return Action(vx=t.capture_speed, w=turn, dribbler=1.0)
        self.state = State.APPROACH
        closeness = min(1.0, ball.radius / t.capture_radius)
        return Action(vx=t.approach_speed * (1.0 - 0.6 * closeness) * max(0.0, 1 - abs(ball.x)), w=turn)
