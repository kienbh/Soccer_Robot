#!/usr/bin/env python3
"""Make laser-cutting DXF outlines from flat plate STL files.

Cuts each plate at half its thickness (along its thinnest axis) and writes the outer outline
and every hole as closed polylines, 1:1 in millimetres.

    pip install trimesh ezdxf shapely networkx
    python tools/plates_to_dxf.py hardware/mechanical/omni        # every part with "process": "laser"
"""
import json
import os
import sys

import ezdxf
import numpy as np
import trimesh


def plate_to_dxf(stl_path: str, dxf_path: str) -> int:
    mesh = trimesh.load(stl_path, force="mesh")
    ext = mesh.bounds[1] - mesh.bounds[0]
    axis = int(np.argmin(ext))                       # thinnest direction = plate normal
    normal = np.eye(3)[axis]
    origin = mesh.bounds[0] + ext / 2
    section = mesh.section(plane_origin=origin, plane_normal=normal)
    if section is None:
        raise RuntimeError(f"no section through {stl_path}")
    planar, _ = section.to_2D()
    doc = ezdxf.new("R2010", setup=True)
    doc.units = ezdxf.units.MM
    msp = doc.modelspace()
    n = 0
    for loop in planar.discrete:
        pts = [tuple(p) for p in loop]
        msp.add_lwpolyline(pts, close=True)
        n += 1
    doc.saveas(dxf_path)
    return n


def main(folder: str) -> None:
    manifest = json.load(open(os.path.join(folder, "manifest.json"), encoding="utf-8"))
    os.makedirs(os.path.join(folder, "dxf"), exist_ok=True)
    for part in manifest:
        if part.get("process") != "laser":
            continue
        stl = os.path.join(folder, "stl", part["file"] + ".stl")
        out = os.path.join(folder, "dxf", part["file"] + ".dxf")
        print(f"{part['file']:24s} {plate_to_dxf(stl, out):3d} closed contours -> {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "hardware/mechanical/omni")
