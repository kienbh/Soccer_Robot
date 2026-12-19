# Version 1 · Omni X (`OX-`)

> ⚠️ Every file in this folder belongs to **Version 1 · Omni X** only. Do not combine these parts with the
> **Version 2 · Mecanum** files in [`../mecanum/`](../mecanum/) (`MC-` prefix): the two robots were designed
> separately, 3D prints and laser-cut plates alike, and their sizes and holes differ.
>
> Mọi file trong thư mục này chỉ thuộc **Phiên bản 1 · Omni X (khuyên dùng, chạy mượt nhất)**. Không lắp lẫn với chi tiết `MC-` của phiên bản kia.

**Recommended – drives smoothest and is fully tested.** Standard build: round 4-tier body, four omni wheels at 45° (X layout). Matches the 2024–2025 robots, the 3D simulator and all guides. Default firmware (`DRIVE_OMNI`).

<p align="center"><img src="parts-overview.jpg" width="100%" alt="All parts of Version 1 · Omni X"></p>

| Folder | Content |
|---|---|
| `stl/` | 3D-print files (`OX-*.stl`) |
| `step/` | editable CAD (`OX-*.step`) |
| `dxf/` | laser-cut outlines for the plates (`OX-plate-*.dxf`) |
| `OX-assembly-own-parts.step` | all team parts in their assembled position |
| `manifest.json` | machine-readable parts list |

| Part | Description | Qty | Process |
|---|---|---|---|
| `OX-plate-1-base` | Tier-1 base plate (motors, battery) | 1 | laser-cut 3 mm |
| `OX-plate-2-middle` | Tier-2 plate (electronics) | 1 | laser-cut 3 mm |
| `OX-shell-tier-1-b` | Tier-1 shell, left section | 1 | 3D print |
| `OX-shell-tier-1-a` | Tier-1 shell, rear section | 1 | 3D print |
| `OX-plate-3-top` | Tier-3 plate (computer, camera) | 1 | laser-cut 3 mm |
| `OX-top-cap` | Top cap / head shell | 1 | 3D print |
| `OX-shell-tier-2` | Tier-2 shell ring | 1 | 3D print |
| `OX-shell-tier-1-c` | Tier-1 shell, right section | 1 | 3D print |
| `OX-dribbler-roller` | Dribbler roller | 1 | 3D print |
| `OX-dribbler-frame` | Dribbler frame (roller + motor mount) | 1 | 3D print |
| `OX-dribbler-motor-clamp` | Dribbler motor clamp | 1 | 3D print |
| `OX-motor-mount` | Drive motor mount | 4 | 3D print |
| `OX-wheel-coupler` | Motor shaft to wheel coupler | 4 | 3D print |
| `OX-shell-alignment-clip` | Alignment clip between tier-2 shell and plate | 4 | 3D print |
| `OX-kicker-plate` | Kicker plate on the solenoid plunger | 1 | 3D print |
| `OX-plate-stiffener` | Stiffener plate under tier 1 | 1 | laser-cut 3 mm |
| `OX-sonar-bracket` | HC-SR04 / SRF05 bracket | 1 | 3D print |
| `OX-camera-bracket` | Camera bracket | 1 | 3D print |

Previews, sizes and print settings: [mechanical README](../README.md).
