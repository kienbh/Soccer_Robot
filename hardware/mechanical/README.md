# Mechanical design

<p align="center">
  <img src="../../media/render-robot.png" width="45%" alt="The omni robot, rendered from the CAD assembly">
  <img src="../../media/render-exploded.png" width="45%" alt="Exploded view of the four tiers">
</p>
<p align="center"><sub>Rendered from the team's CAD · rotate it yourself in the <a href="https://kienbh.github.io/Soccer_Robot/">3D simulator</a></sub></p>

Every part the team designed, exported from the SolidWorks assemblies in its **assembled position**:
STL for printing, STEP for editing in any CAD tool, DXF outlines for the laser-cut plates.
Bought parts (motors, wheels, pulleys, bearings, electronics, screws) are listed in the [BOM](../../bom/).

| Build | Folder | Status |
|---|---|---|
| **Omni X (standard)** | [`omni/`](omni/) | matches the 2024–2025 robots; recommended |
| Mecanum + eye displays | [`mecanum/`](mecanum/) | variant |
| Team print sets by date | [`archive/`](archive/) | original files as printed, Vietnamese file names |

`assembly-own-parts.step` in each folder holds all of the team's parts in place, so you can open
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

## Omni X parts (standard)

<p align="center"><img src="omni/parts-overview.jpg" width="100%" alt="All team-designed parts of the omni build"></p>

<p align="center"><img src="omni/plates-dxf.png" width="100%" alt="Laser-cut plates of the omni build, from the DXF files"></p>

Click any STL link: GitHub shows it as an interactive 3D view you can rotate in the browser.

