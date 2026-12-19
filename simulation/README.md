# Simulation

Three ways to see and test the robot before you build it.

| Folder | What it is | How to use it |
|---|---|---|
| [`web/`](web/) | three.js 3D viewer + planar kinematic drive sim, built from the team's STEP assembly | Open the [live demo](https://kienbh.github.io/Soccer_Robot/) or serve the folder: `python -m http.server -d simulation/web` |
| [`urdf/<build>/`](urdf/) | `soccer_robot.urdf`, `params.json` and `meshes/*.stl` (metres) | Load in PyBullet, Gazebo, Webots, Isaac Sim or any URDF reader |
| [`pybullet/`](pybullet/) | Physics sim: drive, dribble and kick with the keyboard | `pip install pybullet` then `python simulation/pybullet/run_pybullet.py --model omni` |
| [`assembly/`](assembly/) | Generator that turns a STEP assembly into all of the above | `python simulation/assembly/build_from_step.py <file.STEP> <out> --id omni` |

Builds: `omni` (standard, four omni wheels in an X) and `mecanum` (variant with eye displays).

## Web viewer

* **Explore** – rotate, explode the four tiers, hide or show part groups, click a part to read its name.
* **Drive** – `W A S D` move, `Q E` turn, `Space` kick, `R` dribbler on/off. Touch buttons on phones.
  The panel shows body velocity and the four wheel speeds from the inverse kinematics (see [docs/principles.md](../docs/principles.md)).

## PyBullet

```bash
pip install pybullet
python simulation/pybullet/run_pybullet.py --model omni --test   # headless self-check
python simulation/pybullet/run_pybullet.py --model omni          # GUI
```

Headless self-check on the omni build (commanded → measured body velocity, m/s and rad/s):

```
 0.50  0.00  0.00  ->  0.50  0.00  0.00
 0.00  0.50  0.00  ->  0.00  0.50  0.00
 0.00  0.00  2.00  ->  0.00  0.00  2.00
 0.35  0.35  0.00  ->  0.35  0.35  0.00
```

Omni and mecanum rollers are modelled as one anisotropic-friction contact sphere per wheel instead of
individual rollers. It is kinematically equivalent and far more stable (small simulated rollers tend to jam).

## Isaac Sim and MuJoCo (for learning)

The URDF is the bridge to the heavier simulators used for reinforcement learning:

* **MuJoCo:** `pip install mujoco`, then
  `mujoco.MjModel.from_xml_path("simulation/urdf/omni/soccer_robot.urdf")` loads the robot as it is
  (11 bodies, 10 joints); save it as MJCF (`mujoco.mj_saveLastXML`) and add the ball and the floor.
* **Isaac Sim / Isaac Lab:** bring it in with the URDF importer.

What these simulators are for – catching the ball without knocking it away – is described in the
[roadmap](../docs/autonomy-roadmap.md#dribbling-and-reinforcement-learning).

## Regenerating from CAD

`assembly/build_from_step.py` reads a STEP assembly with OpenCascade (`pip install cadquery-ocp trimesh`),
keeps every part in its assembled position, decimates meshes for the web, groups parts by tier and writes
`model_<id>.js`, the URDF and its meshes. `tools/export_parts.py` exports the team-designed parts
(STL + STEP) into `hardware/mechanical/`, and `tools/plates_to_dxf.py` makes the laser-cutting DXF files.

> The simulation meshes show the **whole** robot, including bought parts (motors, wheels, Raspberry Pi,
> sensors) as decimated visual shapes. Their original vendor CAD files are not redistributed; see
> [THIRD_PARTY.md](../THIRD_PARTY.md).
