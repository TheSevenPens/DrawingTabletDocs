# EMR tilt detection

## Overview

EMR pens do NOT report the pen's tilt to the tablet. For example, the pen doesn't tell the tablet, "I am tilted by 5 degrees."

Instead, an EMR digitizer can detect the tilt of the pen just by examining the strength and shape of the signal the digitizer coils receive from the pen.

## Details

You can think of the pen's coil as acting like a tiny bar magnet. When the pen is held perpendicular to the tablet, one end points straight down at the surface, so the digitizer detects a signal with one centered peak.

<figure><img src="../../.gitbook/assets/image (61).png" alt=""><figcaption></figcaption></figure>

As the pen tilts, the magnetic field leans out to the side, producing an asymmetric signal with two peaks.

<figure><img src="../../.gitbook/assets/image (62).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (63).png" alt=""><figcaption></figcaption></figure>

The work for the EMR sensor and tablet firmware is to detect those two signal peaks and disambiguate them.

Once the two peaks and their relative strengths and positions are known, the direction of tilt and amount of tilt can be calculated and reported to the computer.

The specific algorithm to do this has, to my knowledge, never been publicly revealed. But those familiar with signal processing will have a good idea of how tilt is extracted from this signal shape.

## How tilt is reported to the computer

Tilt is reported in one of two equivalent ways — two sets of angles: **Azimuth/Altitude** or **X/Y tilt**.

We'll begin with Azimuth and Altitude because, despite the names, they are easy to understand. If we think of a tilted pen as "leaning," then:

* **Azimuth** = Lean direction (0°–360° around the tablet)
* **Altitude** = Lean amount (typically 90° when held straight up, decreasing toward 0° as the pen leans flat)

<figure><img src="../../.gitbook/assets/image (58).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (59).png" alt=""><figcaption></figcaption></figure>

Now that you understand Azimuth and Altitude, **X/Y tilt** is just another equivalent way of describing it, where tilt is described as how much lean the pen has along the X and Y axes of the tablet (0° when held straight up, increasing in the positive or negative direction as you lean — typically up to ±60°).

<figure><img src="../../.gitbook/assets/image (60).png" alt=""><figcaption></figcaption></figure>

