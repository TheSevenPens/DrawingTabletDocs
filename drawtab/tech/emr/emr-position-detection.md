# EMR position detection

## Overview

The starting point for understanding EMR is learning how the tablet detects the position of the pen. Once this is known, many other aspects of the tablet can be understood.

The tablet and pen are communicating with each other. They swap between listening and transmitting an electromagnetic signal many times a second. This document focuses on the pen producing an electromagnetic signal that the tablet detects.

Please keep in mind, this is a simplified, conceptual explanation. Naturally, the description leaves out many details.

## The EMR sensor (aka the digitizer)

The fundamental component of a drawing tablet is the EMR sensor. The more common name for this is **digitizer**.

The digitizer is a printed circuit board (PCB) that contains:

* Some chips
* Some firmware code running in some of these chips
* A set of coils (wires) laid out on the PCB. The coils that are laid out vertically are clearly visible. The horizontal coils are partially visible as darker regions on the green PCB.

This is the top of the Wacom digitizer used in the Wacom Intuos Pen Small (CTL-480). This is a smaller version of a [much larger image](https://commons.wikimedia.org/wiki/File:Wacom_ctl480_sensor_pcb_top.JPG) on Wikimedia Commons.

<figure><img src="../../.gitbook/assets/emr-position-detection-1.jpg" alt=""><figcaption></figcaption></figure>

The bottom of the digitizer is below. You can see the [larger version here](https://commons.wikimedia.org/wiki/File:Wacom_ctl480_inside.JPG).

<figure><img src="../../.gitbook/assets/emr-position-detection-2.jpg" alt=""><figcaption></figcaption></figure>

The digitizer has a backing sheet underneath it (visible at the top of the photo). On EMR tablets, this is typically a **magnetic shielding layer** - a thin **ferrite sheet** combined with a conductive copper or aluminum foil layer (see [Project Patchouli - Back-side Shielding](https://patchouli.readthedocs.io/en/latest/)). It blocks electromagnetic interference from below (such as a laptop or a pen display's LCD electronics) and helps keep hover height and tracking stable.

In this view you can see chips on the digitizer PCB attached to other components inside the tablet.

Now that we know what the digitizer looks like, by exploring position detection, we can understand what we are seeing.

## Detecting a signal with a coil

The coil is a printed wire loop that extends from a digitizer chip.

NOTE:

* A real digitizer will have multiple chips, but in these diagrams only 1 or 2 chips are shown.
* The wire does not look like what you might think of as a "coil". If you look up an electromagnetic component called an "inductor" you'll realize why it has this name. See [Wireless power, LC circuits, and buttons](emr-lc-circuit.md) for more detail on inductors and LC circuits in EMR pens.

<figure><img src="../../.gitbook/assets/emr-position-detection-3.png" alt=""><figcaption></figcaption></figure>

If the pen is sending an electromagnetic signal and is near the loop, its changing magnetic field will induce a voltage (and current in the closed loop). This is called electromagnetic induction - meaning a changing current in one coil creates a signal in another loop via a magnetic field, even though they are not touching. The chip registers the strength of this signal - I draw it as a light blue bar near the detector. The closer the pen is, the stronger the signal (though tilt and hover height also affect the reading). If the pen is far enough away, there really isn't any signal detected on the loop.

<figure><img src="../../.gitbook/assets/emr-position-detection-4.png" alt=""><figcaption></figcaption></figure>

Key points:

* At this stage, the signal on the loop tells us something about how close the pen is, but nothing else.
* The loop is oriented vertically, so it doesn't know the vertical position of the pen. The pen could be on the top or the middle or near the bottom and the loop wouldn't know it.

## An array of coils

Let's have multiple loops next to each other in a row horizontally. Each loop can be read to measure the signal from the pen (real digitizers typically scan through loops one or a few at a time using a multiplexer). The signal strength is different for each loop depending on how far away the pen is from that specific loop.

<figure><img src="../../.gitbook/assets/emr-position-detection-5.png" alt=""><figcaption></figcaption></figure>

The pen is right on top of one loop so it has the strongest signal. As loops are further from the pen the strength diminishes. And of course some loops essentially don't detect any signal.

The loops are going up and down, but the set of loops are arranged horizontally. This arrangement means that they can detect the horizontal location of the pen, but again they have no idea where the pen is vertically.

## A grid of coils

Before we continue, I'm going to draw the loops in a simpler way. It will look like I am drawing them as a wire just sticking out of the detector, but really think of them as looping back into the detector (with each light blue bar showing what that loop picks up). Drawing it this way will make looking at the later diagrams a bit easier.

<figure><img src="../../.gitbook/assets/emr-position-detection-6.png" alt=""><figcaption></figcaption></figure>

Now we are going to have two arrays of coils. One is a horizontal array like we had above. But the other array is oriented vertically.

<figure><img src="../../.gitbook/assets/emr-position-detection-7.png" alt=""><figcaption></figcaption></figure>

Now we are going to put these arrays on top of each other.

<figure><img src="../../.gitbook/assets/emr-position-detection-8.png" alt=""><figcaption></figcaption></figure>

I must stress this: even though the diagram makes it look like the horizontal and vertical loops are touching, they are not touching at all. They are on separate insulated PCB layers (and in real digitizers, loops can even overlap on separate layers without shorting).

## Basic position detection

With the loops arranged horizontally and vertically, the digitizer can detect the position of the pen. The vertical loops detect the horizontal (x) position. The horizontal loops detect the vertical (y) position.

Again notice that multiple loops in each dimension are detecting the signal for the pen.

In the diagram below, the pen coincidentally is right on top of one vertical loop and one horizontal loop. As a result, there is a single strong peak signal for both the horizontal and vertical components.

<figure><img src="../../.gitbook/assets/emr-position-detection-9.png" alt=""><figcaption></figcaption></figure>

## Interpolation of position

Drawing tablets do not have thousands of loops - depending on the tablet size, they typically have tens to around a hundred loops along each axis (for example, Wacom patent US4878553A illustrates 48 loops on the X axis).

The consequence of this relatively sparse arrangement of loops is that the vast majority of the time, the pen is NOT exactly on top of a specific loop. It's almost always between two loops.

Also, only a small number of nearby loops detect the pen. For example, in any given dimension it could be only 3 to 5 loops that pick up a strong signal.

<figure><img src="../../.gitbook/assets/emr-position-detection-10.png" alt=""><figcaption></figcaption></figure>

In the symmetric upright case above, the pen is exactly in-between two horizontal loops and exactly in-between two vertical loops. So now in both the horizontal and vertical directions, there isn't a single strong signal - two signals in each direction have the same value. The tablet can infer that the pen is right between loops in both directions.

And of course, the pen may not be exactly on or exactly in between loops, as shown below.

<figure><img src="../../.gitbook/assets/emr-position-detection-11.png" alt=""><figcaption></figcaption></figure>

To pinpoint the exact position between loops, EMR digitizers use **quadratic (parabolic) interpolation**: taking the **3 strongest adjacent loops** and fitting a simple curve through their signal strengths to calculate the exact peak (as described in Wacom patent US4678870A and documented in [Project Patchouli](https://patchouli.readthedocs.io/en/latest/)).

And how does even a large tablet stay fast at 200+ reports per second without scanning every loop on the board every time? Real digitizers use **spatial locality**: they scan the entire grid once when the pen first enters hover range, and after that they only scan a small local window (such as 5×5 or 7×7 loops) centered on the pen's last known position, sliding that window as you draw. Many digitizers (such as Wacom and XP-Pen) also read X and Y loops on two parallel receiver channels at the same time to double scan speed.

In terms of reported coordinate resolution, many EMR tablets report 5080 lines per inch (LPI) - 200 coordinate steps per millimeter - while some entry-level models (such as the One by Wacom) report 2540 LPI (100 steps per millimeter). Keep in mind that LPI is the reported coordinate resolution, not guaranteed physical accuracy (which is typically around ±0.25 - 0.5 mm near the center - still remarkably good).

## Position at the corners and edges

When the pen is in the middle of the tablet, there are plenty of loops around it to detect the pen.

But when the pen moves to the edge or corner of the grid, fewer loops are available on one or both sides.

<figure><img src="../../.gitbook/assets/emr-position-detection-12.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/emr-position-detection-13.png" alt=""><figcaption></figcaption></figure>

With fewer loops detecting the pen in this scenario, the tablet has less data to work with to estimate the pen's position. On most tablets - most visibly on pen displays - accuracy degrades near the edges and corners (within a few millimeters of the border), where the pointer may start drifting away from the tip of the pen (many manufacturers spec a larger error tolerance at the corners, such as ±3 mm vs. ±0.5 mm at the center).

This loss of accuracy near the edges is typical across drawing tablets, even high-end professional ones.

Tablet manufacturers try to counteract this a little bit. The surface of the tablet will usually mark out the corners of the active area.

We represent the active area as a red box in this diagram. You'll notice that the active area is not the full size of the grid. Instead, it is inset a little bit. This helps the tablet identify the pen's position within what you see as the active area.

<figure><img src="../../.gitbook/assets/emr-position-detection-14.png" alt=""><figcaption></figcaption></figure>
