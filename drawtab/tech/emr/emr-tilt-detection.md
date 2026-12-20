# EMR tilt detection

## Overview

EMR pens do NOT report the pen's tilt to the tablet. For example, the pen doesn't tell the tablet, "I am tilted by 5 degrees."

Instead, an EMR digitizer detects the tilt of the pen by examining the strength and shape of the signal the digitizer loops receive from the pen.

## Details

You can think of the pen's coil as acting like a tiny bar magnet. When the pen is held straight up (perpendicular to the tablet), the signal picked up by the nearby loops is symmetric around the strongest central peak.

As you lean the pen, the magnetic field tilts to the side and the pattern picked up by nearby loops becomes uneven - the side lobes on either side of the main peak become asymmetric. By comparing the signals on either side of the strongest response, the tablet can estimate which way and how far the pen is leaning.

*Note: The diagrams below are simplified illustrations of how a symmetric upright signal becomes asymmetric as the pen leans.*

<figure><img src="../../.gitbook/assets/image (61).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (62).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (63).png" alt=""><figcaption></figcaption></figure>

While the exact shipping firmware algorithms are proprietary, Wacom's public patents (such as [US5748110A](https://patents.google.com/patent/US5748110A/en)) describe the general approach of comparing the main peak and side peaks to calculate tilt direction and angle.

Because tilting the pen also moves the coil slightly away from the physical pen tip, the reported cursor position would shift if left uncorrected - that is why tablets apply [tilt compensation](../../core/tilt/tilt-compensation.md).

## How tilt is reported to the computer

Tilt is reported in one of two equivalent conventions - two sets of angles: **Azimuth/Altitude** or **X/Y tilt**.

We'll begin with Azimuth and Altitude because, despite the names, they are easy to understand. If we think of a tilted pen as "leaning," then:

* **Azimuth** = Lean direction (0° to 360° around the tablet; when the pen is completely upright, azimuth has no unique physical direction)
* **Altitude** = Lean amount measured from the tablet surface (90° when held straight up, decreasing toward 0° as the pen leans flat - though with a typical hardware tilt limit of around 60° from vertical, most pens stop reporting below about 30° altitude)

<figure><img src="../../.gitbook/assets/image (58).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (59).png" alt=""><figcaption></figcaption></figure>

Now that you understand Azimuth and Altitude, **X/Y tilt** is an equivalent way of describing it, where tilt is reported as how much the pen leans along the X and Y axes of the tablet (0° when held straight up; standard APIs like Pointer Events allow up to ±90°, while most drawing tablet hardware supports up to about ±60° from vertical).

<figure><img src="../../.gitbook/assets/image (60).png" alt=""><figcaption></figcaption></figure>

