#!/usr/bin/env python3
"""Physics simulation of the VJU-BCSE Soccer Robot in PyBullet.

  python run_pybullet.py --model omni             # opens a window; arrow keys drive, Z/X turn, Space kicks
  python run_pybullet.py --model mecanum --test   # headless: prints commanded vs measured velocity

Builds live in ../urdf/<build>/ (soccer_robot.urdf, params.json, meshes/).

Omni and mecanum rollers are not simulated one by one. Each wheel has two links in the URDF:
  wheelN     the visible wheel, spinning at w, no collision;
  tractionN  a contact sphere that is slippery along its own axis. Omni: axis = wheel axle, speed w.
             Mecanum: axis rotated 45 degrees, speed w/sqrt(2).
This is kinematically equivalent to the real wheel (DeepSoccer reports that small simulated rollers
jam on high-friction floors, so we avoid simulating them directly).
"""
import os, sys, math, time, json, argparse
import pybullet as p

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument('--model', default='omni', choices=sorted(d for d in os.listdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'urdf')))); ap.add_argument('--test', action='store_true')
ARGS = ap.parse_args()
MDIR = os.path.join(HERE, '..', 'urdf', ARGS.model)
URDF = os.path.join(MDIR, 'soccer_robot.urdf')
P = json.load(open(os.path.join(MDIR, 'params.json'), encoding='utf-8'))
RW, K, TS, RPM_MAX = P['wheel_r'], P['K'], P['traction_scale'], P['rpm_max']
BALL_R, BALL_M, HOLD_X = P['ball_r'], P['ball_m'], P['hold_x']     # wheel order: front-left, front-right, rear-left, rear-right

def wheel_rates(vx, vy, w):
    """Inverse kinematics: body velocity (m/s, rad/s) -> four wheel rates (rad/s)."""
    out = [(kx * vx + ky * vy + kw * w) / RW for kx, ky, kw in K]
    k = max(abs(o) for o in out) * 60 / (2 * math.pi) / RPM_MAX
    return [o / k for o in out] if k > 1 else out

class Sim:
    def __init__(self, gui):
        p.connect(p.GUI if gui else p.DIRECT)
        p.setGravity(0, 0, -9.81); p.setTimeStep(1 / 240)
        plane = p.createMultiBody(0, p.createCollisionShape(p.GEOM_PLANE))
        p.changeDynamics(plane, -1, lateralFriction=1.0)
        self.robot = p.loadURDF(URDF, [0, 0, 0.002])
        self.j = {p.getJointInfo(self.robot, i)[1].decode(): i for i in range(p.getNumJoints(self.robot))}
        self.wheels = [self.j[f'wheel{i}_joint'] for i in (1, 2, 3, 4)]
        self.traction = [self.j[f'traction{i}_joint'] for i in (1, 2, 3, 4)]
        for t in self.traction:   # the sphere axis is local y -> almost frictionless along y
            p.changeDynamics(self.robot, t, lateralFriction=1.0, anisotropicFriction=[1, 0.002, 1], rollingFriction=0, spinningFriction=0)
        p.changeDynamics(self.robot, self.j['roller_joint'], lateralFriction=1.5)
        ball_c = p.createCollisionShape(p.GEOM_SPHERE, radius=BALL_R)
        ball_v = p.createVisualShape(p.GEOM_SPHERE, radius=BALL_R, rgbaColor=[.95, .95, .92, 1])
        self.ball = p.createMultiBody(BALL_M, ball_c, ball_v, [0.4, 0, BALL_R])
        p.changeDynamics(self.ball, -1, lateralFriction=0.6, rollingFriction=0.0006, restitution=0.4, linearDamping=0.05)
        self.drive(0, 0, 0); self.roller(False); self.kick(False)

    def drive(self, vx, vy, w):
        for j, t, sc, v in zip(self.wheels, self.traction, TS, wheel_rates(vx, vy, w)):
            p.setJointMotorControl2(self.robot, j, p.VELOCITY_CONTROL, targetVelocity=v, force=0.05)
            p.setJointMotorControl2(self.robot, t, p.VELOCITY_CONTROL, targetVelocity=v * sc, force=0.25)

    def roller(self, on):
        p.setJointMotorControl2(self.robot, self.j['roller_joint'], p.VELOCITY_CONTROL, targetVelocity=-60 if on else 0, force=0.02)

    def kick(self, out):
        p.setJointMotorControl2(self.robot, self.j['stick_joint'], p.POSITION_CONTROL, targetPosition=0.03 if out else 0, force=40 if out else 5, maxVelocity=4)

    def body_vel(self):
        (lv, av), (_, q) = p.getBaseVelocity(self.robot), p.getBasePositionAndOrientation(self.robot)
        yaw = p.getEulerFromQuaternion(q)[2]; c, s = math.cos(yaw), math.sin(yaw)
        return c * lv[0] + s * lv[1], -s * lv[0] + c * lv[1], av[2]

    def run(self, seconds, realtime=False):
        for _ in range(int(seconds * 240)):
            p.stepSimulation()
            if realtime: time.sleep(1 / 240)

