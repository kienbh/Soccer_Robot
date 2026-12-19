# Control app: phone, browser, gamepad, Bluetooth

<p align="center"><img src="../media/web-controller.png" width="760" alt="Web controller on a phone: live camera in the middle, move and turn joysticks, KICK, DRIBBLER and STOP buttons"></p>
<p align="center"><sub>Screenshot of <code>--demo</code> mode with its synthetic camera feed</sub></p>

> [!NOTE]
> **Status.** The team drives the real robot today with a **gamepad on the Pi** (section 2) – it runs very
> smoothly. The **web app with the live camera (section 1) is a proposal**: it runs in `--demo` mode and its
> automated tests pass, but it has not yet been tried on the real robot. Reports from the first real test are welcome.

Every way of driving ends in the same place: a line like `$V 0.4 0 0` sent to the
microcontroller over UART (see [protocol](protocol.md)). Pick whichever is handy.

```
phone / laptop browser ──Wi-Fi──► web app on the Pi/Jetson ─┐
Bluetooth or USB gamepad ───────► teleop on the Pi/Jetson ──┼──UART──► Arduino / STM32 / ESP32 ──► drivers
your own program ──HTTP API or Python──────────────────────┘
phone Bluetooth serial app ──► HC-05 on the Arduino's RX/TX ──────────► (no Pi needed)
```

## 1. Web app on the Pi (proposal)

A self-hosted page that works on any phone, tablet or laptop on the same Wi-Fi. No app store, no
internet: everything runs on the robot.

```bash
pip install -e "./host[vision]"                       # OpenCV for the camera (or: sudo apt install python3-opencv)
python -m soccerbot.webapp --port /dev/ttyAMA0 --camera 0
# Soccer Robot controller: http://192.168.x.y:8000
```

`--port /dev/ttyUSB0` for an Arduino on USB. `--camera 0` is the first camera (USB webcam, or the Pi
camera through the V4L2 driver); leave it out for no video.

Open the printed address on your phone, turn it sideways, and drive:

| Control | Phone | Keyboard | Gamepad |
|---|---|---|---|
| Move | left joystick | W A S D | left stick |
| Turn | right joystick | Q E | right stick |
| Kick | KICK | Space | A or RB |
| Dribbler on/off | DRIBBLER | R | B |
| Stop everything | STOP | Esc | Start |
| Top speed | speed slider | | |

**Live camera in the middle:** what the robot sees, streamed as MJPEG at about 20 fps, with the
ball detector's circle and a line from the robot to the ball drawn on top (`--ball orange|green|none`).
The stream is also at `http://<robot-ip>:8000/stream.mjpg` for OBS, VLC or your own page.
A small robot view in the corner shows the commanded motion and nearby obstacles.

A gamepad paired to the **phone or laptop** (USB or Bluetooth) works in the page through the
browser's Gamepad API. The header shows the battery voltage and whether the robot answers; the bars under the video show
the four wheel duties.

Try it without a robot: `python -m soccerbot.webapp --demo`, then open http://localhost:8000.

**Safety built in:** the server stops the robot if the page goes quiet for 0.5 s (tab closed, phone
locked, Wi-Fi lost), and the firmware stops it 0.3 s after the Pi goes quiet. Anyone who can open the
page can drive the robot, so use it on a network you control (or `--host 127.0.0.1` for local only).

Start it at boot with the systemd unit in [raspberry-pi.md](raspberry-pi.md#5-start-on-boot-optional),
changing the `ExecStart` line to `... -m soccerbot.webapp --port /dev/ttyAMA0`.

### HTTP API

Build your own app on top of it:

| Request | Body / reply |
|---|---|
| `POST /api/cmd` | `{"vx": 0.4, "vy": 0, "w": 0.2, "dribbler": 1, "kick": false, "speed": 1}` |
| `POST /api/stop` | `{}` |
| `GET /api/status` | `{"connected": true, "board": "uno-l298n", "battery_v": 11.8, "wheels": [...], "sonar_cm": [...], "ball": {"x": 0.2, "y": 0.4, "r": 0.06}}` |
| `GET /stream.mjpg` | live camera (MJPEG) |

Send `/api/cmd` at least every 0.3 s while moving.

## 2. Bluetooth or USB gamepad on the Pi (used today)

Pair a Bluetooth gamepad with the Pi once (`bluetoothctl` → `scan on` → `pair <MAC>` → `trust <MAC>` →
`connect <MAC>`), or plug in a USB one, then:

```bash
pip install -e "./host[gamepad]"
python -m soccerbot.teleop --port /dev/ttyAMA0
```

## 3. Bluetooth straight to the Arduino (no Pi)

For the simplest robot: an **HC-05 / HC-06** module on the Uno's pins 0/1 (HC-05 TX → D0, D1 → HC-05 RX
through a 1 k / 2 k divider, 5 V, GND; unplug USB while it runs, set the module to 115200 baud). Pair a phone
and use any "Bluetooth serial terminal" app with buttons that send `$V 0.5 0 0`, `$S`, `$K`… or the
single letters `W A S D Q E X`. Remember the 300 ms watchdog: a button must repeat while held.

## 4. Python

```python
from soccerbot import Robot
with Robot("/dev/ttyAMA0") as bot:
    bot.drive(0.4, 0, 0); bot.dribbler(1); bot.kick()
```
