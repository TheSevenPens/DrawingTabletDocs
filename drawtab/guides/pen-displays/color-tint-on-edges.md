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

This is a hardware issue inside the display panel — not a driver or software setting. It isn't limited to laminated pen displays either (it also shows up on non-laminated TVs and monitors).

There are two main hardware causes behind it:

### Quantum dot film (QDEF) edge ingress

For displays that use a **Quantum Dot Enhancement Film (QDEF)** backlight (often marketed as "QLED" — including models like the Huion Kamvas 22 Plus, Kamvas 24 Plus, and Kamvas Pro 16 2.5K, as well as many QLED TVs), the best-documented cause of a smooth tint on all four edges is **edge ingress**:

* A quantum dot LCD shines a blue LED backlight through a film containing red and green quantum dots to produce white light.
* The front and back faces of that film are sealed with barrier layers, but the cut perimeter edges are vulnerable to oxygen and moisture slowly diffusing inward over time (accelerated by heat and humidity).
* As the quantum dots near the perimeter degrade — often unevenly between red and green — the backlight's white point shifts around all four edges, creating a smooth purple/magenta or yellow/orange border that shows up most clearly on bright or white backgrounds.

### Polarizer or lamination adhesive issues

On any LCD (including non-QLED displays), discoloration near the edges can also come from the **polarizer layer** or, on laminated displays (see: [Lamination](lamination.md)), the **optically clear adhesive (OCA)** between the glass and the panel.

The polarizer or adhesive might:

* delaminate (separate from the rest of the display)
* be oriented incorrectly
* be damaged by heat or moisture
* be stressed by pressure around the bezel

Severe polarizer failure often looks more patchy or uneven, though milder aging or stress around the edges can appear smoother.

## How often it occurs

Overall it is uncommon.

Out of 30+ pen displays I own, only one — a Huion Kamvas 22 Plus — has developed a slight purple edge tint, and it didn't appear until 3+ years after I bought it.

## What you can do

* **Check for it early:** View a solid white screen when you first set up a new pen display (see [Inspecting a drawing tablet](../../buying/inspecting-drawtab.md)).
* **Don't expect an ICC profile to fix it:** Huion's support articles suggest importing a custom ICC profile to reduce saturation. Because an ICC profile adjusts colors globally across the entire screen, it cannot truly fix a localized edge tint (at best, it may make it slightly less noticeable).
* **Return or contact support:** If a new display has a noticeable edge tint out of the box, return or exchange it within your return window rather than accepting a claim that it is "normal." If it develops while still under warranty, reach out to the manufacturer (see [Contacting support](../../basics/support.md)).
* **If it's mild and out of warranty:** When it develops years later and stays subtle, it's mostly a cosmetic annoyance near the outer edges on bright backgrounds — many people simply live with it.

## Manufacturer pages

* [Huion - How to adjust color difference on the edge of your tablet (Windows)](https://support.huion.com/en/support/solutions/articles/44002336996-how-to-adjust-color-difference-on-the-edge-of-your-tablet-by-importing-the-new-color-gamut-file-for-)
* [Huion - How to adjust color difference on the edge of your tablet (macOS)](https://support.huion.com/en/support/solutions/articles/44002345286-how-to-adjust-color-difference-on-the-edge-of-your-tablet-by-importing-the-new-color-gamut-file-mac-)

## Links

* [**r/huion - Purple edges on my kanvas 24 plus??**](https://www.reddit.com/r/huion/comments/10i3ftd/purple_edges_on_my_kanvas_24_plus/) 2023-01-21
* [**r/huion - Bought a Kamvas Pro 16 2.5K – local retailer says it comes with purple edges like this, and isn’t faulty – is that really true?**](https://www.reddit.com/r/huion/comments/vo3o5m/bought_a_kamvas_pro_16_25k_local_retailer_says_it/) 2022-06-30
* [**r/4kTV - Sony Purple Edges**](https://www.reddit.com/r/4kTV/comments/zt6kf2/sony_purple_edges/) 2022-12-22

