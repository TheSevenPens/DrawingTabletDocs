# The realities of building your own EMR pen

## Overview

I often get asked if it is possible to build an EMR pen. The short answer is YES, but it may be challenging.

If you watched my ["How do EMR pens work?" video](README.md) (and read [Wireless power, LC circuits, and buttons](emr-lc-circuit.md)), you'd probably know enough — if you're electronically inclined — to acquire the basic components and put them together in a way that works, provided you're sufficiently motivated.

## Key challenges

* **Understanding how the pen and tablet talk.** You’ll need an oscilloscope and need to learn how to use it correctly. See the **Scanlime** YouTube channel (linked in [EMR technical resources](emr-technical-resources.md)), which has a couple of deep-dive videos exploring EMR tablets. You should learn a lot from there.
* **Components.**
  * Most components are things you can buy: ferrite core, copper coil, capacitor(s) (to form the LC resonant circuit), spring, and pressure sensor.
  * Some components you may need to 3D print: the pen shell, nibs, and assorted bits of plastic that hold everything together inside.
  * The PCB will need to be small enough to fit inside the pen barrel, use very little power, and know how to communicate button and pressure data to the tablet.
* **Powering the pen.** You need to construct the inductor, capacitor, and PCB to harvest energy from the tablet and briefly power the pen so it can transmit a signal back.
* **Position and tilt** are handled by the tablet simply by sensing the analog signal produced by the pen.
* **Pressure and button presses** require extra work. After studying the tablet and an existing pen, you will need to transmit pressure and button presses in the same way using components on the PCB. Some pens transmit these in an analog way — by modifying the resonant frequency of the signal from the pen. Modern pens transmit these in a digital way by encoding the information digitally in the signal.

