# Using drawing tablets with ChromeOS devices

## Overview

Very few pen tablets and pen displays work well with ChromeOS devices such as Chromebooks. Some do not work at all, and many lose features such as pressure, tilt, or proper display mapping.

<mark style="color:red;">**I DO NOT RECOMMEND USING CHROMEBOOKS WITH A DRAWING TABLET**</mark>.

## Feature availability: ChromeOS versus desktop computer

Connecting your tablet to a desktop computer (Windows or macOS) with the manufacturer's tablet driver installed gives you **all** the capabilities of your tablet.

Connecting your tablet to a Chromebook - even when the tablet is officially supported - only gives you **some** of those capabilities, because manufacturer tablet drivers do not exist for ChromeOS.

| Feature                                    | Status on desktop OS with driver installed | Status on ChromeOS                                                                      |
| ------------------------------------------ | ------------------------------------------ | --------------------------------------------------------------------------------------- |
| Pressure curves in driver                  | AVAILABLE                                  | NOT SUPPORTED - rely on pressure curve settings inside your drawing app                 |
| Display Toggle for multi-monitor scenarios | AVAILABLE                                  | NOT SUPPORTED                                                                           |
| Configuring tablet buttons                 | AVAILABLE                                  | Partial support via ChromeOS Settings (varies by tablet; dials/wheels not supported)    |
| Configuring pen buttons                    | AVAILABLE                                  | Partial support via ChromeOS Settings (varies by tablet)                                |
| On-screen shortcut menus                   | AVAILABLE                                  | NOT SUPPORTED                                                                           |
| Force Proportions                          | AVAILABLE                                  | NOT SUPPORTED                                                                           |

## Why these limitations exist

Like Android, ChromeOS is a locked-down, Linux-based operating system that does not allow installing third-party manufacturer tablet drivers. A drawing tablet only works on a Chromebook if:

* The tablet's firmware exposes a standard USB pen interface (or a Chromebook-compatible mode), **or**
* The Linux kernel shipped with that Chromebook and ChromeOS version already includes built-in support for that tablet.

In addition, Chromebooks can run **web apps**, **Android apps**, and **Linux (Crostini) apps**, and pen features such as pressure, tilt, and hover do not always pass through identically across all three environments (Linux apps on ChromeOS have historically had particularly inconsistent pen pressure support).

## Compatibility

**You MUST verify compatibility** with your tablet manufacturer before buying. Look specifically for Google's **Works With Chromebook** certification when possible, as certified models are tested against ChromeOS's built-in drivers.

**You MUST verify compatibility** for **SPECIFIC COMBINATIONS** of:

* Chromebook model
* ChromeOS version
* Drawing tablet model
* Drawing apps (web, Android, or Linux)

I suggest also checking reports from other users with your exact tablet model to see what their real-world experience has been. Not all combinations work, and many work only partially.

## Testing results

More here: [ChromeOS testing results](chromebook-testing-results.md)

## Feature support

### Active area mapping and Force Proportions (pen tablets)

With pen tablets, ChromeOS does not provide a **Force Proportions** setting to match the tablet's active area to your Chromebook's display aspect ratio. If the aspect ratios do not match, your strokes will be stretched or squashed (for example, drawing a circle on the tablet produces an oval on screen).

More here: [Matching aspect ratios with Force Proportions](../../customizing/force-proportions.md)

### Mapping the tablet's active area to a display

On Windows or macOS, the tablet driver lets you choose which monitor the pen controls.

On ChromeOS, there is no manufacturer driver to manage monitor assignment, so ChromeOS determines which display to map to on its own - and the behavior depends on the tablet:

* Sometimes input is always locked to the Chromebook's built-in display.
* Other times input goes to whichever display was last touched or last clicked with the built-in touchpad.

### Pointer visibility

On Windows or macOS, hovering the pen over a pen tablet moves a visible pointer on screen.

On ChromeOS, depending on the tablet, you may **not see the pointer at all** while hovering. This typically happens when ChromeOS's input stack classifies the pen tablet as a direct on-screen stylus rather than an external graphics tablet, which causes ChromeOS to hide the hover cursor.

### Tablet buttons, dials, and pen buttons

Unlike Android, ChromeOS includes built-in settings to customize tablet and pen buttons for supported tablets:

* Plug the tablet into your Chromebook and go to **Settings > Device > Pen tablet**.
* Click your tablet's name.
* Select **Customize tablet buttons** or **Customize pen buttons** to assign shortcuts to detected buttons. (See Google's help page: [Create input shortcuts](https://support.google.com/chromebook/answer/14803912).)

Keep the following limitations in mind:

* Button customization only works on tablets whose buttons ChromeOS recognizes properly - on some tablets (especially non-certified ones), buttons may not appear or may map inconsistently.
* **Dials and wheels** on tablets are not configurable in ChromeOS.

### Pressure curves

Because there is no manufacturer driver, you cannot adjust the pressure curve at the OS level. You must rely on the pressure curve controls inside your drawing app (if it has them).

## Connectivity and power

* **Pen tablets:** Most pen tablets connect over USB (some Chromebooks require a USB-A to USB-C adapter) and draw power directly from the Chromebook.
* **Pen displays:** Connecting a pen display requires a video output (HDMI or a USB-C port supporting DisplayPort Alt Mode) and often an external power adapter, as a Chromebook's USB port may not supply enough power on its own.

## Resources

* [Wacom - Chromebook compatibility](https://www.wacom.com/en-us/discover/technology-leadership/chromebook-certified)
* [Wacom - Connect Wacom One with Chromebook 1](https://www.youtube.com/watch?v=6-TQN7S0yes) 2021-11-11
* [Huion - Draw on Huion Kamvas Pro 16 with Chromebook](https://www.youtube.com/watch?v=twoB3GBHTSM) 2021-03-28
* [Huion - Do Huion Drawing Tablets Work on Chromebooks?](https://store.huion.com/posts/do-huion-drawing-tablets-work-on-chromebooks)
* [Brad Colbow - Can you Draw On A Chromebook?](https://www.youtube.com/watch?v=dWvY7pwVrBA) 2021-02-22 (Testing One by Wacom and XP-Pen Deco) 2021-02-22
* [Aaron Rutten - Low-Cost Digital Art Setup: Wacom + CHROMEBOOK](https://www.youtube.com/watch?v=O7ciUtNE_uw) 2021-01-26
* [57 doesn't work - I bought a graphic tablet for my Chromebook](https://www.youtube.com/watch?v=qHFJhy19pl8) 2022-10-29

## Related: Using a Chromebook with a built-in stylus

Even without an external drawing tablet attached, **some** Chromebooks support drawing directly on their touchscreen with a stylus (such as USI 2.0 or Wacom EMR pens).

* [Chrome Unboxed - Better pen experiences are coming soon to Chromebook tablets](https://www.youtube.com/watch?v=GAHxEvu8-d4) 2023-05-04 - NOTE: this video is speculation.
* [Tablet Pro - The Best Stylus for Chromebooks: A Game-Changer for Artists and Designers](https://www.youtube.com/watch?v=366A8Kx9-hI) 2023-06-17 - Introducing USI 2.0 2023-06-17
* [John R Sowash - 3 digital pens for Chromebooks (great for teachers & students!)](https://www.youtube.com/watch?v=FOU4fwq0njQ) 2020-11-13
* [Staedtler - List of Devices with EMR technology](https://e.staedtlercdn.com/fileadmin/user_upload/Product/PDF/Compatibility_Noris_digital.1598339239.pdf)