| Preview | Part | Qty | Process | Size (mm) | Files |
|---|---|---|---|---|---|
| <img src="omni/preview/plate-1-base.jpg" width="120" alt="plate-1-base"> | **plate-1-base** – Tier-1 base plate (motors, battery) | 1 | laser-cut 3 mm acrylic | 218.8 × 218.8 × 3 | [STL](omni/stl/plate-1-base.stl) · [STEP](omni/step/plate-1-base.step) · [DXF](omni/dxf/plate-1-base.dxf) |
| <img src="omni/preview/plate-2-middle.jpg" width="120" alt="plate-2-middle"> | **plate-2-middle** – Tier-2 plate (electronics) | 1 | laser-cut 3 mm acrylic | 229.8 × 230 × 3 | [STL](omni/stl/plate-2-middle.stl) · [STEP](omni/step/plate-2-middle.step) · [DXF](omni/dxf/plate-2-middle.dxf) |
| <img src="omni/preview/plate-3-top.jpg" width="120" alt="plate-3-top"> | **plate-3-top** – Tier-3 plate (computer, camera) | 1 | laser-cut 3 mm acrylic | 230 × 230 × 3 | [STL](omni/stl/plate-3-top.stl) · [STEP](omni/step/plate-3-top.step) · [DXF](omni/dxf/plate-3-top.dxf) |
| <img src="omni/preview/plate-stiffener.jpg" width="120" alt="plate-stiffener"> | **plate-stiffener** – Stiffener plate under tier 1 | 1 | laser-cut 3 mm acrylic | 200 × 150 × 3 | [STL](omni/stl/plate-stiffener.stl) · [STEP](omni/step/plate-stiffener.step) · [DXF](omni/dxf/plate-stiffener.dxf) |
| <img src="omni/preview/camera-bracket.jpg" width="120" alt="camera-bracket"> | **camera-bracket** – Camera bracket | 1 | 3D print | 24.7 × 65.6 × 37 | [STL](omni/stl/camera-bracket.stl) · [STEP](omni/step/camera-bracket.step) |
| <img src="omni/preview/dribbler-frame.jpg" width="120" alt="dribbler-frame"> | **dribbler-frame** – Dribbler frame (roller + motor mount) | 1 | 3D print | 112 × 35 × 100 | [STL](omni/stl/dribbler-frame.stl) · [STEP](omni/step/dribbler-frame.step) |
| <img src="omni/preview/dribbler-motor-clamp.jpg" width="120" alt="dribbler-motor-clamp"> | **dribbler-motor-clamp** – Dribbler motor clamp | 1 | 3D print | 54.5 × 27.8 × 25 | [STL](omni/stl/dribbler-motor-clamp.stl) · [STEP](omni/step/dribbler-motor-clamp.step) |
| <img src="omni/preview/dribbler-roller.jpg" width="120" alt="dribbler-roller"> | **dribbler-roller** – Dribbler roller | 1 | 3D print | 87.8 × 27.3 × 27.3 | [STL](omni/stl/dribbler-roller.stl) · [STEP](omni/step/dribbler-roller.step) |
| <img src="omni/preview/kicker-plate.jpg" width="120" alt="kicker-plate"> | **kicker-plate** – Kicker plate on the solenoid plunger | 1 | 3D print | 75.8 × 73.5 × 28 | [STL](omni/stl/kicker-plate.stl) · [STEP](omni/step/kicker-plate.step) |
| <img src="omni/preview/motor-mount.jpg" width="120" alt="motor-mount"> | **motor-mount** – Drive motor mount | 4 | 3D print | 32.5 × 33 × 26.5 | [STL](omni/stl/motor-mount.stl) · [STEP](omni/step/motor-mount.step) |
| <img src="omni/preview/shell-alignment-clip.jpg" width="120" alt="shell-alignment-clip"> | **shell-alignment-clip** – Alignment clip between tier-2 shell and plate | 4 | 3D print | 76.6 × 11.5 × 14 | [STL](omni/stl/shell-alignment-clip.stl) · [STEP](omni/step/shell-alignment-clip.step) |
| <img src="omni/preview/shell-tier-1-a.jpg" width="120" alt="shell-tier-1-a"> | **shell-tier-1-a** – Tier-1 shell, rear section | 1 | 3D print | 148.6 × 78.9 × 60 | [STL](omni/stl/shell-tier-1-a.stl) · [STEP](omni/step/shell-tier-1-a.step) |
| <img src="omni/preview/shell-tier-1-b.jpg" width="120" alt="shell-tier-1-b"> | **shell-tier-1-b** – Tier-1 shell, left section | 1 | 3D print | 158.4 × 113.1 × 60 | [STL](omni/stl/shell-tier-1-b.stl) · [STEP](omni/step/shell-tier-1-b.step) |
| <img src="omni/preview/shell-tier-1-c.jpg" width="120" alt="shell-tier-1-c"> | **shell-tier-1-c** – Tier-1 shell, right section | 1 | 3D print | 154.6 × 78.9 × 60 | [STL](omni/stl/shell-tier-1-c.stl) · [STEP](omni/step/shell-tier-1-c.step) |
| <img src="omni/preview/shell-tier-2.jpg" width="120" alt="shell-tier-2"> | **shell-tier-2** – Tier-2 shell ring | 1 | 3D print | 230 × 230 × 50 | [STL](omni/stl/shell-tier-2.stl) · [STEP](omni/step/shell-tier-2.step) |
| <img src="omni/preview/sonar-bracket.jpg" width="120" alt="sonar-bracket"> | **sonar-bracket** – HC-SR04 / SRF05 bracket | 1 | 3D print | 50 × 39 × 35 | [STL](omni/stl/sonar-bracket.stl) · [STEP](omni/step/sonar-bracket.step) |
| <img src="omni/preview/top-cap.jpg" width="120" alt="top-cap"> | **top-cap** – Top cap / head shell | 1 | 3D print | 230 × 230 × 70 | [STL](omni/stl/top-cap.stl) · [STEP](omni/step/top-cap.step) |
| <img src="omni/preview/wheel-coupler.jpg" width="120" alt="wheel-coupler"> | **wheel-coupler** – Motor shaft to wheel coupler | 4 | 3D print | 9 × 9 × 22.5 | [STL](omni/stl/wheel-coupler.stl) · [STEP](omni/step/wheel-coupler.step) |

