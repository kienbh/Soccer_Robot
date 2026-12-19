# First power-up and safety

A soccer robot has fast wheels, a spinning roller, a solenoid that hits hard and a lithium battery.
Follow these stages in order. **Never rely only on a software stop** during the first tests.

| Stage | Do | Stop if |
|---|---|---|
| 1. Unpowered check | Compare the wiring with the [tables](../hardware/electronics/README.md) or the shield schematic; check battery polarity, fuse and switch; ask a second person to check | anything is unknown or does not match |
| 2. Controller only | Motors and solenoid **disconnected**. Flash, open the serial monitor: `READY <board>`, `$P` → `PONG`, `$?` shows the right battery voltage | output toggles at boot, no reply, wrong voltage |
| 3. Wheels in the air | Robot on a stand, wheels off the floor, hand on the switch. `$T 0` … `$T 3`: each wheel turns the documented way ([principles](principles.md)) – fix with `invert` in the board profile | anything moves unexpectedly, a driver gets hot |
| 4. Safe stop | `$V 0.3 0 0`, then stop sending: wheels stop within 0.3 s. Unplug the USB/UART: wheels stop. Gamepad centred: nothing moves | any motion continues or restarts by itself |
| 5. Kicker | Plunger free, fingers and faces away. `$K 20`, then `$K 40`. Check the MOSFET stays cool | the coil buzzes or stays on, the MOSFET heats |
| 6. Floor | Empty, fenced area, an observer, low speed (`SPEED_LIMIT 0.6` is the default) | the robot cannot be stopped at once |

Write down the date, the firmware commit, the board profile and the result of each stage.

## Troubleshooting

| Symptom | First checks |
|---|---|
| Robot moves with the gamepad centred | stick drift: the teleop dead zone is 0.15 (`DEAD_ZONE` in `teleop.py`); raise it |
| Robot goes the wrong way | wheel order or direction: re-run stage 3, set `invert` or swap entries in `WHEEL_PINS` |
| Robot drifts or curves | one motor slower or a wheel slipping; check couplers and set screws |
| No reply from the board | baud 115200, TX↔RX crossed, common ground, correct port; Uno resets for 2 s when the port opens |
| `ERR battery low` / no motion | charge the battery; check the divider ratio `BATTERY_DIVIDER` |
| Pi reboots when the motors start | the Pi shares a 5 V supply with the motors or the buck is too small: use its own 5 V 3–5 A buck |
| Pi throttles | add a cooler; see [raspberry-pi.md](raspberry-pi.md#4-keep-it-cool) |
| Ball bounces off the dribbler | roller too fast or too slippery: lower `$D`, add a rubber sleeve |
