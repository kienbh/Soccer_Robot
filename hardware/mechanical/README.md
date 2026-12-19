# Mechanical design

<p align="center">
  <img src="../../media/render-robot.png" width="45%" alt="The omni robot, rendered from the CAD assembly">
  <img src="../../media/render-exploded.png" width="45%" alt="Exploded view of the four tiers">
</p>
<p align="center"><sub>Rendered from the team's CAD · rotate it yourself in the <a href="https://kienbh.github.io/Soccer_Robot/">3D simulator</a></sub></p>

Every part the team designed, exported from the SolidWorks assemblies in its **assembled position**:
STL for printing, STEP for editing in any CAD tool, DXF outlines for the laser-cut plates.
Bought parts (motors, wheels, pulleys, bearings, electronics, screws) are listed in the [BOM](../../bom/).

> ⚠️ **Separate designs – do not mix their parts.** Each version was designed on its own,
> **3D-printed parts and laser-cut plates alike**: parts with the same role have different sizes and
> holes. Every file name therefore starts with its version code.

| | **Version 1 · Omni X** (`OX-`) ⭐ recommended | **Version 2 · Dec 2026** (`V2-`) | Mecanum variant (`MC-`) |
|---|---|---|---|
| Folder | [`omni/`](omni/) | [`v2/`](v2/) | [`mecanum/`](mecanum/) |
| Wheels | 4 omni wheels at 45° (X) | see version notes | 4 mecanum wheels, car-style |
| Laser-cut plates | 4 (base 218.8 × 218.8, middle, top, stiffener) | 3 acrylic sheets | 3 (base 230 × 221, middle, top) |
| 3D-printed parts | 14 designs, 23 pieces | 9 designs, 13 pieces | 16 designs, 25 pieces (incl. eye-display bezel) |
| Source | exported from the STEP assembly | the team's print set, STL + DXF (no STEP yet) | exported from the STEP assembly |
| Firmware · simulator | default (`DRIVE_OMNI`) · yes | – | `-D DRIVE_MECANUM` · not yet |
| Status | **drives smoothest, fully tested – start here** | newer redesign of shells, plates and ball centring | variant |

Old team print sets (as printed, Vietnamese file names) stay in [`archive/`](archive/) (2024-09, 2025-03) for reference.

`OX-assembly-own-parts.step` / `MC-assembly-own-parts.step` in each folder holds all of the team's parts in place, so you can open
the robot in FreeCAD, Fusion 360, Onshape or SolidWorks and design your own version on top of it.
`manifest.json` lists every part with its process, quantity and size, for scripts and the BOM.

## How the robot is stacked

```
 tier 4   top cap (camera window, vents)               3D print
 tier 3   plate 3 – Raspberry Pi / Jetson, camera      laser-cut acrylic
 tier 2   plate 2 – control shield / drivers, sonars   laser-cut acrylic + printed shell ring
 tier 1   plate 1 – 4 motors, battery, dribbler,       laser-cut acrylic + 3 printed shell sections
          kicker solenoid
```

<p align="center">
  <img src="../../media/photos/tier-1-motors.jpg" width="32%" alt="Four drive motors in their printed mounts">
  <img src="../../media/photos/option-a-uno-3x-l298n.jpg" width="32%" alt="Dribbler, Arduino and L298N drivers on a plate">
  <img src="../../media/photos/jetson-on-tier-3.jpg" width="32%" alt="Jetson, battery and terminal block on the top plate">
</p>
<p align="center"><sub>Real build: drive motors in their mounts · dribbler with the module electronics · computer and battery on top</sub></p>

Tiers are held by M3 brass standoffs; the printed shells clip around the plates.

## Printing

Recommended starting settings (FDM, 0.4 mm nozzle). Tune for your printer.

| Part group | Material | Layer | Walls | Infill | Supports |
|---|---|---|---|---|---|
| Shells, top cap | PLA / PLA+ | 0.2 mm | 3 | 15 % | yes, for vents and the camera window |
| Motor mounts, wheel couplers, dribbler frame, kicker plate | PETG or PLA+ | 0.16–0.2 mm | 4 | 50–100 % | as needed |
| Dribbler roller | PLA core, then a rubber sleeve or TPU print | 0.2 mm | 4 | 40 % | no |

