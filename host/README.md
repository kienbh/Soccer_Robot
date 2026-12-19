# soccerbot – the robot's Python library

Runs on a Raspberry Pi, a Jetson or a PC and drives the robot through its microcontroller.

```bash
pip install -e "./host[gamepad,vision]"
```

```python
from soccerbot import Robot
with Robot("/dev/ttyUSB0") as bot:
    bot.drive(0.4, 0, 0)    # forward, 40 %
    bot.dribbler(1.0)
    bot.kick()
```

| Module | What it does |
|---|---|
| `soccerbot.robot` | serial client with keep-alive, status parsing |
| `soccerbot.teleop` | gamepad driving with dead zones: `python -m soccerbot.teleop --port COM5` |
| `soccerbot.vision` | HSV ball detector, `python -m soccerbot.vision --tune` |
| `soccerbot.behaviors.chase` | find → approach → capture → kick state machine |

Examples in [`examples/`](examples/), tests: `pytest host/tests`. Protocol: [docs/protocol.md](../docs/protocol.md).
