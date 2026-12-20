# Inspecting a drawing tablet

## Overview

This is a list of things to check when you (a) first set up your drawing tablet or (b) have an opportunity to inspect a tablet before purchasing it.

Checking these things - ideally well within your return window - will save you a lot of headaches and disappointment later on.

## Testing before you set up the tablet

* Tablets usually come with a list of included items - things like cables, cleaning cloths, pen nibs, etc. This list may be printed on the box, on a paper inside the box, or on the tablet brand's website. Verify that you have everything you're supposed to have.
* Verify the model number on the tablet itself matches what you ordered (especially for used or refurbished units). More here: [Finding the model number of your drawing tablet](../guides/general/finding-tablet-model-number.md).
* Examine the surface carefully with your eyes. You're looking for scratches or areas where the surface is worn. If it's a new tablet, you shouldn't see anything like that.
* Scratches can sometimes be hard to see, so try shining a bright light across the surface at an angle to reveal them.
* Check the pen itself: make sure the side buttons click cleanly (not stuck or overly loose), the nib sits securely without unusual wobble or rattle, and (on used tablets) a broken nib isn't jammed inside.

## Getting prepared for functional testing

To test that the tablet actually works, you'll need to set it up. Follow this guide: [Getting started with a drawing tablet](../basics/getting-started.md).

Then install any applications you need. I strongly suggest installing [Krita](../catalog/apps/krita.md) from [krita.org](https://krita.org). It's free and behaves consistently, making it an ideal application for testing drawing tablet functionality. Even if you don't plan to use Krita regularly, it's a very useful troubleshooting tool - its built-in **Tablet Tester** under *Settings > Configure Krita > Tablet Settings* bypasses Krita's brush engine and global pressure curve so you can see the tablet events reaching Krita directly (keep in mind the tablet driver may still apply its own curve).

Keep mobile phones away - they can interfere with tablet operation. Make sure there isn't anything magnetic underneath the tablet (some stands use magnets) and don't place the tablet on top of an electronic device like a laptop, since magnets and metal can disturb the digitizer's field and shielding. If tracking seems erratic, move nearby phones or magnetic stands away and retest. More here: [Electromagnetic Interference](../guides/general/electromagnetic-interference.md).

## Basic functional testing

### Connectivity and ports

* Conduct the tests with a wired connection first.
* Gently wiggle the plugged-in cable(s) near the tablet's ports to make sure the ports aren't loose and don't cause disconnects or display flicker.
* If your tablet supports wireless, verify it works over a wireless connection as well, and confirm that the battery charges properly.

### Drawing, pressure, and hover

* Check hover tracking: move the pen just above the surface without touching it. The pointer should track smoothly and should **not** register clicks or draw strokes while hovering. If it does, see [TSG: Pen draws while hovering](../troubleshoot/tsg-pen-draws-while-hovering.md).
* Check if the pen can draw in all locations on the active area.
  * Draw lots of lines all over the surface. Make sure there are no dead zones or gaps where you can't draw and that the pen position is accurately tracked.
* Check if pressure ramps smoothly from 0% to 100%.
  * First do this in the driver - it usually has a region where you can test pressure.
  * Then do this in an application. I suggest using Krita with a pressure-sensitive brush (or Krita's Tablet Tester to isolate brush settings).
  * Draw several strokes ramping from feather-light to comfortably firm and back down - don't press unusually hard just to force 100%, and check your driver's pressure curve before treating a missing endpoint as a defect.
  * Make sure the pen isn't "stuck" at 0% or 100% pressure.
  * A small initial step at the very start of a stroke is normal for EMR pens due to [Initial Activation Force (IAF)](../core/pressure/iaf.md). You can use [pressure curves](../core/pressure/pressure-curves/README.md) to adjust how strokes feel, though a curve cannot eliminate the physical minimum activation force (more here: [Drawing at low physical pressure](../core/pressure/drawing-low-pressure.md)). However, a **large jump** to high pressure on light touches, repeated dropouts, or intermittent spikes is not normal - compare the driver test with Krita (or another pen if available) to rule out a faulty pen.
* If your tablet supports [tilt](../core/tilt/README.md), check that it works in all directions.
  * Use a tilt-enabled brush (or Krita's Tablet Tester), draw some strokes, and tilt the pen in different directions.
  * Do this in multiple locations across the active area.

### Pen buttons, express keys, and touch

* Test the [pen buttons](../guides/pens/pen-buttons.md) (and the tail eraser, if your pen has one) to make sure each registers reliably.
* Check if all [auxiliary inputs](../core/expresskeys/README.md) (express keys, dials, touch rings, or remotes) work. A quick way to test buttons is to map them to keypresses, then open a notepad app and press them to see if they type the expected characters.
* If your tablet supports [touch](../guides/touch/README.md), test multi-touch gestures (pinch to zoom, pan, rotate), verify any physical touch on/off switch works, and check that palm rejection behaves reasonably.

## Surface

Take your pen and move it around the surface.

There should be no rough patches and no cuts or scratches deep enough to feel through the pen. More here:

* [Surface wear on pen tablets](../guides/maintain/surface-wear-pen-tablets.md)
* [Surface wear on pen displays](../guides/maintain/surface-wear-pen-displays.md)

## Pen display features

### Pen tracking accuracy

* Look straight down at the pen tip (to avoid viewing-angle [parallax](../guides/pen-displays/parallax.md)) with the pen held vertically and not moving, and check that the pointer is close to the tip of the pen. If there is a consistent offset across the whole screen, try running [pen position calibration](../guides/customizing/calibrate-pen-position.md) in the driver first.
* Keep the nib planted at one spot, tilt the pen to about a 45-degree angle, and move the **tail** of the pen in a full circle (keeping the tip fixed) to check that [tilt compensation](../core/tilt/tilt-compensation.md) is working. A little drift is normal, but the pointer shouldn't deviate too far from the tip.
* All pen displays have some minor edge and corner inaccuracy in pen tracking. Check how much there is across the center, edges, and corners against your model's expected tolerances and verify you're OK with it.

### Display quality and hardware

* Confirm your OS is driving the display at its **native resolution and refresh rate**.
* Check for stuck or [dead pixels](../guides/pen-displays/dead-pixels.md) using solid red, green, blue, black, and white screens.
* Check for basic color, brightness, and backlight uniformity (view a solid black screen on LCDs to spot heavy backlight bleed, and inspect for any dust or debris trapped under the glass).
* Check for [PWM flicker](../core/pwm-flicker.md) at low brightness if you are sensitive to screen flicker.
* All tablets have some [pointer lag](../core/pointer-lag.md) - it's more noticeable on pen displays because the pointer sits right under the nib. Check with brush stabilization/smoothing turned off (since smoothing trails the pointer) and verify you're OK with the amount this display has.
* Verify that you're OK with the [anti-glare sparkle](../guides/pen-displays/ag-sparkle.md) on the screen. Some people are very sensitive to this.
* Verify that the display does not have a color tint on the edges (check on a solid white and neutral gray screen). More here: [Color tint on edges of display](../guides/pen-displays/color-tint-on-edges.md).
* If the display has built-in fold-out legs or an included stand, make sure the hinges hold firmly under drawing pressure.
* Let the display run for a while to confirm that screen warmth and any fan noise are acceptable to you.

