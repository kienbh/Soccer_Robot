# Assembly

Build the **omni X** version (`hardware/mechanical/omni/`). Have the [3D viewer](https://kienbh.github.io/Soccer_Robot/)
open next to you: the **Exploded view** slider and the part list show where every piece goes.

> This sequence is written from the CAD assembly. Step-by-step photos from a real build are very
> welcome – see [CONTRIBUTING](../CONTRIBUTING.md).

<p align="center"><img src="../media/render-exploded.png" width="560" alt="Exploded view of the robot"></p>

## 0. Make the parts

1. Laser-cut the plates from the DXF files (3 mm acrylic): plate 1, 2, 3 and the stiffener.
2. Print the parts listed in [`hardware/mechanical/README.md`](../hardware/mechanical/README.md#omni-x-parts-standard).
3. Buy the rest from the [BOM](../bom/).
4. Dry-fit before tightening anything: holes, motor shafts in couplers, roller in its frame.

## 1. Tier 1 – drive and ball handling

1. Bolt the **stiffener** under **plate 1**.
2. Mount the four **JGA25 motors** in their printed **motor mounts** at 45°, shafts pointing out.
3. Press a **wheel coupler** onto each D-shaft, tighten the set screw, then fit the **omni wheels**.
4. Mount the **kicker solenoid** at the front centre and screw the **kicker plate** onto its plunger.
   Push the plunger by hand: it must move freely through the ball mouth.
5. Assemble the **dribbler**: roller on its shaft with two bearings in the **dribbler frame**,
   dribbler motor in its **clamp**, 20T pulleys on both shafts, S2M belt. Spin it by hand.
6. Fit the **battery** in the middle, the fuse and the switch where you can reach them.
7. Screw in four **M3 × 50 mm standoffs**.
8. Clip on the three **tier-1 shell sections** (left, rear, right).

## 2. Tier 2 – electronics

1. Mount the **control shield** (or the MCU and driver modules) on **plate 2**.
2. Fit the **sonar brackets** and ultrasonic sensors around the edge.
3. Route motor wires up through the plate; keep them away from the wheels and the belt.
4. Place plate 2 on the standoffs, add the **tier-2 shell ring** with its four **alignment clips**.
5. Screw in two **M3 × 60 mm standoffs**.

## 3. Tier 3 – brain

1. Mount the **Raspberry Pi / Jetson** with its cooler and the **5 V buck** on **plate 3**.
2. Fit the **camera** in its **camera bracket**, looking forward and slightly down at the ball mouth.
3. Connect the UART or USB cable to the controller.

## 4. Head

1. Fit the **top cap**. Check that the camera sees through its window and that air can flow through the vents.

## 5. Before closing

Have a second person compare the build with the [wiring tables](../hardware/electronics/README.md),
then go to [first power-up](bring-up.md).
