#!/usr/bin/env python3
"""Dựng dữ liệu mô phỏng từ bản lắp ráp STEP (xuất từ SolidWorks).

Đọc cây lắp ráp, lưới hoá từng chi tiết tại đúng vị trí lắp, đổi sang hệ toạ độ robot
(x: phía trước, y: bên trái, z: lên trên, gốc ở tâm robot trên mặt sàn, đơn vị mm) rồi xuất:
  <out>/soccer_robot_model.json   dữ liệu cho trang web
  <out>/meshes/*.stl        lưới cho URDF (đơn vị m)
  <out>/soccer_robot.urdf
  <out>/soccer_robot_assembled_mm.stl

Dùng:  python build_from_step.py <file STEP> <thư mục xuất> [--id mecanum] [--title "tên hiển thị"] [--ball 59]
Cần:   pip install cadquery-ocp trimesh numpy fast-simplification
"""
import sys, os, json, base64, re
import numpy as np, trimesh
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorType
from OCP.TDF import TDF_Label
from OCP.collections import Sequence_TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.IFSelect import IFSelect_RetDone
from OCP.TopLoc import TopLoc_Location
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
from OCP.TopoDS import TopoDS
from OCP.BRep import BRep_Tool
from OCP.Quantity import Quantity_Color

import argparse
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--id', default='robot'); ap.add_argument('--title', default=''); ap.add_argument('--ball', type=float, default=59.0)
ARGS = ap.parse_args(); SRC, OUT = ARGS.src, ARGS.out

# ---------- đọc STEP ----------
doc = TDocStd_Document(TCollection_ExtendedString("doc"))
rd = STEPCAFControl_Reader(); rd.SetNameMode(True); rd.SetColorMode(True)
assert rd.ReadFile(SRC) == IFSelect_RetDone, 'không đọc được file STEP'
rd.Transfer(doc)
ST = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); CT = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())

def lname(l):
    n = TDataStd_Name()
    return n.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(), n) else ''
def lcolor(l):
    c = Quantity_Color()
    for t in (XCAFDoc_ColorType.XCAFDoc_ColorSurf, XCAFDoc_ColorType.XCAFDoc_ColorGen):
        if CT.GetColor_s(l, t, c): return '#%02x%02x%02x' % tuple(int(round(255 * v ** (1 / 2.2))) for v in (c.Red(), c.Green(), c.Blue()))
    return None
def resolve(l, loc):
    if ST.IsReference_s(l):
        ref = TDF_Label(); ST.GetReferredShape_s(l, ref)
        return ref, loc.Multiplied(ST.GetLocation_s(l)), lcolor(l) or lcolor(ref)
    return l, loc, lcolor(l)
def children(l, loc):
    seq = Sequence_TDF_Label(); ST.GetComponents_s(l, seq)
    return [resolve(seq.Value(i), loc) for i in range(1, seq.Length() + 1)]
def tess(label, loc, defl):
    shape = ST.GetShape_s(label).Moved(loc)
    BRepMesh_IncrementalMesh(shape, defl, False, 0.5, True)
    V, F, n0 = [], [], 0; ex = TopExp_Explorer(shape, TopAbs_FACE)
    while ex.More():
        face = TopoDS.Face(ex.Current()); fl = TopLoc_Location(); tri = BRep_Tool.Triangulation_s(face, fl)
        if tri is not None:
            T = fl.Transformation(); nn = tri.NbNodes()
            for i in range(1, nn + 1):
                p = tri.Node(i).Transformed(T); V.append((p.X(), p.Y(), p.Z()))
            rev = face.Orientation() == TopAbs_REVERSED
            for i in range(1, tri.NbTriangles() + 1):
                a, b, c = tri.Triangle(i).Get()
                F.append((n0 + a - 1, n0 + c - 1, n0 + b - 1) if rev else (n0 + a - 1, n0 + b - 1, n0 + c - 1))
            n0 += nn
        ex.Next()
    return trimesh.Trimesh(np.array(V), np.array(F), process=False) if F else None

fr = Sequence_TDF_Label(); ST.GetFreeShapes(fr)
root, rloc, _ = resolve(fr.Value(1), TopLoc_Location())