def test():
    s = Sim(False); s.run(0.5)
    print('build:', P['id'], '| drive:', P['drive'])
    print('command (vx, vy, w)     ->  measured (vx, vy, w)')
    for cmd in ((0.5, 0, 0), (0, 0.5, 0), (0, 0, 2.0), (0.35, 0.35, 0), (0.3, 0, 1.5)):
        s.drive(*cmd); s.run(1.5); v = s.body_vel()
        print(f'  {cmd[0]:5.2f} {cmd[1]:5.2f} {cmd[2]:5.2f}      ->  {v[0]:5.2f} {v[1]:5.2f} {v[2]:5.2f}')
        s.drive(0, 0, 0); s.run(0.7)
    # put the ball in front of the dribbler, push it, then kick
    pos, q = p.getBasePositionAndOrientation(s.robot); yaw = p.getEulerFromQuaternion(q)[2]
    p.resetBasePositionAndOrientation(s.ball, [pos[0] + (HOLD_X + 0.08) * math.cos(yaw), pos[1] + (HOLD_X + 0.08) * math.sin(yaw), BALL_R], [0, 0, 0, 1])
    p.resetBaseVelocity(s.ball, [0, 0, 0], [0, 0, 0])
    s.roller(True); s.drive(0.3, 0, 0); s.run(0.8)          # drive forward while holding the ball
    bp = p.getBasePositionAndOrientation(s.ball)[0]; rp = p.getBasePositionAndOrientation(s.robot)[0]
    print(f'ball distance from robot centre while dribbling: {math.dist(bp[:2], rp[:2])*1000:.0f} mm')
    s.kick(True); vmax = 0
    for _ in range(60):
        p.stepSimulation(); v = p.getBaseVelocity(s.ball)[0]; vmax = max(vmax, math.hypot(v[0], v[1]))
    s.kick(False); print(f'peak ball speed after the kick: {vmax:.2f} m/s')

def gui():
    s = Sim(True); K = p.B3G_UP_ARROW, p.B3G_DOWN_ARROW, p.B3G_LEFT_ARROW, p.B3G_RIGHT_ARROW
    p.resetDebugVisualizerCamera(1.2, 40, -35, [0, 0, 0]); roll = True; s.roller(True)
    print('Arrows: move · Z/X: turn · Space: kick · R: dribbler')
    while p.isConnected():
        k = p.getKeyboardEvents(); d = lambda c: 1 if k.get(c, 0) & p.KEY_IS_DOWN else 0
        s.drive(0.6 * (d(K[0]) - d(K[1])), 0.6 * (d(K[2]) - d(K[3])), 3.0 * (d(ord('z')) - d(ord('x'))))
        s.kick(bool(d(ord(' '))))
        if k.get(ord('r'), 0) & p.KEY_WAS_TRIGGERED: roll = not roll; s.roller(roll)
        p.stepSimulation(); time.sleep(1 / 240)

if __name__ == '__main__':
    test() if ARGS.test else gui()
