# Wireless power, LC circuits, and buttons

## Overview

A passive EMR pen has no battery and no wire, yet it still powers itself, sends a signal back to the tablet, and reports button presses and pressure. This page explains the basic physics behind how that works - without getting too deep into electrical engineering.

For the visual walkthrough of these ideas, see the companion video on the [EMR overview](README.md) page.

## Wireless power without a battery

The tablet and the pen transfer energy through **electromagnetic induction** - the same basic idea behind wireless phone charging:

* Underneath the drawing surface, the tablet's digitizer has a grid of printed wire loops (coils).
* When the tablet drives an alternating electrical current through those loops, it creates a rapidly changing magnetic field above the surface.
* When you bring the EMR pen close enough to the tablet (within its [hover](../../core/hover/README.md) range), that changing magnetic field passes through a tiny coil inside the pen and **induces a voltage**, which drives current through the pen's closed circuit - no wires or battery required. (The magnetic field doesn't suddenly stop at the hover height; it simply gets too weak beyond that distance for the tablet to reliably detect the pen.)

## Inductors and the LC resonant circuit

Inside the tip of an EMR pen is a small copper coil wrapped around a ferrite (magnetic) core. In electronics, a coil like this is called an **inductor** (symbol **L**). An inductor stores energy in a magnetic field.

The pen connects this inductor to a **capacitor** (symbol **C**), which stores energy in an electric field. Together, an inductor and a capacitor form an **LC circuit** (often called a **tank circuit**).

An LC circuit behaves a lot like a **pendulum** (or a tuning fork):

* Push a pendulum repeatedly in rhythm with its natural swing, and it builds up energy.
* Drive an LC circuit with a brief burst of alternating magnetic waves at (or near) its **resonant frequency** (typically in the hundreds of kilohertz, such as 500 kHz on Wacom Feel EMR or 750 kHz on older Wacom Bamboo tablets), and electrical energy bounces back and forth between the inductor and capacitor.
* When the tablet's burst stops, the pen's LC circuit keeps ringing briefly, radiating its own fading electromagnetic field back out into the space around it.

That natural resonance is where **Electromagnetic Resonance (EMR)** gets its name. In principle, a bare inductor and capacitor tuned to the right frequency is the simplest possible EMR pen - on some tablets it produces a detectable response that lets the tablet sense position, though many modern tablets also expect specific coil geometry and digital protocol handshakes before recognizing a valid pen.

## The alternating power and listen cycle

Because the tablet's own strong transmit burst would drown out the pen's much weaker reply, one common EMR design alternates between powering and listening:

1. **Power (transmit) phase:** The tablet energizes its loops for a brief burst, pumping energy into the pen's LC circuit.
2. **Listen (receive) phase:** The tablet stops driving the loop and listens for the fading magnetic field ringing back from the pen.

This back-and-forth cycle happens **thousands of times per second** (for example, Wacom patent US4878553A describes a 15.625 kHz switching cycle, and [Project Patchouli](https://patchouli.readthedocs.io/en/latest/) captures show transmit pulses lasting tens to hundreds of microseconds) - fast enough for the tablet to scan coils, measure position and tilt, decode pressure and button data, and still report smooth updates to your computer.

## How pen buttons and tool IDs are communicated

Position and [tilt](emr-tilt-detection.md) are inferred from the strength and shape of the signal received across the tablet's coil grid. **Pen buttons** (and [pressure](emr-pressure-detection.md)) require the pen to actively alter its signal so the tablet knows what you're doing.

Manufacturers handle this in two main ways:

* **Analog tuning shift:** Pressing a side button switches an extra capacitor into (or out of) the LC circuit, changing its tuning. The tablet can detect this as a shift in resonant frequency or as a phase shift at a fixed drive frequency (as described in Wacom patent US4786765A).
* **Two-way digital encoding:** Many pens (including Wacom Graphire/Intuos/Pro Pens and newer digital pens like XP-Pen X3) contain a tiny, ultra-low-power chip powered by the energy harvested from the tablet's field. The tablet sends timed pulse patterns to request the pen's **Tool ID** (tip vs. eraser vs. airbrush) or **Serial Number** (used for per-pen settings), and then switches to a running mode where the pen digitally encodes pressure and button states - for example, by modulating or damping its resonant signal across transmission frames.

## Where to go next

* [EMR position detection](emr-position-detection.md)
* [EMR pressure detection](emr-pressure-detection.md)
* [EMR tilt detection](emr-tilt-detection.md)
* [EMR technical resources](emr-technical-resources.md)