# ---------- phân loại chi tiết ----------
# (mẫu tên trong STEP, tên hiển thị, cụm, màu mặc định, độ mịn lưới mm, số mặt tối đa)
YEL, ACR, STEEL, ORG, DRK = '#f2c230', '#cfd6dc', '#9aa3ab', '#d98a2b', '#2b2e33'
RULES = [
 (r'^mica tang 1',        'Tấm mica tầng 1',            'Tầng 1', ACR, .3, 6000),
 (r'^khung robot',        'Tấm khung tầng 1',           'Tầng 1', ACR, .3, 6000),
 (r'^g.{1,3}tang c',      'Gân tăng cứng',              'Tầng 1', ACR, .3, 1500),
 (r'^tam che tang 1',     'Tấm che tầng 1',             'Tầng 1', YEL, .3, 6000),
 (r'^wall tang 2',        'Vách tầng 2',                'Tầng 2', YEL, .3, 12000),
 (r'^wall',               'Vách tầng 1',                'Tầng 1', YEL, .3, 6000),
 (r'Mecanum Wheel',       'Bánh mecanum',               'Truyền động', '#1b1c1f', .4, 9000),
 (r'^Wheel$',             'Bánh omni',                  'Truyền động', '#1b1c1f', .4, 9000),
 (r'^hexagon',            'Ốc vít M3',                  'Truyền động', STEEL, .5, 200),
 (r'ng co JGA25',         'Động cơ JGA25',              'Truyền động', STEEL, .4, 1500),
 (r'^g.{1,3}d.ng co',     'Gá động cơ',                 'Truyền động', '#7a6fd0', .3, 1500),
 (r'^n.i tr.c',           'Nối trục',                   'Truyền động', '#c9a227', .3, 800),
 (r'^solenoid',           'Solenoid sút bóng',          'Rê bóng và sút', '#c77b1e', .4, 3000),
 (r'^co c.u d.y',         'Cơ cấu đẩy bóng',            'Rê bóng và sút', ORG, .3, 2000),
 (r'^con lan',            'Con lăn rê bóng',            'Rê bóng và sút', '#c9a36b', .3, 3000),
 (r'^d. d.nh t',          'Gá đỡ con lăn',              'Rê bóng và sút', ORG, .3, 4000),
 (r'bi$',                 'Vòng bi',                    'Rê bóng và sút', STEEL, .3, 600),
 (r'^tr.c$',              'Trục con lăn',               'Rê bóng và sút', STEEL, .3, 400),
 (r'^k.p d.ng co',        'Kẹp động cơ rê bóng',        'Rê bóng và sút', ORG, .3, 1500),
 (r'^Belt',               'Đai răng',                   'Rê bóng và sút', DRK, .4, 1500),
 (r'^HTPT',               'Puli đai răng',              'Rê bóng và sút', STEEL, .3, 1500),
 (r'^khung tang 2',       'Tấm khung tầng 2',           'Tầng 2', ACR, .3, 6000),
 (r'^tang 2',             'Vách tầng 2',                'Tầng 2', YEL, .3, 12000),
 (r'^c.{1,2} d.ng',        'Cọc đồng',                   'Tầng 2', '#c9a227', .3, 300),
 (r'^d.nh t',             'Định tâm vách tầng 2',       'Tầng 2', ORG, .3, 800),
 (r'^Oled',               'Màn hình OLED',              'Điện tử', '#15171a', .4, 800),
 (r'^camera$',            'Camera',                     'Điện tử', '#34383d', .5, 3000),
 (r'^k.p c.m bi.n',       'Kẹp cảm biến siêu âm',       'Tầng 2', ORG, .3, 1500),
 (r'^hc-sr04',            'Cảm biến siêu âm HC-SR04',   'Điện tử', '#3a6ea5', .5, 2500),
 (r'^mach dieu khien',    'Mạch điều khiển STM32',      'Điện tử', '#1f7a4a', .6, 30000),
 (r'pin$',                'Pin',                        'Điện tử', '#3b6fb5', .4, 2000),
 (r'Raspberry',           'Raspberry Pi 4',             'Điện tử', '#2d8a57', .5, 12000),
 (r'^khung tang 3',       'Tấm khung tầng 3',           'Tầng 3', ACR, .3, 6000),
 (r'^camera bracket',     'Gá camera',                  'Tầng 3', '#3f7d4f', .3, 2000),
 (r'^thanh d. camera',    'Thanh đỡ camera',            'Tầng 3', '#34383d', .3, 1200),
 (r'^tang 4',             'Vỏ đầu (tầng 4)',            'Đầu', YEL, .3, 14000),
 (r'^eye',                'Mắt (màn hình)',             'Đầu', '#15171a', .3, 2500),
 (r'^n.p',                'Nắp mắt',                    'Đầu', '#5b6066', .3, 2500),
]
SPLIT = (r'^c.m d.ng co', r'^c.m r', r'^head', r'^hc-sr04$')     # cụm cần tách xuống chi tiết con
def rule(nm):
    for r in RULES:
        if re.search(r[0], nm): return r
    return None

