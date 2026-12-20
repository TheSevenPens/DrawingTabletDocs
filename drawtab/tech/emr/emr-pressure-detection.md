# EMR pressure detection

## Pressure detection

There are two main designs used to measure pressure in EMR pens. Both have two things in common:

* The pressure is measured inside the pen.
* That pressure information is transmitted to the tablet.

Their difference is in the physical mechanism used to detect pressure.

## Modern design

In the **modern technique**, the nib passes through the hollow ferrite rod and pushes against a separate pressure sensor deeper inside the pen. The ferrite rod itself does **not** move.

Depending on the pen, the pressure reading is then sent to the tablet in one of two ways:

* **Digital encoding (most common in modern pens):** A tiny low-power chip inside the pen reads the pressure sensor and digitally encodes the pressure (along with button presses) into the electromagnetic signal from the coil, which the tablet decodes.
* **Analog frequency shift:** A variable-capacitor pressure sensor directly alters the LC circuit's resonant frequency as you press harder — still without moving the ferrite core.

## Old design

In the **older technique**, the nib goes into the hollow ferrite rod but does not come out the other side — it is firmly embedded in the ferrite rod. As the nib moves, so does the ferrite rod. Moving the ferrite rod inside the coil changes the coil's inductance and therefore shifts the resonant frequency of the LC circuit. That change in frequency is sensed by the tablet and translated into pressure.

## Video

In a video I published in 2022 ([**How do EMR pens work**](https://www.youtube.com/watch?v=Vv668I4LEdg) 2022-02-14), I showed this older moving-ferrite-core technique, where moving the ferrite core alters the resonant frequency of the LC circuit.

Modern designs use a dedicated pressure sensor with a stationary ferrite core, which is much more reliable and consistent.

<figure><img src="../../.gitbook/assets/emr-pressure-detection-1.png" alt=""><figcaption></figcaption></figure>

An example of the older moving-ferrite-core EMR pen design can be seen in [Huion PEN80 teardown](../../guides/pens/pen-teardown-huion-pen80.md).

