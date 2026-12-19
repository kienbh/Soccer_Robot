#!/usr/bin/env python3
"""Xuất từng chi tiết do nhóm tự thiết kế từ bản lắp ráp STEP thành STL (để in) và STEP (để sửa).

Linh kiện thương mại / thư viện (motor, bánh xe, Raspberry Pi, cảm biến, ốc vít, puli...) bị loại
theo danh sách mẫu tên THIRD_PARTY, vì không thuộc quyền của nhóm để cấp phép MIT.

Dùng: python export_parts.py <assembly.STEP> <thư mục xuất> [--list]
"""
import sys, os, re, json, unicodedata
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_Label, TDF_Tool
from OCP.TCollection import TCollection_AsciiString
from OCP.collections import Sequence_TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.IFSelect import IFSelect_RetDone
from OCP.TopLoc import TopLoc_Location
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.Interface import Interface_Static
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Compound

SRC, OUT = sys.argv[1], sys.argv[2]
LIST = '--list' in sys.argv
# Chi tiết do nhóm thiết kế: (mẫu tên trong CAD, tên file, mô tả, cách gia công). Mọi chi tiết khác bị loại.
OWN = [
 (r'^khung robot', 'plate-1-base', 'Tier-1 base plate (motors, battery)', 'laser'),
 (r'^mica tang 1', 'plate-1-base', 'Tier-1 base plate (motors, battery)', 'laser'),
 (r'^khung tang 2', 'plate-2-middle', 'Tier-2 plate (electronics)', 'laser'),
 (r'^khung tang 3', 'plate-3-top', 'Tier-3 plate (computer, camera)', 'laser'),
 (r'^g.{1,4}tang c', 'plate-stiffener', 'Stiffener plate under tier 1', 'laser'),
 (r'^wall tang 2|^tang 2', 'shell-tier-2', 'Tier-2 shell ring', 'print'),
 (r'^wall3$', 'shell-tier-1-c', 'Tier-1 shell, right section', 'print'),
 (r'^wall2$', 'shell-tier-1-b', 'Tier-1 shell, left section', 'print'),
 (r'^wall$', 'shell-tier-1-a', 'Tier-1 shell, rear section', 'print'),
 (r'^tam che tang 1', 'shell-tier-1-cover', 'Tier-1 shell cover', 'print'),
 (r'^tang 4|^mu', 'top-cap', 'Top cap / head shell', 'print'),
 (r'^con lan', 'dribbler-roller', 'Dribbler roller', 'print'),
 (r'^d.{1,3} d.{1,3}nh t', 'dribbler-frame', 'Dribbler frame (roller + motor mount)', 'print'),
 (r'^d.{1,3}nh t', 'shell-alignment-clip', 'Alignment clip between tier-2 shell and plate', 'print'),
 (r'^co c.{1,3}u d.{1,3}y', 'kicker-plate', 'Kicker plate on the solenoid plunger', 'print'),
 (r'^k.{1,3}p c.{1,3}m bi', 'sonar-bracket', 'HC-SR04 / SRF05 bracket', 'print'),
 (r'^camera bracket', 'camera-bracket', 'Camera bracket', 'print'),
 (r'^thanh d.{1,3} camera', 'camera-mast', 'Camera mast', 'print'),
 (r'^g.{1,3} d.{1,3}ng co', 'motor-mount', 'Drive motor mount', 'print'),
 (r'^n.{1,3}i tr.{1,3}c', 'wheel-coupler', 'Motor shaft to wheel coupler', 'print'),
 (r'^k.{1,3}p d.{1,3}ng co', 'dribbler-motor-clamp', 'Dribbler motor clamp', 'print'),
 (r'^eye', 'eye-bezel', 'Eye display bezel', 'print'),
 (r'^n.{1,3}p$', 'eye-cover', 'Eye display cover', 'print'),
]
SKIP_ASM = [r'^camera$', r'raspberry', r'hc-sr04', r'mach dieu khien', r'jetbot']
ASM_INTO = True

