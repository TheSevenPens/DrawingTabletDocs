# Apple Pencil tech

## Overview

Introduced the first generation of its Apple Pencil in late 2015. Apple has published very few technical details. So largely, we don't know how it works. And what we do know comes from people who've done hardware teardowns, X-ray scans, patents that have been published, and iPadOS developer API documentation.

The one fundamental thing we do know is that the Apple Pen technology is absolutely not based on or related to EMR technology. Very different from EMR, and we believe it is similar to the AES pen technology.&#x20;

## The basics

* **Power -** The Apple Pencil is battery-powered&#x20;
* **Active electrostatic sensing - The apple pencil** emits weak electrical signals from two electrodes near the tip
  * a **tip electrode** inside the replaceable nib
  * a **ring electrode** inset behind the tip electrode.
  * The iPad's capacitive touch screen detects these signals separately from finger touches.
* **Position detection -** When an Apple Pencil is detected, the iPad scans the screen at up to 240 Hz to track the tip's X/Y position.&#x20;
* **Tilt detection** - Comparing the signal from the tip electrode against the ring electrode lets the iPad calculate tilt angle and direction (azimuth).
* **Pressure**&#x20;
  * Unlike EMR pens, pressure (force) is measured inside the Pencil and sent to the iPad over **Bluetooth**
  * **No official pressure-level count:** Apple does not publish a fixed number of pressure levels (such as 4,096 or 8,192). In iPadOS, pressure is exposed to apps as a floating-point `force` value.
* **Data sent over bluetooth**
  * Pressure
  * gestures like double-tap or squeeze
  * barrel roll (on some models)
* Bluetooth connection - Bluetooth is also required to pair the Pencil and tell the iPad which frequencies the ipad listen for.
* **Hover detection**&#x20;
  * Apple Pencil hover goes up to 12 mm on supported iPads
  * Hover is handled by the iPad's touch sensing and signal processing rather than a separate emitter in the Pencil.

## Teardowns

* iFixit: [Apple Pencil (1st generation) Teardown](https://www.ifixit.com/Teardown/Apple+Pencil+Teardown/52955) (2015-11-19)
* TechInsights: [Apple Pencil Teardown](https://www.techinsights.com/blog/apple-pencil-teardown) (2015-12-23) — includes die-level analysis of the custom STMicroelectronics high-voltage, low-current tip driver IC (`343S00008-A1`)
* TechInsights: [Deep Dive Teardown of the Apple Pencil 2nd Generation A2051](https://www.techinsights.com/products/ddt-1812-802) (2019-01-31, summary; full report is subscriber-only)
* iFixit: [Apple Pencil Pro Chip ID](https://www.ifixit.com/Teardown/Apple+Pencil+Pro+Chip+ID/173106) (2024-08-15) — full chip identification for the Apple Pencil Pro main board
* iFixit (YouTube): [iPad Pro 13" Teardown and Apple Pencil Pro Destruction](https://www.youtube.com/watch?v=V8oN2CjJeoE) (2024-05-18)
* TechInsights: [Apple Pencil Pro 2024 (A2538) Teardown](https://www.techinsights.com/blog/apple-pencil-pro-2024-a2538-teardown) (summary; full report is subscriber-only)

## X-rays

* Creative Electron: [What's inside the NEW Apple Pencil Pro?](https://creativeelectron.com/whats-inside-the-new-apple-pencil-pro/) — X-ray imaging of the Apple Pencil Pro internals
* Matsusada Precision: [Stylus Pen Internal Structures — X-ray Inspection](https://www.matsusada.com/application/xs/stylus-pen/) — microfocus X-ray comparison of Apple Pencil, Surface Pen, and Wacom pen internals

## Key Apple patents

* [US8928635B2 — Active stylus](https://patents.google.com/patent/US8928635B2/en) — active tip electrode capacitively coupling with a capacitive touch panel
* [US10025401B2 — Active stylus ring electrode](https://patents.google.com/patent/US10025401B2/en) — tip electrode and ring electrode operating at different frequencies to determine tilt and orientation
* [US8638320B2 — Stylus orientation detection](https://patents.google.com/patent/US8638320B2/en) — determining tilt angle, tilt direction, and rotation from capacitive images
* [US10627923B2 — Stylus for electronic devices](https://patents.google.com/patent/US10627923B2/en) — tip force sensor detecting mechanical motion/deformation
* [US10691209B2 — Stylus with haptic feedback for texture simulation](https://patents.google.com/patent/US10691209B2/en) — tip force sensing paired with haptic feedback

## Technical explainers

* Highlights: [How Does the Apple Pencil Work?](https://highlightsapp.net/wiki/apple-pencil-stylus/) — accessible technical overview covering active electrostatic sensing, tip/ring electrodes, Bluetooth's role, hover, and how third-party styluses like the Logitech Crayon work
* Apple WWDC 2016 (Session 220): [Leveraging Touch Input on iOS](https://nonstrict.eu/wwdcindex/wwdc2016/220/) — explains how iPadOS combines 240 Hz screen tracking with Bluetooth-delivered pressure updates
