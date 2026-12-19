# Firmware

One C++ code base for Arduino (AVR), ESP32 and STM32, built with [PlatformIO](https://platformio.org/).

```
firmware/
├── platformio.ini            one env per board
├── include/config.h          speed limit, timeouts, kicker, battery cut-off
├── include/boards/*.h        pin maps: uno_l298n, mega_l298n, esp32_tb6612, bluepill_l298n, bluepill_shield
├── lib/soccer/src/soccer/
│   ├── Kinematics.h          body velocity -> 4 wheels (omni X or mecanum)
│   ├── Protocol.h            "$V 0.3 0 0" text commands + legacy letters
│   └── Motor.h               any H-bridge: IN/IN/EN, DIR/PWM, PWM/PWM
├── src/main.cpp              watchdog, kicker timing, battery, sonar, status
└── test/test_core/           unit tests that run on your PC
```

## Build and flash

```bash
pip install platformio
cd firmware
pio run -e uno -t upload               # or nano, mega, esp32, bluepill, stm32_shield
pio device monitor -b 115200           # type $P, $?, $V 0.3 0 0
pio test -e native                     # kinematics + protocol tests on the PC
```

Prefer a GUI? Install the **PlatformIO** extension in VS Code, open the `firmware/` folder and pick
the env from the status bar. (The Arduino IDE cannot see the `include/boards/` profiles without changes.)

## Configure

| Setting (`config.h`) | Default | What it does |
|---|---|---|
| `DRIVE_OMNI` / `DRIVE_MECANUM` | omni | wheel mixing; set with `-D DRIVE_MECANUM` |
| `SPEED_LIMIT` | 0.6 | scales every wheel command – raise when you trust the robot |
| `COMMAND_TIMEOUT_MS` | 300 | stop if the brain goes quiet |
| `LEGACY_HOLD_MS` | 250 | how long a single-letter command moves |
| `KICK_DEFAULT_MS` / `KICK_MAX_MS` / `KICK_COOLDOWN_MS` | 30 / 60 / 700 | kicker pulse and rest |
| `BATTERY_CUTOFF_V` | 9.6 | 3S Li-ion cut-off; 0 disables |
| `HOST_BAUD` | 115200 | serial speed |

## Port to a new board

1. Copy the closest profile in `include/boards/` and change the pins.
2. Pick the `DriverMode` of your H-bridge (see [platform options](platform-options.md#motor-driver)).
3. Add `#elif defined(BOARD_MYBOARD)` in `src/main.cpp` and an env in `platformio.ini`.
4. Bring it up with [the checklist](bring-up.md) and open a pull request.

## Tested

| Target | Status |
|---|---|
| Kinematics + protocol unit tests (PC) | ✅ 7 / 7 pass (`pio test -e native`, CI) |
| Uno, Nano, Mega, ESP32, Blue Pill, STM32 shield (omni + mecanum) | ✅ compile on every push (GitHub Actions) – Uno uses ~10 kB flash (32 %) |
| On the real robot | ⏳ run the [bring-up](bring-up.md) and report your board |