* STL files keep their **assembled orientation**: lay each part flat on its largest face in your slicer.
* Sonar brackets: print one per ultrasonic sensor (up to 4); the archive also has a low-profile version.
* Wheel couplers carry all the torque: print them solid, check the D-shaft fit, add a set screw.
* Print shells in the team colour – the photos use bright yellow PLA.

## Laser cutting

Plates are **3 mm acrylic** (mica). DXF files are 1 : 1 in millimetres, outer outline plus all holes.
Cut a test hole first: M3 holes should take a screw without force.

## Version 1 · Omni X parts (`OX-`, recommended)

<p align="center"><img src="omni/parts-overview.jpg" width="100%" alt="All team-designed parts of the omni build"></p>

<p align="center"><img src="omni/plates-dxf.png" width="100%" alt="Laser-cut plates of the omni build, from the DXF files"></p>

Click any STL link: GitHub shows it as an interactive 3D view you can rotate in the browser.

| Preview | Part | Qty | Process | Size (mm) | Files |
|---|---|---|---|---|---|
| <img src="omni/preview/OX-plate-1-base.jpg" width="120" alt="plate-1-base"> | **OX-plate-1-base** – Tier-1 base plate (motors, battery) | 1 | laser-cut 3 mm acrylic | 218.8 × 218.8 × 3 | [STL](omni/stl/OX-plate-1-base.stl) · [STEP](omni/step/OX-plate-1-base.step) · [DXF](omni/dxf/OX-plate-1-base.dxf) |
| <img src="omni/preview/OX-plate-2-middle.jpg" width="120" alt="plate-2-middle"> | **OX-plate-2-middle** – Tier-2 plate (electronics) | 1 | laser-cut 3 mm acrylic | 229.8 × 230 × 3 | [STL](omni/stl/OX-plate-2-middle.stl) · [STEP](omni/step/OX-plate-2-middle.step) · [DXF](omni/dxf/OX-plate-2-middle.dxf) |
| <img src="omni/preview/OX-plate-3-top.jpg" width="120" alt="plate-3-top"> | **OX-plate-3-top** – Tier-3 plate (computer, camera) | 1 | laser-cut 3 mm acrylic | 230 × 230 × 3 | [STL](omni/stl/OX-plate-3-top.stl) · [STEP](omni/step/OX-plate-3-top.step) · [DXF](omni/dxf/OX-plate-3-top.dxf) |
| <img src="omni/preview/OX-plate-stiffener.jpg" width="120" alt="plate-stiffener"> | **OX-plate-stiffener** – Stiffener plate under tier 1 | 1 | laser-cut 3 mm acrylic | 200 × 150 × 3 | [STL](omni/stl/OX-plate-stiffener.stl) · [STEP](omni/step/OX-plate-stiffener.step) · [DXF](omni/dxf/OX-plate-stiffener.dxf) |
| <img src="omni/preview/OX-camera-bracket.jpg" width="120" alt="camera-bracket"> | **OX-camera-bracket** – Camera bracket | 1 | 3D print | 24.7 × 65.6 × 37 | [STL](omni/stl/OX-camera-bracket.stl) · [STEP](omni/step/OX-camera-bracket.step) |
| <img src="omni/preview/OX-dribbler-frame.jpg" width="120" alt="dribbler-frame"> | **OX-dribbler-frame** – Dribbler frame (roller + motor mount) | 1 | 3D print | 112 × 35 × 100 | [STL](omni/stl/OX-dribbler-frame.stl) · [STEP](omni/step/OX-dribbler-frame.step) |
| <img src="omni/preview/OX-dribbler-motor-clamp.jpg" width="120" alt="dribbler-motor-clamp"> | **OX-dribbler-motor-clamp** – Dribbler motor clamp | 1 | 3D print | 54.5 × 27.8 × 25 | [STL](omni/stl/OX-dribbler-motor-clamp.stl) · [STEP](omni/step/OX-dribbler-motor-clamp.step) |
| <img src="omni/preview/OX-dribbler-roller.jpg" width="120" alt="dribbler-roller"> | **OX-dribbler-roller** – Dribbler roller | 1 | 3D print | 87.8 × 27.3 × 27.3 | [STL](omni/stl/OX-dribbler-roller.stl) · [STEP](omni/step/OX-dribbler-roller.step) |
| <img src="omni/preview/OX-kicker-plate.jpg" width="120" alt="kicker-plate"> | **OX-kicker-plate** – Kicker plate on the solenoid plunger | 1 | 3D print | 75.8 × 73.5 × 28 | [STL](omni/stl/OX-kicker-plate.stl) · [STEP](omni/step/OX-kicker-plate.step) |
| <img src="omni/preview/OX-motor-mount.jpg" width="120" alt="motor-mount"> | **OX-motor-mount** – Drive motor mount | 4 | 3D print | 32.5 × 33 × 26.5 | [STL](omni/stl/OX-motor-mount.stl) · [STEP](omni/step/OX-motor-mount.step) |
| <img src="omni/preview/OX-shell-alignment-clip.jpg" width="120" alt="shell-alignment-clip"> | **OX-shell-alignment-clip** – Alignment clip between tier-2 shell and plate | 4 | 3D print | 76.6 × 11.5 × 14 | [STL](omni/stl/OX-shell-alignment-clip.stl) · [STEP](omni/step/OX-shell-alignment-clip.step) |
| <img src="omni/preview/OX-shell-tier-1-a.jpg" width="120" alt="shell-tier-1-a"> | **OX-shell-tier-1-a** – Tier-1 shell, rear section | 1 | 3D print | 148.6 × 78.9 × 60 | [STL](omni/stl/OX-shell-tier-1-a.stl) · [STEP](omni/step/OX-shell-tier-1-a.step) |
| <img src="omni/preview/OX-shell-tier-1-b.jpg" width="120" alt="shell-tier-1-b"> | **OX-shell-tier-1-b** – Tier-1 shell, left section | 1 | 3D print | 158.4 × 113.1 × 60 | [STL](omni/stl/OX-shell-tier-1-b.stl) · [STEP](omni/step/OX-shell-tier-1-b.step) |
| <img src="omni/preview/OX-shell-tier-1-c.jpg" width="120" alt="shell-tier-1-c"> | **OX-shell-tier-1-c** – Tier-1 shell, right section | 1 | 3D print | 154.6 × 78.9 × 60 | [STL](omni/stl/OX-shell-tier-1-c.stl) · [STEP](omni/step/OX-shell-tier-1-c.step) |
| <img src="omni/preview/OX-shell-tier-2.jpg" width="120" alt="shell-tier-2"> | **OX-shell-tier-2** – Tier-2 shell ring | 1 | 3D print | 230 × 230 × 50 | [STL](omni/stl/OX-shell-tier-2.stl) · [STEP](omni/step/OX-shell-tier-2.step) |
| <img src="omni/preview/OX-sonar-bracket.jpg" width="120" alt="sonar-bracket"> | **OX-sonar-bracket** – HC-SR04 / SRF05 bracket | 1 | 3D print | 50 × 39 × 35 | [STL](omni/stl/OX-sonar-bracket.stl) · [STEP](omni/step/OX-sonar-bracket.step) |
| <img src="omni/preview/OX-top-cap.jpg" width="120" alt="top-cap"> | **OX-top-cap** – Top cap / head shell | 1 | 3D print | 230 × 230 × 70 | [STL](omni/stl/OX-top-cap.stl) · [STEP](omni/step/OX-top-cap.step) |
| <img src="omni/preview/OX-wheel-coupler.jpg" width="120" alt="wheel-coupler"> | **OX-wheel-coupler** – Motor shaft to wheel coupler | 4 | 3D print | 9 × 9 × 22.5 | [STL](omni/stl/OX-wheel-coupler.stl) · [STEP](omni/step/OX-wheel-coupler.step) |

