# Wireless power, LC circuits, and buttons

## Overview

A passive EMR pen has no battery and no wire, yet it still powers itself, sends a signal back to the tablet, and reports button presses and pressure. This page explains the basic physics behind how that works — without getting too deep into electrical engineering.

For the visual walkthrough of these ideas, see the companion video on the [EMR overview](README.md) page.

## Wireless power without a battery

The tablet and the pen transfer energy through **electromagnetic induction** — the same basic idea behind wireless phone charging:

* Underneath the drawing surface, the tablet's digitizer has a grid of wire loops (coils).
* When the tablet sends an alternating electrical current through those coils, it creates a rapidly changing magnetic field just above the surface.
* When you bring the EMR pen near the tablet (within its [hover](../../core/hover/README.md) range), that changing magnetic field passes through a tiny coil inside the pen and **induces** an electrical current in the pen — no wires or battery required.

## Inductors and the LC resonant circuit

Inside the tip of an EMR pen is a small copper coil wrapped around a ferrite (magnetic) core. In electronics, a coil like this is called an **inductor** (symbol **L**). An inductor stores energy in a magnetic field.

The pen connects this inductor to a **capacitor** (symbol **C**), which stores energy in an electric field. Together, an inductor and a capacitor form an **LC circuit** (often called a **tank circuit**).

An LC circuit behaves a lot like a **pendulum** (or a tuning fork):

* Push a pendulum once and let go, and it swings back and forth at its own natural rhythm.
* "Push" an LC circuit with a brief electromagnetic pulse from the tablet, and electrical energy bounces back and forth between the inductor and the capacitor at a specific **resonant frequency** (typically in the hundreds of kilohertz, such as 250–750 kHz depending on the brand and model).
* As the energy oscillates in the pen's coil, the pen radiates its own weak electromagnetic signal back out into the space around it.

That natural resonance is where **Electromagnetic Resonance (EMR)** gets its name. In fact, a bare inductor and capacitor tuned to the right frequency is the simplest possible EMR pen — even with no chips or buttons, a tablet can detect its position and tilt!

## The alternating power and listen cycle

Because the tablet's own strong transmit pulse would drown out the pen's much weaker reply, the tablet and pen take turns:

1. **Power (transmit) phase:** The tablet energizes its coils for a brief burst, sending out an electromagnetic field that "pumps" energy into the pen's LC circuit.
2. **Listen (receive) phase:** The tablet switches its coils off and listens. The pen's LC circuit keeps ringing briefly like a struck tuning fork, sending back an electromagnetic signal that the tablet's coils pick up.

This back-and-forth cycle happens **thousands of times per second** — fast enough for the tablet to scan coils, measure position and tilt, decode pressure and button data, and still report updates to your computer at 200–300+ times per second.

## How pen buttons are communicated

Position and [tilt](emr-tilt-detection.md) can be inferred purely from the strength and shape of the signal received across the tablet's coil grid. **Pen buttons** (and [pressure](emr-pressure-detection.md)) require the pen to actively change its signal so the tablet knows a button is being held down.

Manufacturers handle this in two main ways:

* **Analog frequency shifting (older / simpler designs):** Pressing a side button switches an extra capacitor into (or out of) the LC circuit. Changing the capacitance shifts the pen's **resonant frequency** to a specific frequency that the tablet recognizes as "Button 1" or "Button 2."
* **Digital encoding (modern designs):** Modern EMR pens include a tiny, ultra-low-power chip (powered by the energy harvested from the tablet's field). That chip reads the side buttons and pressure sensor and encodes them as digital bits — typically by briefly damping or modulating the pen's resonant signal during each cycle — which the tablet decodes.

## Where to go next

* [EMR position detection](emr-position-detection.md)
* [EMR pressure detection](emr-pressure-detection.md)
* [EMR tilt detection](emr-tilt-detection.md)
* [EMR technical resources](emr-technical-resources.md)
