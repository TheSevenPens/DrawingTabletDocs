# Color tint on edges of display

## Overview

Some pen displays exhibit a color tint (purple/lilac or yellow/orange) along the edges of the display.

## Appearance

* The tint is NOT pixelated or rough. It has a very smooth look.
* It is often seen on all four edges. I can't think of any examples on only three or fewer edges.
* Can be very faint.
* You may notice it only when colors on the screen are bright.

NOTE: The tint is greatly exaggerated in these diagrams.

<figure><img src="../../.gitbook/assets/color-tint-on-edges-1.jpg" alt=""><figcaption></figcaption></figure>

In practice, the effect is usually VERY subtle - as you can see below.

<figure><img src="../../.gitbook/assets/color-tint-on-edges-2.jpg" alt=""><figcaption></figcaption></figure>

## Examples

<figure><img src="../../.gitbook/assets/color-tint-on-edges-3.jpg" alt=""><figcaption><p>Notice that the purple tint is visible even on a pure white background - it slightly darkens the white region</p></figcaption></figure>

## When it appears

This effect can be visible the first time you use your pen display, or it can show up years later after you've been using it for a long time.

## Compared to backlight bleed

Unlike backlight bleed, the tint is often visible even on a very bright or pure white background.

## Causes

This is a hardware issue inside the display panel - not a driver or software setting. It isn't limited to laminated pen displays either (it also shows up on non-laminated TVs and monitors).

Looking at the tint alone doesn't prove which exact internal layer failed on a given unit, since different panel defects can look similar. Two well-known hardware mechanisms can produce edge tinting:

### Quantum dot film (QDEF) edge effects

On displays that use a **Quantum Dot Enhancement Film (QDEF)** backlight (often marketed as "QLED" on wide-gamut pen displays and TVs), edge tint can happen in two ways:

* **Over time (edge ingress):** A quantum dot LCD shines a blue LED backlight through a film containing red and green quantum dots to produce white light. The front and back faces of that film are sealed with barrier layers, but the cut perimeter edges can allow oxygen and moisture to slowly diffuse inward over time (accelerated by heat and humidity). As quantum dots near the perimeter degrade - for example, losing green emission faster than red - the white point can shift toward purple/magenta along the edges.
* **Out of the box:** If blue backlight leaks slightly past the unconverted edge of the quantum dot film at the perimeter, a faint bluish or purplish border can be visible from day one.

### Polarizer or lamination adhesive issues

On any LCD (including non-QLED displays), discoloration near the edges - including yellow or orange casts - can also come from the **polarizer layer** or, on laminated displays (see: [Lamination](lamination.md)), the **optically clear adhesive (OCA)** between the glass and the panel:

* The **polarizer** can delaminate, be misaligned, or degrade from heat, moisture, or pressure around the bezel.
* The **OCA adhesive** can yellow, delaminate, or experience uneven stress along the edges.

Severe polarizer failure often looks patchy or uneven, though milder aging or stress around the bezel can appear smoother.

## How often it occurs

Overall it is uncommon.

In my own collection of 30+ pen displays, only one - a Huion Kamvas 22 Plus - has developed a slight purple edge tint, and it didn't appear until 3+ years after I bought it.

## What you can do

* **Confirm it's the panel:** View a solid white or neutral gray window, move it around, and check from different viewing angles (or test a second video source). If the tint stays fixed to the same physical edge of the screen, it is panel hardware nonuniformity. Check for this early when setting up a new display (see [Inspecting a drawing tablet](../../buying/inspecting-drawtab.md)).
* **Don't expect a standard ICC profile to fix it:** Huion's support articles suggest importing a color gamut (ICC) profile. A standard ICC profile describes global color rendering across the entire display and has no separate per-edge correction, so it cannot truly eliminate a localized edge tint (at best, lower saturation may make it slightly less noticeable).
* **Return or contact support:** If a new display has a noticeable edge tint out of the box, return or exchange it within your return window rather than accepting a claim that it is "normal." If it develops while still under warranty, reach out to the manufacturer (see [Contacting support](../../basics/support.md)).
* **If it's mild and out of warranty:** When it develops years later and stays subtle, it's mostly a cosmetic annoyance near the outer edges on bright backgrounds - many people simply live with it.

## Manufacturer pages

* [Huion - How to adjust color difference on the edge of your tablet (Windows)](https://support.huion.com/en/support/solutions/articles/44002336996-how-to-adjust-color-difference-on-the-edge-of-your-tablet-by-importing-the-new-color-gamut-file-for-)
* [Huion - How to adjust color difference on the edge of your tablet (macOS)](https://support.huion.com/en/support/solutions/articles/44002345286-how-to-adjust-color-difference-on-the-edge-of-your-tablet-by-importing-the-new-color-gamut-file-mac-)

## Links

* [**r/huion - Purple edges on my kanvas 24 plus??**](https://www.reddit.com/r/huion/comments/10i3ftd/purple_edges_on_my_kanvas_24_plus/) 2023-01-21
* [**r/huion - Bought a Kamvas Pro 16 2.5K – local retailer says it comes with purple edges like this, and isn’t faulty – is that really true?**](https://www.reddit.com/r/huion/comments/vo3o5m/bought_a_kamvas_pro_16_25k_local_retailer_says_it/) 2022-06-30
* [**r/4kTV - Sony Purple Edges**](https://www.reddit.com/r/4kTV/comments/zt6kf2/sony_purple_edges/) 2022-12-22