## Version 2 · Dec 2026 (`V2-`)

<p align="center"><img src="v2/parts-overview.jpg" width="100%" alt="Version 2 printed parts"></p>

Parts list, sizes and the three acrylic sheets: [`v2/README.md`](v2/README.md).

## Mecanum variant parts (`MC-`)

<p align="center"><img src="mecanum/parts-overview.jpg" width="100%" alt="All team-designed parts of the mecanum build"></p>

<p align="center"><img src="mecanum/plates-dxf.png" width="100%" alt="Laser-cut plates of the mecanum build"></p>

| Preview | Part | Qty | Process | Size (mm) | Files |
|---|---|---|---|---|---|
| <img src="mecanum/preview/MC-plate-1-base.jpg" width="120" alt="plate-1-base"> | **MC-plate-1-base** – Tier-1 base plate (motors, battery) | 1 | laser-cut 3 mm acrylic | 230 × 221 × 3 | [STL](mecanum/stl/MC-plate-1-base.stl) · [STEP](mecanum/step/MC-plate-1-base.step) · [DXF](mecanum/dxf/MC-plate-1-base.dxf) |
| <img src="mecanum/preview/MC-plate-2-middle.jpg" width="120" alt="plate-2-middle"> | **MC-plate-2-middle** – Tier-2 plate (electronics) | 1 | laser-cut 3 mm acrylic | 230 × 230 × 3 | [STL](mecanum/stl/MC-plate-2-middle.stl) · [STEP](mecanum/step/MC-plate-2-middle.step) · [DXF](mecanum/dxf/MC-plate-2-middle.dxf) |
| <img src="mecanum/preview/MC-plate-3-top.jpg" width="120" alt="plate-3-top"> | **MC-plate-3-top** – Tier-3 plate (computer, camera) | 1 | laser-cut 3 mm acrylic | 230 × 230 × 3 | [STL](mecanum/stl/MC-plate-3-top.stl) · [STEP](mecanum/step/MC-plate-3-top.step) · [DXF](mecanum/dxf/MC-plate-3-top.dxf) |
| <img src="mecanum/preview/MC-camera-bracket.jpg" width="120" alt="camera-bracket"> | **MC-camera-bracket** – Camera bracket | 1 | 3D print | 24.7 × 65.6 × 37 | [STL](mecanum/stl/MC-camera-bracket.stl) · [STEP](mecanum/step/MC-camera-bracket.step) |
| <img src="mecanum/preview/MC-camera-mast.jpg" width="120" alt="camera-mast"> | **MC-camera-mast** – Camera mast | 2 | 3D print | 22 × 20 × 152 | [STL](mecanum/stl/MC-camera-mast.stl) · [STEP](mecanum/step/MC-camera-mast.step) |
| <img src="mecanum/preview/MC-camera-mast-2.jpg" width="120" alt="camera-mast-2"> | **MC-camera-mast-2** – Camera mast | 1 | 3D print | 200 × 20 × 20 | [STL](mecanum/stl/MC-camera-mast-2.stl) · [STEP](mecanum/step/MC-camera-mast-2.step) |
| <img src="mecanum/preview/MC-dribbler-frame.jpg" width="120" alt="dribbler-frame"> | **MC-dribbler-frame** – Dribbler frame (roller + motor mount) | 1 | 3D print | 126 × 27 × 105 | [STL](mecanum/stl/MC-dribbler-frame.stl) · [STEP](mecanum/step/MC-dribbler-frame.step) |
| <img src="mecanum/preview/MC-dribbler-motor-clamp.jpg" width="120" alt="dribbler-motor-clamp"> | **MC-dribbler-motor-clamp** – Dribbler motor clamp | 1 | 3D print | 54.5 × 27.8 × 25 | [STL](mecanum/stl/MC-dribbler-motor-clamp.stl) · [STEP](mecanum/step/MC-dribbler-motor-clamp.step) |
| <img src="mecanum/preview/MC-dribbler-roller.jpg" width="120" alt="dribbler-roller"> | **MC-dribbler-roller** – Dribbler roller | 1 | 3D print | 92.8 × 27.3 × 27.3 | [STL](mecanum/stl/MC-dribbler-roller.stl) · [STEP](mecanum/step/MC-dribbler-roller.step) |
| <img src="mecanum/preview/MC-eye-bezel.jpg" width="120" alt="eye-bezel"> | **MC-eye-bezel** – Eye display bezel | 2 | 3D print | 38 × 46 × 4 | [STL](mecanum/stl/MC-eye-bezel.stl) · [STEP](mecanum/step/MC-eye-bezel.step) |
| <img src="mecanum/preview/MC-eye-cover.jpg" width="120" alt="eye-cover"> | **MC-eye-cover** – Eye display cover | 2 | 3D print | 56 × 6 × 40 | [STL](mecanum/stl/MC-eye-cover.stl) · [STEP](mecanum/step/MC-eye-cover.step) |
| <img src="mecanum/preview/MC-kicker-plate.jpg" width="120" alt="kicker-plate"> | **MC-kicker-plate** – Kicker plate on the solenoid plunger | 1 | 3D print | 70.9 × 69.7 × 28 | [STL](mecanum/stl/MC-kicker-plate.stl) · [STEP](mecanum/step/MC-kicker-plate.step) |
| <img src="mecanum/preview/MC-motor-mount.jpg" width="120" alt="motor-mount"> | **MC-motor-mount** – Drive motor mount | 4 | 3D print | 32.5 × 33 × 26.5 | [STL](mecanum/stl/MC-motor-mount.stl) · [STEP](mecanum/step/MC-motor-mount.step) |
| <img src="mecanum/preview/MC-shell-tier-1-cover.jpg" width="120" alt="shell-tier-1-cover"> | **MC-shell-tier-1-cover** – Tier-1 shell cover | 1 | 3D print | 71 × 202.4 × 60 | [STL](mecanum/stl/MC-shell-tier-1-cover.stl) · [STEP](mecanum/step/MC-shell-tier-1-cover.step) |
| <img src="mecanum/preview/MC-shell-tier-1-cover-2.jpg" width="120" alt="shell-tier-1-cover-2"> | **MC-shell-tier-1-cover-2** – Tier-1 shell cover | 1 | 3D print | 122 × 21.4 × 60 | [STL](mecanum/stl/MC-shell-tier-1-cover-2.stl) · [STEP](mecanum/step/MC-shell-tier-1-cover-2.step) |
| <img src="mecanum/preview/MC-shell-tier-1-cover-3.jpg" width="120" alt="shell-tier-1-cover-3"> | **MC-shell-tier-1-cover-3** – Tier-1 shell cover | 1 | 3D print | 71 × 202.4 × 60 | [STL](mecanum/stl/MC-shell-tier-1-cover-3.stl) · [STEP](mecanum/step/MC-shell-tier-1-cover-3.step) |
| <img src="mecanum/preview/MC-shell-tier-2.jpg" width="120" alt="shell-tier-2"> | **MC-shell-tier-2** – Tier-2 shell ring | 1 | 3D print | 230 × 230 × 40 | [STL](mecanum/stl/MC-shell-tier-2.stl) · [STEP](mecanum/step/MC-shell-tier-2.step) |
| <img src="mecanum/preview/MC-top-cap.jpg" width="120" alt="top-cap"> | **MC-top-cap** – Top cap / head shell | 1 | 3D print | 230.4 × 236.8 × 71.3 | [STL](mecanum/stl/MC-top-cap.stl) · [STEP](mecanum/step/MC-top-cap.step) |
| <img src="mecanum/preview/MC-wheel-coupler.jpg" width="120" alt="wheel-coupler"> | **MC-wheel-coupler** – Motor shaft to wheel coupler | 4 | 3D print | 9 × 9 × 22.5 | [STL](mecanum/stl/MC-wheel-coupler.stl) · [STEP](mecanum/step/MC-wheel-coupler.step) |

## Regenerating

```bash
pip install cadquery-ocp trimesh ezdxf shapely networkx
python tools/export_parts.py "Robot Frame Assembly 3.STEP" hardware/mechanical/omni   # STL + STEP + manifest
python tools/plates_to_dxf.py hardware/mechanical/omni                                 # DXF for the plates
```

The original SolidWorks assemblies (70–80 MB STEP) are published as **release assets**, not in git.
