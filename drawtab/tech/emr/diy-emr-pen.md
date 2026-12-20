# The realities of building your own EMR pen

## Overview

I often get asked if it is possible to build an EMR pen. The short answer is YES, though the difficulty depends heavily on your goal:

* **Getting a basic detectable response** on a compatible tablet is doable with a simple tuned coil and capacitor.
* **Getting stable cursor tracking** requires matching the tablet's frequency, coil geometry, and (on many tablets) protocol expectations.
* **Building a full replacement pen with pressure and buttons** is much harder - it requires matching the tablet's exact timing, tool ID handshake, modulation scheme, and mechanical calibration.

If you watched my ["How do EMR pens work?" video](README.md) and read [Wireless power, LC circuits, and buttons](emr-lc-circuit.md), you'll have the conceptual foundation. For real schematics and reverse-engineered protocols, see [Project Patchouli](../../resources/project-patchouli.md) and [EMR technical resources](emr-technical-resources.md).

## Key challenges

* **Understanding how the pen and tablet talk.** For studying an unknown tablet protocol, you'll want an **oscilloscope** (an instrument that graphs how electrical signals change over time). See the **Scanlime** YouTube channel and **Project Patchouli** (both linked in [EMR technical resources](emr-technical-resources.md)), which provide deep dives into real EMR protocols.
* **Components.**
  * Some parts are easy to buy off the shelf: ferrite core, copper wire/coil, capacitor(s) (to form the LC resonant circuit), and springs.
  * **Pressure sensors** (such as miniature variable capacitors used in EMR pens) are not normally sold to hobbyists - most builders scavenge them from a replacement pen or nib assembly.
  * Mechanical parts you may need to 3D print: the pen shell, nibs, and internal mounts.
  * For digital pens, the PCB must be tiny enough to fit inside the pen barrel, run on very little power, and implement the tablet's communication protocol.
* **Powering the pen (battery-free designs).** You need to build the inductor, capacitor, and circuit to harvest energy from the tablet's transmit burst and briefly power the pen so it can reply.
* **Position and tilt** are sensed by the tablet from the analog signal returning from the pen - though many tablets' firmware still expect valid digital ID/data frames before reporting a pen to the computer.
* **Pressure and button presses** require extra work. After studying the tablet and a working pen, you'll need to signal pressure and buttons in the same way - either in an analog way (shifting resonant frequency/phase) or in a digital way (encoding bits into the signal, as used on many Wacom and newer digital EMR pens). See [EMR pressure detection](emr-pressure-detection.md).

