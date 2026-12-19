# Serial protocol

The brain (Raspberry Pi, Jetson, PC) talks to the microcontroller with short text lines over a
UART or USB serial port. Text makes it easy to test by hand with any serial monitor.

* **115200 baud, 8N1**, lines end with `\n` (`\r\n` also accepted).
* Numbers are fractions of full scale in **[-1, 1]**; values outside are clipped.
* Every `$` command gets one reply line: `OK`, `ERR <reason>` or the data asked for.
* **Watchdog:** if no valid command arrives for **300 ms**, all motors stop. Keep sending
  (the Python `Robot` class re-sends the last drive command every 100 ms for you).

## Commands

| Command | Meaning | Reply |
|---|---|---|
| `$V vx vy w` | Drive the body: `vx` forward, `vy` left, `w` counter-clockwise | `OK` |
| `$M fl fr rl rr` | Set the four wheels directly (front-left, front-right, rear-left, rear-right) | `OK` |
| `$D x` | Dribbler roller duty; positive pulls the ball in | `OK` |
| `$K` / `$K ms` | Kick. Default pulse 30 ms, clamped to 60 ms, 700 ms cooldown | `OK` or `ERR kicker cooling down` |
| `$T i` | Test wheel `i` (0–3) at 30 % for 1 s – for bring-up | `OK` |
| `$S` | Stop everything | `OK` |
| `$?` | Status | `T bat=11.82 low=0 wheels=0.24,0.24,0.24,0.24 drib=1.00 kick_ready=1 sonar_cm=34,0,51,120` |
| `$P` | Ping | `PONG <board-name>` |

On power-up the board prints `READY <board-name>`.

`sonar_cm` is only present on boards with ultrasonic sensors; `0` means no echo.
When the battery is below the cut-off (`low=1`) the wheels and the kicker are disabled.

Example session (type it in `pio device monitor -b 115200`, wheels off the floor):

```
$P
PONG uno-l298n
$V 0.3 0 0
OK
$?
T bat=11.94 low=0 wheels=0.18,0.18,0.18,0.18 drib=0.00 kick_ready=1
$S
OK
```

## Legacy single-letter commands

The 2024 Raspberry Pi scripts sent one character per command. They still work, so old code and
the gamepad script keep running. The board echoes the letter back and holds the motion for 250 ms.

| Letter | Action | Letter | Action |
|---|---|---|---|
| `W` `S` | forward, back | `G` `F` | rotate left, right |
| `A` `D` | strafe left, right | `M` `N` | dribbler in, out |
| `Q` `E` `Z` `C` | diagonals | `X` | kick |

New code should use the `$` commands: they carry proportional speeds and report errors.

## Using it from Python

```python
from soccerbot import Robot

with Robot("/dev/ttyUSB0") as bot:      # Pi GPIO UART: "/dev/ttyAMA0", Windows: "COM5"
    print(bot.ping())                   # PONG stm32-control-shield
    bot.drive(0.4, 0.0, 0.0)
    bot.dribbler(1.0)
    bot.kick()
    print(bot.status().battery_v)
```
