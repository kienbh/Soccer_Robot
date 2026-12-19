# Version 2 · Mecanum (`MC-`)

> ⚠️ Every file in this folder belongs to **Version 2 · Mecanum** only. Do not combine these parts with the
> **Version 1 · Omni X** files in [`../omni/`](../omni/) (`OX-` prefix): the two robots were designed
> separately, 3D prints and laser-cut plates alike, and their sizes and holes differ.
>
> Mọi file trong thư mục này chỉ thuộc **Phiên bản 2 · Mecanum**. Không lắp lẫn với chi tiết `OX-` của phiên bản kia.

Version 2 (Dec 2026), designed separately from Version 1: rectangular wheel base with four mecanum wheels mounted like a car, plus a bezel and cover for two round eye displays. Build the firmware with `-D DRIVE_MECANUM`.

<p align="center"><img src="parts-overview.jpg" width="100%" alt="All parts of Version 2 · Mecanum"></p>

| Folder | Content |
|---|---|
| `stl/` | 3D-print files (`MC-*.stl`) |
| `step/` | editable CAD (`MC-*.step`) |
| `dxf/` | laser-cut outlines for the plates (`MC-plate-*.dxf`) |
| `MC-assembly-own-parts.step` | all team parts in their assembled position |
| `manifest.json` | machine-readable parts list |

| Part | Description | Qty | Process |
|---|---|---|---|
| `MC-plate-1-base` | Tier-1 base plate (motors, battery) | 1 | laser-cut 3 mm |
| `MC-motor-mount` | Drive motor mount | 4 | 3D print |
| `MC-wheel-coupler` | Motor shaft to wheel coupler | 4 | 3D print |
| `MC-shell-tier-1-cover` | Tier-1 shell cover | 1 | 3D print |
| `MC-plate-2-middle` | Tier-2 plate (electronics) | 1 | laser-cut 3 mm |
| `MC-shell-tier-1-cover-2` | Tier-1 shell cover | 1 | 3D print |
| `MC-shell-tier-1-cover-3` | Tier-1 shell cover | 1 | 3D print |
| `MC-dribbler-roller` | Dribbler roller | 1 | 3D print |
| `MC-dribbler-frame` | Dribbler frame (roller + motor mount) | 1 | 3D print |
| `MC-dribbler-motor-clamp` | Dribbler motor clamp | 1 | 3D print |
| `MC-kicker-plate` | Kicker plate on the solenoid plunger | 1 | 3D print |
| `MC-shell-tier-2` | Tier-2 shell ring | 1 | 3D print |
| `MC-plate-3-top` | Tier-3 plate (computer, camera) | 1 | laser-cut 3 mm |
| `MC-camera-bracket` | Camera bracket | 1 | 3D print |
| `MC-camera-mast` | Camera mast | 2 | 3D print |
| `MC-camera-mast-2` | Camera mast | 1 | 3D print |
| `MC-top-cap` | Top cap / head shell | 1 | 3D print |
| `MC-eye-bezel` | Eye display bezel | 2 | 3D print |
| `MC-eye-cover` | Eye display cover | 2 | 3D print |
| `MC-sonar-bracket` | Ultrasonic sensor bracket (from the Dec 2026 print set) | 4 | 3D print |

Previews, sizes and print settings: [mechanical README](../README.md).
