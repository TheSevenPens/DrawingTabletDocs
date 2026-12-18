# Using drawing tablets with Android devices

## Overview

TLDR: **ONLY SPECIFIC COMBINATIONS** of drawing tablets and Android devices work well enough together.

A given drawing tablet connected to an Android device might result in one of several outcomes:

* The tablet does not work at all
* The tablet works, but in an incomplete or dissatisfying way
* The core tablet features work well - this is relatively rare

## Feature availability: Android versus desktop computer

Connecting your tablet to a desktop computer (Windows or macOS) with the manufacturer's tablet driver installed gives you **all** the capabilities of your tablet.

Connecting your tablet to an Android device - even when everything works well - only gives you **some** of those capabilities, because manufacturer tablet drivers do not exist for Android (though a few tablets offer basic companion "helper apps" with limited options).

| Feature                                    | Status on desktop OS with driver installed | Status on Android                                                              |
| ------------------------------------------ | ------------------------------------------ | ------------------------------------------------------------------------------ |
| Pressure curves in driver                  | AVAILABLE                                  | NOT SUPPORTED - rely on pressure curve settings inside your drawing app        |
| Display Toggle for multi-monitor scenarios | AVAILABLE                                  | NOT SUPPORTED                                                                  |
| Configuring tablet buttons and dials       | AVAILABLE                                  | NOT SUPPORTED (some users try third-party key-mapping workarounds)             |
| Configuring pen buttons                    | AVAILABLE                                  | No OS-level remapping; limited configuring may be available inside some apps   |
| On-screen shortcut menus                   | AVAILABLE                                  | NOT SUPPORTED                                                                  |
| Force Proportions                          | AVAILABLE                                  | May or may not happen automatically depending on tablet firmware and Android   |

## Why these limitations exist

Android is a locked-down, Linux-based operating system that does not allow installing third-party manufacturer tablet drivers. Because of that, a drawing tablet only works on Android if:

* The tablet's firmware exposes a standard USB pen interface (or includes a built-in "Android mode"), **or**
* The Linux kernel version shipped on that specific Android device already includes built-in support for that tablet.

This is why compatibility varies so widely between Android versions, phone/tablet models, and drawing tablets - and why you cannot configure most tablet features the way you can on Windows or macOS.

## Compatibility

DO NOT assume a drawing tablet **fully** works with your Android device. Check with the tablet manufacturer before trying this.

Key points:

* **Both** the Android device and the drawing tablet must support working together.
* Specific hardware and OS features must line up for this to work well, and not all combinations of drawing tablet and Android device support them cleanly.
* In my testing, Android 14 and Android 15 (and newer versions) generally worked better with drawing tablets that support Android.
* In some specific cases, older Android versions can still work with drawing tablets designed for those versions.

## Testing results

More here: [Testing Drawing Tablet Compatibility with Android devices](drawtab-android-compat-testing.md)

## Feature support

### Active area mapping and Force Proportions (pen tablets)

Without automatic aspect-ratio matching, shapes you draw on a pen tablet will look stretched or squashed on your Android screen - the most common sign is drawing a circle on the tablet and getting an oval on screen.

On a desktop computer, you can turn on **Force Proportions** in the tablet driver to fix this. Because you cannot install a tablet driver on Android, you have to rely on the tablet firmware and Android handling it automatically, which does not happen consistently across all combinations.

More here: [Matching aspect ratios with Force Proportions](../../customizing/force-proportions.md)

### Active area mapping for landscape and portrait modes

An Android device can be held in either landscape or portrait orientation. Ideally, the tablet's active area should adapt so you get the largest distortion-free drawing area for your current orientation.

In practice, many pen tablets (especially from Huion and XP-Pen) include a firmware "Android mode" that automatically crops the active area to a narrow, phone-shaped vertical strip on one side of the tablet so circles do not distort on a portrait phone. On an Android tablet - or a phone held in landscape - that hardcoded crop can leave a large portion of the drawing tablet unusable unless the tablet supports switching orientations.