## Mecanum parts (variant)

<p align="center"><img src="mecanum/parts-overview.jpg" width="100%" alt="All team-designed parts of the mecanum build"></p>

<p align="center"><img src="mecanum/plates-dxf.png" width="100%" alt="Laser-cut plates of the mecanum build"></p>

| Preview | Part | Qty | Process | Size (mm) | Files |
|---|---|---|---|---|---|
| <img src="mecanum/preview/plate-1-base.jpg" width="120" alt="plate-1-base"> | **plate-1-base** – Tier-1 base plate (motors, battery) | 1 | laser-cut 3 mm acrylic | 230 × 221 × 3 | [STL](mecanum/stl/plate-1-base.stl) · [STEP](mecanum/step/plate-1-base.step) · [DXF](mecanum/dxf/plate-1-base.dxf) |
| <img src="mecanum/preview/plate-2-middle.jpg" width="120" alt="plate-2-middle"> | **plate-2-middle** – Tier-2 plate (electronics) | 1 | laser-cut 3 mm acrylic | 230 × 230 × 3 | [STL](mecanum/stl/plate-2-middle.stl) · [STEP](mecanum/step/plate-2-middle.step) · [DXF](mecanum/dxf/plate-2-middle.dxf) |
| <img src="mecanum/preview/plate-3-top.jpg" width="120" alt="plate-3-top"> | **plate-3-top** – Tier-3 plate (computer, camera) | 1 | laser-cut 3 mm acrylic | 230 × 230 × 3 | [STL](mecanum/stl/plate-3-top.stl) · [STEP](mecanum/step/plate-3-top.step) · [DXF](mecanum/dxf/plate-3-top.dxf) |
| <img src="mecanum/preview/camera-bracket.jpg" width="120" alt="camera-bracket"> | **camera-bracket** – Camera bracket | 1 | 3D print | 24.7 × 65.6 × 37 | [STL](mecanum/stl/camera-bracket.stl) · [STEP](mecanum/step/camera-bracket.step) |
| <img src="mecanum/preview/camera-mast.jpg" width="120" alt="camera-mast"> | **camera-mast** – Camera mast | 2 | 3D print | 22 × 20 × 152 | [STL](mecanum/stl/camera-mast.stl) · [STEP](mecanum/step/camera-mast.step) |
| <img src="mecanum/preview/camera-mast-2.jpg" width="120" alt="camera-mast-2"> | **camera-mast-2** – Camera mast | 1 | 3D print | 200 × 20 × 20 | [STL](mecanum/stl/camera-mast-2.stl) · [STEP](mecanum/step/camera-mast-2.step) |
| <img src="mecanum/preview/dribbler-frame.jpg" width="120" alt="dribbler-frame"> | **dribbler-frame** – Dribbler frame (roller + motor mount) | 1 | 3D print | 126 × 27 × 105 | [STL](mecanum/stl/dribbler-frame.stl) · [STEP](mecanum/step/dribbler-frame.step) |
| <img src="mecanum/preview/dribbler-motor-clamp.jpg" width="120" alt="dribbler-motor-clamp"> | **dribbler-motor-clamp** – Dribbler motor clamp | 1 | 3D print | 54.5 × 27.8 × 25 | [STL](mecanum/stl/dribbler-motor-clamp.stl) · [STEP](mecanum/step/dribbler-motor-clamp.step) |
| <img src="mecanum/preview/dribbler-roller.jpg" width="120" alt="dribbler-roller"> | **dribbler-roller** – Dribbler roller | 1 | 3D print | 92.8 × 27.3 × 27.3 | [STL](mecanum/stl/dribbler-roller.stl) · [STEP](mecanum/step/dribbler-roller.step) |
| <img src="mecanum/preview/eye-bezel.jpg" width="120" alt="eye-bezel"> | **eye-bezel** – Eye display bezel | 2 | 3D print | 38 × 46 × 4 | [STL](mecanum/stl/eye-bezel.stl) · [STEP](mecanum/step/eye-bezel.step) |
| <img src="mecanum/preview/eye-cover.jpg" width="120" alt="eye-cover"> | **eye-cover** – Eye display cover | 2 | 3D print | 56 × 6 × 40 | [STL](mecanum/stl/eye-cover.stl) · [STEP](mecanum/step/eye-cover.step) |
| <img src="mecanum/preview/kicker-plate.jpg" width="120" alt="kicker-plate"> | **kicker-plate** – Kicker plate on the solenoid plunger | 1 | 3D print | 70.9 × 69.7 × 28 | [STL](mecanum/stl/kicker-plate.stl) · [STEP](mecanum/step/kicker-plate.step) |
| <img src="mecanum/preview/motor-mount.jpg" width="120" alt="motor-mount"> | **motor-mount** – Drive motor mount | 4 | 3D print | 32.5 × 33 × 26.5 | [STL](mecanum/stl/motor-mount.stl) · [STEP](mecanum/step/motor-mount.step) |
| <img src="mecanum/preview/shell-tier-1-cover.jpg" width="120" alt="shell-tier-1-cover"> | **shell-tier-1-cover** – Tier-1 shell cover | 1 | 3D print | 71 × 202.4 × 60 | [STL](mecanum/stl/shell-tier-1-cover.stl) · [STEP](mecanum/step/shell-tier-1-cover.step) |
| <img src="mecanum/preview/shell-tier-1-cover-2.jpg" width="120" alt="shell-tier-1-cover-2"> | **shell-tier-1-cover-2** – Tier-1 shell cover | 1 | 3D print | 122 × 21.4 × 60 | [STL](mecanum/stl/shell-tier-1-cover-2.stl) · [STEP](mecanum/step/shell-tier-1-cover-2.step) |
| <img src="mecanum/preview/shell-tier-1-cover-3.jpg" width="120" alt="shell-tier-1-cover-3"> | **shell-tier-1-cover-3** – Tier-1 shell cover | 1 | 3D print | 71 × 202.4 × 60 | [STL](mecanum/stl/shell-tier-1-cover-3.stl) · [STEP](mecanum/step/shell-tier-1-cover-3.step) |
| <img src="mecanum/preview/shell-tier-2.jpg" width="120" alt="shell-tier-2"> | **shell-tier-2** – Tier-2 shell ring | 1 | 3D print | 230 × 230 × 40 | [STL](mecanum/stl/shell-tier-2.stl) · [STEP](mecanum/step/shell-tier-2.step) |
| <img src="mecanum/preview/top-cap.jpg" width="120" alt="top-cap"> | **top-cap** – Top cap / head shell | 1 | 3D print | 230.4 × 236.8 × 71.3 | [STL](mecanum/stl/top-cap.stl) · [STEP](mecanum/step/top-cap.step) |
| <img src="mecanum/preview/wheel-coupler.jpg" width="120" alt="wheel-coupler"> | **wheel-coupler** – Motor shaft to wheel coupler | 4 | 3D print | 9 × 9 × 22.5 | [STL](mecanum/stl/wheel-coupler.stl) · [STEP](mecanum/step/wheel-coupler.step) |

## Regenerating

```bash
pip install cadquery-ocp trimesh ezdxf shapely networkx
python tools/export_parts.py "Robot Frame Assembly 3.STEP" hardware/mechanical/omni   # STL + STEP + manifest
python tools/plates_to_dxf.py hardware/mechanical/omni                                 # DXF for the plates
```

The original SolidWorks assemblies (70–80 MB STEP) are published as **release assets**, not in git.