items = []    # (rule, name_in_step, label, loc, step_color)
def collect(l, loc):
    for c, cl, col in children(l, loc):
        nm = lname(c)
        if ST.IsAssembly_s(c) and any(re.search(p, nm) for p in SPLIT): collect(c, cl); continue
        r = rule(nm)
        if r is None: print('  (chưa phân loại, bỏ qua):', repr(nm)); continue
        items.append((r, nm, c, cl, col))
collect(root, rloc)

# ---------- lưới hoá và đổi hệ toạ độ ----------
raw = []
for r, nm, c, cl, col in items:
    m = tess(c, cl, r[4])
    if m is None: continue
    m.merge_vertices()
    if len(m.faces) > r[5]:
        try: m = m.simplify_quadric_decimation(face_count=r[5])
        except Exception as e: print('  không rút gọn được', nm, e)
    raw.append((r, nm, m, col))
WHEEL_NAMES = ('Bánh mecanum', 'Bánh omni')
def cen(base): return np.mean([m.bounds.mean(0) for r, nm, m, col in raw if r[1] == base], axis=0)
allv = np.vstack([m.vertices for _, _, m, _ in raw])
ctr = cen('Tấm khung tầng 3')                                   # tấm tròn đầy đủ -> tâm robot
wz = np.mean([m.bounds.mean(0)[2] for r, nm, m, col in raw if r[1] in WHEEL_NAMES])
up = np.array([0, 0, 1.0 if wz < ctr[2] else -1.0])            # bánh nằm phía dưới
f = cen('Con lăn rê bóng') - ctr; f[2] = 0; f /= np.linalg.norm(f)   # con lăn nằm phía trước
left = np.cross(up, f)
Rm = np.array([f, left, up])
zg = (allv @ up).min()
A = np.eye(4); A[:3, :3] = Rm; A[:3, 3] = -Rm @ np.array([ctr[0], ctr[1], 0]) - [0, 0, zg]
print('tâm robot trong STEP: x=%.1f y=%.1f; hướng trước lệch %.1f độ so với trục x; trục lên: %sz' % (ctr[0], ctr[1], np.degrees(np.arctan2(f[1], f[0])), '+' if up[2] > 0 else '-'))
parts = []; count = {}
for r, nm, m, col in raw:
    m.apply_transform(A); m.fix_normals()
    c = m.bounds.mean(0)
    pos = ''
    if r[1] in WHEEL_NAMES + ('Động cơ JGA25', 'Gá động cơ', 'Nối trục') and abs(c[1]) > 25 and c[2] < 60:
        pos = (' trước' if c[0] > 0 else ' sau') + (' trái' if c[1] > 0 else ' phải')
    elif r[1] in ('Tấm che tầng 1', 'Vách tầng 1', 'Cảm biến siêu âm HC-SR04', 'Kẹp cảm biến siêu âm'):
        pos = ' ' + (('trước' if c[0] > 0 else 'sau') if abs(c[0]) > abs(c[1]) else ('trái' if c[1] > 0 else 'phải'))
    name = r[1] + pos; count[name] = count.get(name, 0) + 1
    if count[name] > 1: name += f' ({count[name]})'
    rad = np.hypot(c[0], c[1]); u = np.array([c[0], c[1], 0]) / max(rad, 1e-6)
    ex = u * (0.9 if rad > 70 else 0.25 if rad > 30 else 0) + [0, 0, (c[2] - 95) / 70]
    parts.append(dict(id=f'p{len(parts)}', name=name, base=r[1], group=r[2], color=col or r[3],
                      kind='acrylic' if r[3] == ACR else 'step', src=nm, mesh=m, explode=ex, c=c))