### Tablet buttons and dials

Because there is no manufacturer driver on Android, there is no built-in way to configure what the buttons or dials on the tablet do, and they are usually inactive.

As a workaround, some people have used the **KeyMapper** app on Android to map tablet buttons and dials: see [**r/huion - How to set up buttons and pen with phone**](https://www.reddit.com/r/huion/comments/1mzhx0c/how_to_set_up_buttons_and_pen_with_phone/). I have not personally tested this, but it is worth exploring.

ChromeOS has built-in settings for configuring tablet and pen buttons on some tablets, so hopefully Android adds similar OS-level support in the future.

### Pen buttons

Android does not have an OS-level setting to remap pen buttons on external drawing tablets. However, if Android detects a pen button press, **some drawing apps** let you assign an action to it inside the app's own settings.

### Pressure curves

Because there is no manufacturer driver, you cannot adjust the pressure curve at the driver level. You must rely on the pressure curve controls inside your drawing app (if it has them).

## Applications

For a list of applications that work on Android, see [Apps](../../../apps/).

## Connectivity and power

### Pen tablets

* **OTG adapters:** Some drawing tablets require a separately purchased USB OTG ("on-the-go") adapter to connect to an Android device.
* **Power:** An Android device can normally provide enough power for a screenless pen tablet over USB.
* **Bluetooth:** I have not tested connecting a pen tablet to Android over Bluetooth, so I cannot confirm how well it works.

### Pen displays

* **Display output (DP Alt Mode):** Your Android device must have a USB-C port that supports **DisplayPort Alt Mode** (video output). Not all Android phones and tablets support this.
* **Cable:** The USB-C cable you use must be capable of carrying a video signal (not just charging/USB data).
* **Power:** An Android device may **not** be able to supply enough power for a pen display on its own, so you may need an external power adapter. Even when the Android device can power the display, expect much faster battery drain.

## Links

General

* [XP-Pen - Drawing tablets compatible with Android](https://www.xp-pen.com/drawing-tablets-for-android.html)
* [Wacom - What Android applications can I use for painting or drawing?](https://support.wacom.com/hc/en-us/articles/1500006338802-What-Android-applications-can-I-use-for-painting-or-drawing)

Pen tablets

* [Wacom - Connect your Wacom One pen tablet and turn it on (Android)](https://www.youtube.com/watch?v=22-ASsVGsuM) 2023-08-10
* [Wacom - Wacom Center for Android](https://www.youtube.com/watch?v=sf8r_zxLl7o) 2023-08-10 app 2023-08-10
* [Wacom - How to Setup your Wacom Intuos for Android - English](https://www.youtube.com/watch?v=JFTjUCiEy1s) 2019-11-07
* [Aaron Rutten - Wacom Intuos on ANDROID - Review](https://www.youtube.com/watch?v=tMWwTuNO_7A) 2019-11-21
* [ibisPaint - I connected a Wacom pen tablet to my smartphone](https://www.youtube.com/watch?v=f1WudQ4MbnI) 2019-10-04 \[Wacom Intuos] 2019-10-04

Pen displays

* [Brad Colbow - The Wacom One's New Android Drawing Features Explained](https://youtu.be/qF6cyT0bq8g) 2020-01-20
* [XPPEN - Artist 12 (2nd Gen) Connection with Smartphone(Android)](https://www.youtube.com/watch?v=Q11XAvbirtQ) 2021-12-27
* [Teoh on Tech Android and Pen Display Workflow for Artist (featuring Huion Kamvas)](https://www.youtube.com/watch?v=VCalf9rbQ9U) 2021-07-21
* [Huion How to connect Kamvas Pro 13&16 (2.5K) to Android phone](https://www.youtube.com/watch?v=8y-Dfp3AApc) 2022-01-11