doc = TDocStd_Document(TCollection_ExtendedString("d"))
rd = STEPCAFControl_Reader(); rd.SetNameMode(True)
assert rd.ReadFile(SRC) == IFSelect_RetDone
rd.Transfer(doc)
ST = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def nm(l):
    n = TDataStd_Name(); return n.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(), n) else ''
def resolve(l):
    if ST.IsReference_s(l):
        r = TDF_Label(); ST.GetReferredShape_s(l, r); return r, ST.GetLocation_s(l)
    return l, TopLoc_Location()
def kids(l):
    s = Sequence_TDF_Label(); ST.GetComponents_s(l, s); return [s.Value(i) for i in range(1, s.Length() + 1)]
def slug(s):
    s = unicodedata.normalize('NFKD', s.replace('đ', 'd').replace('Đ', 'D'))
    s = ''.join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-') or 'part'

fr = Sequence_TDF_Label(); ST.GetFreeShapes(fr); root = fr.Value(1)
own = {}          # entry -> dict(name, label, count, placements)
skipped = {}
def rule(n):
    for r in OWN:
        if re.search(r[0], n, re.I): return r
def walk(l, loc, path):
    for c in kids(l):
        ref, cl = resolve(c); n = nm(ref) or nm(c); L = loc.Multiplied(cl)
        if ST.IsAssembly_s(ref):
            if any(re.search(p, n, re.I) for p in SKIP_ASM): skipped[n] = skipped.get(n, 0) + 1; continue
            walk(ref, L, path + [n]); continue
        r = rule(n)
        if not r: skipped[n] = skipped.get(n, 0) + 1; continue
        es = TCollection_AsciiString(); TDF_Tool.Entry_s(ref, es); key = es.ToCString()
        e = own.setdefault(key, dict(name=n, rule=r, label=ref, count=0, locs=[], path='/'.join(path)))
        e['count'] += 1; e['locs'].append(L)
walk(root, TopLoc_Location(), [])
print('own parts:', len(own)); [print(f"  {e['count']}x {e['rule'][1]:22} <- {e['name']!r}") for e in own.values()]
print('skipped (third-party):'); [print(f'  {v}x {k!r}') for k, v in skipped.items()]
if LIST: sys.exit()
os.makedirs(OUT + '/stl', exist_ok=True); os.makedirs(OUT + '/step', exist_ok=True)
Interface_Static.SetCVal_s("write.step.unit", "MM"); Interface_Static.SetCVal_s("write.step.schema", "AP214IS")
manifest, used = [], {}
B = BRep_Builder(); comp = TopoDS_Compound(); B.MakeCompound(comp)
for e in own.values():
    shp = ST.GetShape_s(e['label']); base = e['rule'][1]; used[base] = used.get(base, 0) + 1
    if used[base] > 1: base += f'-{used[base]}'
    bb = Bnd_Box(); BRepBndLib.Add_s(shp, bb); a, b = bb.CornerMin(), bb.CornerMax(); size = [round(b.X() - a.X(), 1), round(b.Y() - a.Y(), 1), round(b.Z() - a.Z(), 1)]
    BRepMesh_IncrementalMesh(shp, 0.03, False, 0.25, True)
    w = StlAPI_Writer(); w.Write(shp, f"{OUT}/stl/{base}.stl")
    import trimesh as _t; _m = _t.load(f"{OUT}/stl/{base}.stl", force='mesh'); _m.merge_vertices(); _m.export(f"{OUT}/stl/{base}.stl")
    sw = STEPControl_Writer(); sw.Transfer(shp, STEPControl_AsIs); sw.Write(f"{OUT}/step/{base}.step")
    for L in e['locs']: B.Add(comp, shp.Moved(L))
    manifest.append(dict(file=base, description=e['rule'][2], process=e['rule'][3], quantity=e['count'], size_mm=size))
sw = STEPControl_Writer(); sw.Transfer(comp, STEPControl_AsIs); sw.Write(f"{OUT}/assembly-own-parts.step")
json.dump(manifest, open(f'{OUT}/manifest.json', 'w'), ensure_ascii=False, indent=1)
print('written', len(manifest))
