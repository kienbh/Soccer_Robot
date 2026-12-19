# Roadmap: from remote control to an autonomous team

The platform is finished at **Level 1**: a robot you can build, drive, dribble and kick with,
plus a simulator that matches it. Each next level adds one capability on top of the same hardware,
so a class, a club or a thesis can pick up where the last one stopped.

```mermaid
flowchart LR
  L0["L0 · Simulate<br/>web + PyBullet"] --> L1["L1 · Teleop<br/>gamepad, dribble, kick"]
  L1 --> L2["L2 · Chase the ball<br/>colour vision"]
  L2 --> L3["L3 · Know where I am<br/>encoders + IMU + field lines"]
  L3 --> L4["L4 · Play alone<br/>score, avoid, defend"]
  L4 --> L5["L5 · Play as a team<br/>Wi-Fi, roles, passing"]
  L5 --> L6["L6 · Learn<br/>RL in sim → real"]
```

| Level | Goal | What to add | Starting point in this repo | Good for |
|---|---|---|---|---|
| **L0** ✅ | Try it with no hardware | – | `simulation/` | first lab, outreach |
| **L1** ✅ | Drive, dribble, kick | gamepad | `soccerbot.teleop`, firmware | workshops, booth demos |
| **L2** 🟡 | Find the ball, catch it, shoot | camera | `soccerbot.vision`, `behaviors/chase.py`, `examples/chase_ball.py` | intro robotics / CV course |
| **L3** | Know its pose on the field | wheel encoders (JGA25 with Hall encoder), IMU (MPU-6050 / BNO055), field-line or goal-colour detection | add encoder counts to `$?`, a particle filter in `host/` | estimation / control course |
| **L4** | Play a full game alone | goal detection, obstacle avoidance from the 4 sonars, a behaviour tree | `behaviors/` | capstone project |
| **L5** | Play as a team | ESP32 / Pi Wi-Fi, a referee box, roles (striker, defender, goalie), passing | multi-robot scenes already exist in the web sim | multi-agent systems |
| **L6** | Learn skills | reinforcement learning in PyBullet / Isaac Sim, sim-to-real transfer, YOLO on a Jetson | `simulation/urdf/`, `run_pybullet.py` | research, theses |

✅ done · 🟡 code ready, needs tuning on the real robot

## Dribbling and reinforcement learning

**Today:** the robot drives very smoothly with a gamepad and kicks well. The weak point is **catching the
ball**: grip changes with the roller's rubber and the floor, and the robot's momentum knocks the ball away
before the roller can pull it in (details in [principles](principles.md#2-dribbler-backspin-keeps-the-ball)).

That is the kind of skill that is hard to hand-tune and well suited to **reinforcement learning (RL)**:
the policy must learn *when to accelerate, when to brake, from which angle to arrive and when to spin the
roller*, and it must work on many floors. Plan:

1. **Simulator.** Import `simulation/urdf/omni/soccer_robot.urdf` into **NVIDIA Isaac Sim / Isaac Lab**
   (GPU, thousands of robots in parallel) or **MuJoCo** (CPU, light, easy to install, reads URDF).
   PyBullet stays for quick checks.
2. **Model the dribbler honestly.** Roller as a driven cylinder with tunable friction; ball with tunable
   mass, restitution and rolling friction; robot–ball contact with restitution.
3. **Measure the real robot** to calibrate: how far the ball rebounds after a hit at known speed, roller
   grip on each floor, the robot's real top speed and acceleration.
4. **Task 1 – capture:** start at random poses, reward holding the ball for 1 s; penalise ball speed away
   from the robot at contact. Observations: ball position and velocity in the robot frame, robot velocity,
   roller state. Actions: `vx, vy, w, dribbler`.
5. **Domain randomisation:** friction, restitution, ball mass, motor strength, sensor noise and delay –
   so the policy survives the move to the real floor (sim-to-real).
6. **Task 2 – capture, turn and kick** towards the goal; **Task 3 – 1 v 1**.
7. **Deploy:** export the policy (ONNX) and run it on the Pi or Jetson through `soccerbot`, sending the
   same `$V vx vy w` commands the gamepad sends today.

A hand-written baseline to beat: approach fast, brake to a fixed speed inside a radius, roller on before
contact (`behaviors/chase.py`).

## Concrete next tasks

Good first issues for students:

- [ ] **Dribbler test bench:** measure how far the ball rebounds after impact at 0.2 / 0.4 / 0.6 m/s with different roller sleeves and floors.
- [ ] **Approach profile:** add a braking zone to `chase.py` (speed as a function of ball distance) and measure the capture rate.
- [ ] **MuJoCo model:** load the URDF in MuJoCo, add the ball and a driven roller, reproduce the rebound measured on the bench.
- [ ] **Isaac Lab task:** a parallel RL environment for ball capture with domain randomisation.
- [ ] **Encoders:** wire JGA25 Hall encoders, count them in the firmware, report wheel speeds in `$?`, add a PID speed loop.
- [ ] **IMU heading:** read a BNO055 on the I²C header, hold the heading while strafing.
- [ ] **Goal detector:** find the yellow / blue goal in the camera image, aim before kicking.
- [ ] **Ball-in-mouth sensor:** IR break-beam or a light sensor behind the roller.
- [ ] **Wireless control:** ESP32 BLE gamepad or Wi-Fi UDP, with the same `$` protocol.
- [ ] **ROS 2 bridge:** a `cmd_vel` → `$V` node and a `robot_state_publisher` for the URDF.
- [ ] **Gym environment:** wrap `run_pybullet.py` as a Gymnasium env for chase-and-kick.
- [ ] **KiCad release:** publish the control-shield sources and Gerbers.
- [ ] **AprilTag localisation:** tags on the goals and field corners, pose from one camera frame.
- [ ] **Block programming:** a Blockly page in the web app that generates `soccerbot` calls, for younger students.
- [ ] **Lesson pack:** one lab sheet per level (L0–L4) with goals, steps and a check-off rubric.

## Ideas borrowed from educational kits

Commercial kits such as UBTECH's **UGOT** show what makes a robot fun to learn with: a first-person
camera view in a phone app, visual tag recognition, drag-and-drop programming and a curriculum that
builds level by level. The Soccer Robot already streams its camera into the [web app](control-app.md);
tags, block programming and lesson packs are on the task list above – all open source and on hardware
you can build yourself.

## Where this goes

RoboCup Junior Soccer and RoboCup Small-Size League robots use the same ingredients – omni
drive, a dribbler, a kicker and vision – so skills learned here transfer directly. The aim is a
platform any university or high school in Vietnam and beyond can build for the cost of a few
textbooks, then improve and share back.
