# Getting started

Pick the path that matches what you have today. Each one takes you a step further.

## Path A · 5 minutes, nothing to buy

1. Open the **[3D simulator](https://kienbh.github.io/Soccer_Robot/)**.
2. **Explore:** drag the *Exploded view* slider, click parts to learn their names.
3. **Drive:** `W A S D` to move, `Q E` to turn, `Space` to kick. Watch the four wheel speeds change –
   that is the [omni kinematics](principles.md) at work.

## Path B · 30 minutes, a PC and Python

```bash
git clone https://github.com/kienbh/Soccer_Robot.git && cd Soccer_Robot
pip install pybullet
python simulation/pybullet/run_pybullet.py --model omni         # physics sim, arrow keys
pip install -e "./host[dev]" && pytest host/tests                 # the robot library and its tests
```

## Path C · a weekend, a robot on your desk

1. **Choose your parts:** the Starter recipe (Arduino Uno + 3 × L298N) is the cheapest –
   see [platform options](platform-options.md) and the [BOM](../bom/).
2. **Make the frame:** print and laser-cut the parts in [`hardware/mechanical/omni/`](../hardware/mechanical/omni/).
3. **Assemble:** [assembly guide](assembly.md).
4. **Wire:** [electronics](../hardware/electronics/README.md).
5. **Flash:** `cd firmware && pio run -e uno -t upload` ([firmware](firmware.md)).
6. **Power up safely:** [bring-up checklist](bring-up.md).
7. **Drive:** `pip install -e "./host[gamepad]"` then `python -m soccerbot.teleop --port COM5`.

## Path D · make it autonomous

Add a Raspberry Pi and a camera ([setup](raspberry-pi.md)), then:

```bash
python -m soccerbot.vision --tune                       # find your ball's colour
python host/examples/chase_ball.py --port /dev/ttyAMA0 --show
```

Then pick a level on the [autonomy roadmap](autonomy-roadmap.md).
