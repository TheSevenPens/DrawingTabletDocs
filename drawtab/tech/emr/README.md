# EMR

## Overview

Wacom introduced EMR (Electromagnetic Resonance) technology to drawing tablets and held the foundational 1980s EMR patents (such as US4786765A and US4878553A). Those early patents expired in the mid-2000s, though Wacom continues to patent newer refinements. Today, multiple manufacturers build sophisticated EMR pens and tablets.

A useful principle to keep in mind as you read these pages: **how a pen gets power**, **how it senses nib force**, and **how it communicates data back to the tablet** are three separate design choices.

## EMR key features

* **Powering the pen and LC resonance:** With **Passive EMR**, the pen gets power wirelessly from proximity to the tablet via an LC resonant circuit. With **Active EMR**, a battery inside the pen powers it. More here: [Wireless power, LC circuits, and buttons](emr-lc-circuit.md) and [Active EMR vs Passive EMR](active-emr-vs-passive-emr.md).
* **Position detection:** How the tablet's grid of coils detects where the pen is. More here: [EMR position detection](emr-position-detection.md).
* **Hover:** Also called proximity detection. More here: [Hover](../../core/hover/README.md).
* **Pressure detection:** See [EMR pressure detection](emr-pressure-detection.md) for details - including the difference between moving-core (variable inductance) pens and separate pressure-sensor pens.
* **Tilt detection:** How the digitizer infers pen tilt from the signal shape. More here: [EMR tilt detection](emr-tilt-detection.md).
* **Barrel rotation detection:** Very rare in EMR pens. More here: [Barrel rotation](../../core/barrel-rotation.md).
* **Button presses:** How pen side buttons are signaled back to the tablet. See [Wireless power, LC circuits, and buttons](emr-lc-circuit.md#how-pen-buttons-are-communicated).

## Explanation of how EMR works

{% hint style="info" %}
**Note on the video below:** This 2022 video explains pressure using the **moving-core (variable inductance)** design, where the nib physically moves the ferrite core inside the inductor coil to shift the resonant frequency. Many EMR pens instead keep the ferrite core stationary and push the nib against a **separate pressure sensor**, often digitally encoding the pressure in the pen's signal. See [EMR pressure detection](emr-pressure-detection.md) for both designs.
{% endhint %}

{% embed url="https://youtu.be/Vv668I4LEdg" %}

## Deeper EMR technical resources

* For electronics references, patents, teardowns, and [Project Patchouli](../../resources/project-patchouli.md) (an open-source EMR digitizer and protocol documentation project), see [EMR technical resources](emr-technical-resources.md).
* Curious about building your own? See [The realities of building your own EMR pen](diy-emr-pen.md).

## Notes on EMR

### EMR concepts vs. implementation

Think of the EMR design illustrated in the video as a baseline example that demonstrates the fundamental concepts. Different manufacturers use different carrier frequencies, coil layouts, and communication protocols - which is why passive EMR pens from different brands (and even different generations of the same brand) are usually not interchangeable.

### Resonant frequency (carrier)

The **carrier frequency** (the natural rhythm of the electrical oscillation) varies by brand and generation. Documented examples include around **255 kHz** on an older battery-powered Huion PEN80, **500 kHz** on Wacom Feel / S-Pen EMR, **669 kHz** on Wacom Intuos 4 / Pro Pen Gen 1, and **750 kHz** on the Wacom Bamboo Fun (CTH-661) (sources: [scanlime - Your Wacom pen is an Electric Pendulum](https://www.youtube.com/watch?v=oKVCwPn6OPI) 2016-08-10 and [Project Patchouli](https://patchouli.readthedocs.io/en/latest/)).

### Switching speed vs. report rate

It helps to distinguish three different clocks in an EMR tablet:

* **Carrier frequency:** Hundreds of kHz (the fast oscillation of the electromagnetic wave itself).
* **Transmit/listen switching cycle:** Thousands of times per second. For example, Wacom patent US4878553A describes a 500 kHz carrier with a **15.625 kHz** switching signal, and [Project Patchouli](https://patchouli.readthedocs.io/en/latest/) oscilloscope captures on Wacom tablets show transmit pulses around **40 - 210 microseconds** and per-coil scans around **300 microseconds**.
* **Host report rate:** How often the tablet sends finished position/pressure updates ("reports") to your computer - for example, 133 reports/s on a One by Wacom or 266 reports/s on a Huion Kamvas 13.

## Other digital pen technologies

Even though EMR is the standard in dedicated drawing tablets, many other pen technologies are also on the market, such as AES, MPP, USI, and Apple Pencil tech. More here: [Digital pen tech](../digital-pen-tech.md).

### Apple Pencil

The Apple Pencil does not use EMR. Apple uses a proprietary protocol for its pen. If you are curious about what is inside an Apple Pencil, see this video: [The Verge - We did it again: X-raying the Apple Pencil with Lumafield. #shorts](https://youtube.com/shorts/M9sArtVjRps?feature=share) 2023-03-24