# khớp chuyển động
def movable(p, joint, kind, origin, yaw=0.0, **kw):
    m = p['mesh']; m.apply_translation(-np.array(origin))
    if yaw: m.apply_transform(trimesh.transformations.rotation_matrix(-np.radians(yaw), [0, 0, 1]))
    p['motion'] = dict(type=kind, origin=[float(v) for v in origin], yaw=float(yaw), joint=joint, **kw)
W = sorted([p for p in parts if p['base'] in WHEEL_NAMES], key=lambda p: (-np.sign(p['c'][0]), -p['c'][1]))   # trước-trái, trước-phải, sau-trái, sau-phải
assert len(W) == 4, 'cần đúng 4 bánh'
def axle(p):                                # trục bánh = hướng mỏng nhất của đám điểm, lấy chiều hướng ra ngoài
    v = p['mesh'].vertices - p['mesh'].vertices.mean(0); w, e = np.linalg.eigh(v.T @ v); a = e[:, 0]; a[2] = 0; a /= np.linalg.norm(a)
    return a if a @ p['c'] > 0 else -a
AX = [axle(p) for p in W]
MECANUM = all(abs(AX[0][:2] @ a[:2]) > 0.9 for a in AX)
LX = float(np.mean([abs(p['c'][0]) for p in W])); LY = float(np.mean([abs(p['c'][1]) for p in W]))
WR = float(np.mean([np.hypot(p['c'][0], p['c'][1]) for p in W]))
for i, p in enumerate(W):
    yaw = 0.0 if MECANUM else float(np.degrees(np.arctan2(AX[i][1], AX[i][0])) - 90)
    movable(p, f'wheel{i+1}', 'spin', [p['c'][0], p['c'][1], p['c'][2]], yaw, axis='y')
WHEEL_R = float(np.mean([(p['mesh'].bounds[1][2] - p['mesh'].bounds[0][2]) / 2 for p in W]))
for p in W: p['motion']['origin'][2] = WHEEL_R
rol = [p for p in parts if p['base'] in ('Con lăn rê bóng', 'Trục con lăn')]
ro = [p for p in rol if p['base'] == 'Con lăn rê bóng'][0]['c']
ROLLER = [float(ro[0]), 0.0, float(ro[2])]; ROLLER_R = float((rol[0]['mesh'].bounds[1][2] - rol[0]['mesh'].bounds[0][2]) / 2)
for p in rol: movable(p, 'roller', 'spin', origin=[ro[0], ro[1], ro[2]], axis='y')
kk = [p for p in parts if p['base'] == 'Cơ cấu đẩy bóng'][0]
KICK = [float(kk['mesh'].bounds[1][0]), float(kk['c'][1]), float(kk['c'][2])]
movable(kk, 'stick', 'slide', origin=KICK, axis='x', travel=25)
BALL_D = ARGS.ball
# động học ngược: w_i = (kx*vx + ky*vy + kw*W) / r  (m/s, rad/s)
# TRACTION: góc trục (độ) và hệ số tốc độ của quả cầu bám đường tương đương dùng trong URDF
if MECANUM:      # con lăn xếp chữ X nhìn từ trên
    K = [[1, -1, -(LX + LY) / 1000], [1, 1, (LX + LY) / 1000], [1, 1, -(LX + LY) / 1000], [1, -1, (LX + LY) / 1000]]
    TRACTION = [(-45.0 if k[1] < 0 else 45.0, 1 / np.sqrt(2)) for k in K]
    FORMULA = 'ω = (v<sub>x</sub> ∓ v<sub>y</sub> ∓ (a + b)·Ω) / r, với a = %.0f mm (nửa chiều dài cơ sở), b = %.0f mm (nửa vết bánh), r = %.1f mm' % (LX, LY, WHEEL_R)
else:            # bánh omni: hướng lăn d = trục × z
    K = []
    for a, p in zip(AX, W):
        d = np.array([a[1], -a[0]]); o = np.array(p['motion']['origin'][:2]) / 1000
        K.append([float(d[0]), float(d[1]), float(o[0] * d[1] - o[1] * d[0])])
    TRACTION = [(p['motion']['yaw'], 1.0) for p in W]
    FORMULA = 'ω<sub>i</sub> = (d<sub>i</sub>·v − R·Ω) / r, với d<sub>i</sub> là hướng lăn của bánh i, R = %.0f mm (tâm robot tới bánh), r = %.1f mm' % (WR, WHEEL_R)
