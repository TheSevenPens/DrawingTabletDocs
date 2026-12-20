# EMR

## Overview

Wacom introduced EMR (Electromagnetic Resonance) technology to drawing tablets and held the core EMR patents. Those patents have expired, and other manufacturers can now build increasingly sophisticated EMR designs that rival Wacom products.

## EMR key features

* **Powering the pen and LC resonance:** With **Passive EMR**, the pen gets power wirelessly from proximity to the tablet via an LC resonant circuit. With **Active EMR**, a battery inside the pen powers it. More here: [Wireless power, LC circuits, and buttons](emr-lc-circuit.md) and [Active EMR vs Passive EMR](active-emr-vs-passive-emr.md).
* **Position detection:** How the tablet's grid of coils detects where the pen is. More here: [EMR position detection](emr-position-detection.md).
* **Hover:** Also called proximity detection. More here: [Hover](../../core/hover/README.md).
* **Pressure detection:** See [EMR pressure detection](emr-pressure-detection.md) for details — it also clarifies the pressure detection shown in the video below, which depicts a much older method.
* **Tilt detection:** How the digitizer infers pen tilt from the signal shape. More here: [EMR tilt detection](emr-tilt-detection.md).
* **Barrel rotation detection:** Very rare in EMR pens. More here: [Barrel rotation](../../core/barrel-rotation.md).
* **Button presses:** How pen side buttons are signaled back to the tablet. See [Wireless power, LC circuits, and buttons](emr-lc-circuit.md#how-pen-buttons-are-communicated).

## Explanation of how EMR works

{% hint style="info" %}
**Note on the video below:** This 2022 video's explanation of **pressure** describes an older EMR pen design where the nib physically moves the ferrite core inside the inductor coil, shifting the resonant frequency of the pen's signal. Modern EMR pens keep the ferrite core stationary and use a separate pressure sensor, typically digitally encoding pressure into the signal coming from the pen. See [EMR pressure detection](emr-pressure-detection.md) for the updated explanation.
{% endhint %}

{% embed url="https://youtu.be/Vv668I4LEdg" %}

## Deeper EMR technical resources

* If you want to go deeper into the electronics, patents, and teardowns behind EMR, see [EMR technical resources](emr-technical-resources.md).
* Curious about building your own? See [The realities of building your own EMR pen](diy-emr-pen.md).

## Notes on EMR

### EMR concepts vs. implementation

Think of the EMR design illustrated in the video as a baseline example that demonstrates the fundamental concepts. Different manufacturers tweak this design in their implementations.

### Resonant frequency

The exact resonant frequency used by an EMR pen varies by brand and generation, typically sitting in the hundreds of kilohertz (commonly around 250–750+ kHz). For example, the Wacom Bamboo Fun tablet (CTH-661) operates around 750 kHz (source: the last 10 seconds of this scanlime video: [scanlime - Your Wacom pen is an Electric Pendulum](https://www.youtube.com/watch?v=oKVCwPn6OPI) 2016-08-10).

### How fast does the tablet switch between sensing the pen and sending it power?

Exact timings vary by manufacturer and aren't publicly documented, but it happens much faster than a typical pen report rate of 200–300+ Hz. Because the digitizer has to run multiple power-and-listen cycles across its coils and decode pressure/button data for each reported position, the switching happens **thousands of times per second**.

## Other digital pen technologies

Even though EMR is the standard in dedicated drawing tablets, many other pen technologies are also on the market, such as AES, MPP, USI, and Apple Pencil tech. More here: [Digital pen tech](../digital-pen-tech.md).

### Apple Pencil

The Apple Pencil does not use EMR. Apple uses a proprietary protocol for its pen. If you are curious about what is inside an Apple Pencil, see this video: [The Verge - We did it again: X-raying the Apple Pencil with Lumafield. #shorts](https://youtube.com/shorts/M9sArtVjRps?feature=share) 2023-03-24

