# EMR pressure detection

## Pressure detection

When you draw, the pen senses **force** pushing on the nib and sends a value to the tablet that drawing apps report as "pressure."

There are two main mechanical designs used to measure nib force in EMR pens. Both have two things in common:

* The force is sensed inside the pen.
* That reading is transmitted wirelessly to the tablet.

The difference is in how the nib's force is converted into an electrical change - and separately, whether the pen transmits that value in an **analog** or **digital** way.

## Separate force-sensor design (stationary ferrite core)

In this design, the nib passes through the hollow ferrite rod and pushes against a separate force/pressure sensor (often a variable capacitor) deeper inside the pen. The ferrite rod itself does **not** move.

Depending on the pen, the sensor reading is then sent to the tablet in one of two ways:

* **Digital encoding:** A tiny low-power chip inside the pen (such as a custom Wacom ASIC or a low-power microcontroller like the TI MSP430 documented in Wacom Intuos 3 and XP-Pen X3 teardowns) reads the pressure sensor and digitally encodes the pressure (along with button presses) into the pen's electromagnetic signal. Digitizing the reading inside the pen makes it much less sensitive to hover distance, temperature drift, and analog tuning drift.
* **Analog resonance shift:** A variable-capacitor sensor directly shifts the LC circuit's resonant frequency (or phase) as you press harder - still without moving the ferrite core. (Wacom patented variable-capacitor pressure sensors behind a stationary core as early as the mid-1990s, e.g., US5576502.)

## Moving magnetic core design (variable inductance)

In this design, the nib goes into the hollow ferrite rod and does not come out the other side - it is firmly coupled to the ferrite rod. As you press on the nib, the ferrite rod moves inside the coil, which changes the coil's inductance and shifts the resonant frequency of the LC circuit. That frequency shift is sensed by the tablet and translated into pressure.

Because the pressure reading relies directly on analog frequency tuning, moving-core and purely analog FM pens can be more prone to zero-point drift and temperature sensitivity over time compared to digitally encoded designs.

## Video

In a video I published in 2022 ([**How do EMR pens work**](https://www.youtube.com/watch?v=Vv668I4LEdg) 2022-02-14), I illustrated the **moving-core (variable inductance)** technique, where moving the ferrite core alters the resonant frequency of the LC circuit.

Many EMR pens instead use a separate force sensor with a stationary ferrite core, which is generally considered more consistent.

<figure><img src="../../.gitbook/assets/emr-pressure-detection-1.png" alt=""><figcaption></figcaption></figure>

An example of a moving-core EMR pen design can be seen in [Huion PEN80 teardown](../../guides/pens/pen-teardown-huion-pen80.md).