WN = ['Trước trái', 'Trước phải', 'Sau trái', 'Sau phải']
print('kiểu bánh: %s, r=%.1f mm, nửa chiều dài cơ sở=%.1f, nửa vết bánh=%.1f, tâm->bánh=%.1f; con lăn x=%.1f z=%.1f r=%.1f; mép cơ cấu đẩy x=%.1f'
      % ('mecanum' if MECANUM else 'omni chữ X', WHEEL_R, LX, LY, WR, ROLLER[0], ROLLER[2], ROLLER_R, KICK[0]))
top = max(p['mesh'].bounds[1][2] + (p['motion']['origin'][2] if p.get('motion') else 0) for p in parts)
print('chiều cao tổng: %.1f mm, số chi tiết: %d, số mặt: %d' % (top, len(parts), sum(len(p['mesh'].faces) for p in parts)))

# ---------- xuất ----------
os.makedirs(OUT + '/meshes', exist_ok=True)
b64 = lambda a: base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
web = dict(id=ARGS.id, title=ARGS.title or os.path.basename(SRC), units='mm', source=os.path.basename(SRC), drive='mecanum' if MECANUM else 'omni', formula=FORMULA,
           ball_d=BALL_D, wheel_r=WHEEL_R, half_wheelbase=LX, half_track=LY, rpm_max=620,
           wheels=[dict(joint=f'wheel{i+1}', name=WN[i], k=K[i]) for i in range(4)],
           hold_x=KICK[0] + BALL_D / 2 + 1, body_r=116, height=top, parts=[])
for p in parts:
    m = p['mesh']; big = len(m.vertices) > 65535
    web['parts'].append(dict(id=p['id'], name=p['name'], group=p['group'], color=p['color'], kind=p['kind'], src=p['src'],
                             explode=np.round(p['explode'], 3).tolist(), motion=p.get('motion'), i32=big,
                             v=b64(np.round(m.vertices, 2).astype('<f4')), i=b64(m.faces.astype('<u4' if big else '<u2'))))
json.dump(web, open(OUT + '/model.json', 'w'), ensure_ascii=False)
json.dump(dict(id=ARGS.id, source=os.path.basename(SRC), drive=web['drive'], wheel_r=WHEEL_R / 1000, K=K, traction_scale=[t[1] for t in TRACTION],
               rpm_max=620, ball_r=BALL_D / 2000, ball_m=0.03, hold_x=web['hold_x'] / 1000), open(OUT + '/params.json', 'w'), indent=1)
def save(ms, name):
    m = trimesh.util.concatenate([x.copy() for x in ms]); m.apply_scale(0.001); m.export(f'{OUT}/meshes/{name}.stl')
static = [p['mesh'] for p in parts if not p.get('motion')]
save(static, 'chassis'); save([W[0]['mesh']], 'wheel'); save([p['mesh'] for p in rol], 'roller'); save([kk['mesh']], 'kicker')
trimesh.util.concatenate(static + [p['mesh'].copy().apply_transform(trimesh.transformations.translation_matrix(p['motion']['origin']) @ trimesh.transformations.rotation_matrix(np.radians(p['motion']['yaw']), [0, 0, 1])) for p in parts if p.get('motion')]).export(OUT + '/assembled_mm.stl')

