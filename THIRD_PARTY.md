# Third-party material and credits

Everything in this repository is released under the [MIT License](LICENSE) by the VJU-BCSE
Soccer Robot Team, **except** the items below.

## Not included (link to the maker instead)

| Item | Why it is not here |
|---|---|
| Vendor CAD models: JGA25-370 motors, omni / mecanum wheels, S2M pulleys and belt, bearings, set screws, brass standoffs, Raspberry Pi, camera, HC-SR04, OLED, solenoid, battery | made by their manufacturers or CAD-library authors; redistribution terms vary. Our STEP/STL exports contain **only the team's own parts** (see `hardware/mechanical/*/manifest.json`). |
| Full SolidWorks assemblies (`Robot Frame Assembly 3.STEP`, mecanum assembly) | contain the vendor models above; kept out of git |
| Ball-tracking tutorial code and GIF by Adrian Rosebrock (pyimagesearch) that sat in the 2024 scripts | not ours to relicense; see the original tutorial |
| OpenCV's `haarcascade_frontalface_default.xml` | ships with OpenCV (`cv2.data.haarcascades`) |

## Included, with notes

| Item | Note |
|---|---|
| `legacy/pi-scripts-2024/` | the team's own 2024 Raspberry Pi scripts, MIT like the rest |
| `simulation/web/model_*.js`, `simulation/urdf/*/meshes/` | decimated, low-detail visual meshes of the **whole** robot, including the shapes of bought parts, for visualisation only. If a part maker objects, the mesh will be replaced with a simple placeholder. |
| [three.js](https://threejs.org/) | loaded from a CDN by the web simulator, MIT License |
| [PyBullet](https://pybullet.org/) | used, not included, zlib License |
| [OpenCascade (cadquery-ocp)](https://github.com/CadQuery/OCP), trimesh, ezdxf | used by the CAD export tools, not included |

## Credits

The robot was co-designed by the VJU-BCSE team and **MeanLab**; both release the design here under the MIT License.

## References and inspiration

* [DeepSoccer](https://github.com/kimbring2/DeepSoccer) by kimbring2 (Apache-2.0) – design and documentation reference; no files copied.
* [TIGERs Mannheim](https://tigers-mannheim.de/) RoboCup SSL mechanics – reference only; their designs use their own licence.
* RoboCup Junior Soccer and Small-Size League rules and community.
* [UBTECH UGOT](https://www.ubtrobot.com/) educational robot kit – product ideas only (camera app, tags, block programming); nothing copied.

## Names and trademarks

Arduino, ESP32, STM32, Raspberry Pi, Jetson and RoboCup are trademarks of their owners and are
used here only to say what the robot is compatible with. "VJU" and the university's logos belong
to Vietnam Japan University and are not covered by the MIT License.