# URDF: bánh nhìn thấy (wheelN) quay quanh trục của nó, không va chạm; khâu bám đường (tractionN) là quả cầu trơn theo trục của nó.
# Bánh omni: trục quả cầu trùng trục bánh. Bánh mecanum: trục lệch 45 độ, tốc độ nhân 1/sqrt(2). Không phải mô phỏng từng con lăn.
m_ = lambda v: f'{v/1000:.5f}'
L = ['<?xml version="1.0"?>', f'<!-- Sinh bởi build_from_step.py từ {os.path.basename(SRC)}. Khối lượng và quán tính là ước lượng. -->',
     '<robot name="vju_bcse_soccer_robot">', '  <material name="yellow"><color rgba="0.95 0.76 0.19 1"/></material>',
     '  <material name="dark"><color rgba="0.12 0.12 0.14 1"/></material>', '  <material name="wood"><color rgba="0.79 0.64 0.42 1"/></material>',
     '  <material name="orange"><color rgba="0.85 0.54 0.17 1"/></material>', '  <link name="base_link">',
     '    <inertial><origin xyz="0 0 0.09"/><mass value="1.1"/><inertia ixx="0.0075" iyy="0.0075" izz="0.0073" ixy="0" ixz="0" iyz="0"/></inertial>',
     '    <visual><geometry><mesh filename="meshes/chassis.stl"/></geometry><material name="yellow"/></visual>',
     f'    <collision><origin xyz="-0.012 0 0.118"/><geometry><cylinder radius="0.100" length="0.196"/></geometry></collision>',
     f'    <collision><origin xyz="{m_(ROLLER[0])} 0.052 {m_(ROLLER[2])}"/><geometry><box size="0.03 0.016 0.04"/></geometry></collision>',
     f'    <collision><origin xyz="{m_(ROLLER[0])} -0.052 {m_(ROLLER[2])}"/><geometry><box size="0.03 0.016 0.04"/></geometry></collision>', '  </link>']
for i, p in enumerate(W):
    o = p['motion']['origin']; yaw = np.radians(TRACTION[i][0]); wyaw = np.radians(p['motion']['yaw'])
    L += [f'  <link name="wheel{i+1}">', '    <inertial><mass value="0.04"/><inertia ixx="1.5e-5" iyy="2.5e-5" izz="1.5e-5" ixy="0" ixz="0" iyz="0"/></inertial>',
          '    <visual><geometry><mesh filename="meshes/wheel.stl"/></geometry><material name="dark"/></visual>', '  </link>',
          f'  <joint name="wheel{i+1}_joint" type="continuous"><parent link="base_link"/><child link="wheel{i+1}"/><origin xyz="{m_(o[0])} {m_(o[1])} {m_(o[2])}" rpy="0 0 {wyaw:.5f}"/><axis xyz="0 1 0"/></joint>',
          f'  <link name="traction{i+1}">', '    <inertial><mass value="0.02"/><inertia ixx="1e-5" iyy="1e-5" izz="1e-5" ixy="0" ixz="0" iyz="0"/></inertial>',
          f'    <collision><geometry><sphere radius="{m_(WHEEL_R)}"/></geometry></collision>', '  </link>',
          f'  <joint name="traction{i+1}_joint" type="continuous"><parent link="base_link"/><child link="traction{i+1}"/><origin xyz="{m_(o[0])} {m_(o[1])} {m_(o[2])}" rpy="0 0 {yaw:.5f}"/><axis xyz="0 1 0"/></joint>']
L += ['  <link name="roller">', '    <inertial><mass value="0.02"/><inertia ixx="1e-5" iyy="2e-6" izz="1e-5" ixy="0" ixz="0" iyz="0"/></inertial>',
      '    <visual><geometry><mesh filename="meshes/roller.stl"/></geometry><material name="wood"/></visual>',
      f'    <collision><origin rpy="1.5708 0 0"/><geometry><cylinder radius="{m_(ROLLER_R)}" length="0.085"/></geometry></collision>', '  </link>',
      f'  <joint name="roller_joint" type="continuous"><parent link="base_link"/><child link="roller"/><origin xyz="{m_(ROLLER[0])} 0 {m_(ROLLER[2])}"/><axis xyz="0 1 0"/></joint>',
      '  <link name="stick">', '    <inertial><mass value="0.03"/><inertia ixx="1e-5" iyy="1e-5" izz="1e-5" ixy="0" ixz="0" iyz="0"/></inertial>',
      '    <visual><geometry><mesh filename="meshes/kicker.stl"/></geometry><material name="orange"/></visual>',
      '    <collision><origin xyz="-0.005 0 0"/><geometry><box size="0.01 0.07 0.026"/></geometry></collision>', '  </link>',
      f'  <joint name="stick_joint" type="prismatic"><parent link="base_link"/><child link="stick"/><origin xyz="{m_(KICK[0])} {m_(KICK[1])} {m_(KICK[2])}"/><axis xyz="1 0 0"/>',
      '    <limit lower="0" upper="0.03" effort="40" velocity="4"/></joint>', '</robot>']
open(OUT + '/soccer_robot.urdf', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('json %.2f MB' % (os.path.getsize(OUT + '/model.json') / 1e6))
