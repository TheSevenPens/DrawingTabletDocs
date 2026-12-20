# Using an Android tablet as a pen display

## Overview

Using an Android tablet (such as a Samsung Galaxy Tab S or Wacom MovinkPad) as a secondary pen display for your computer can work well in a pinch, though it usually comes with compromises compared to a dedicated pen display - such as higher latency (especially over Wi-Fi), video compression, and occasional quirks with pen pressure, tilt, or hover depending on the app.

See also: [Using an iPad as a pen display](../../catalog/drawtabs/apple/ipad-as-pen-display.md) and [Pen computer alternatives](../../buying/pen-computer-alternatives.md).

## Options

* SuperDisplay
* EasyCanvas
* Wacom Instant Pen Display
  * For Wacom MovinkPad 11 and MovinkPad Pro 14
* Artemis (with Apollo on the PC)
* spacedesk
* Samsung Second Screen
  * For supported Samsung Galaxy Tab devices (Tab S7 and later, One UI 3.1+)
* Duet Display (cross-platform paid option supporting Windows and macOS hosts)

## Tip: enable Windows Ink in your drawing app

Most Android-as-display apps (including SuperDisplay, spacedesk, Apollo, and Wacom Instant Pen Display) send pen pressure through the **Windows Ink / Pointer API** rather than the older Wintab API. If your pen moves the cursor but has no pressure in your drawing app, switch the app's tablet input setting to Windows Ink (for example: **Windows 8+ Pointer Input** in Krita, **TabletPC** in Clip Studio Paint, or enabling Windows Ink in Photoshop).

Before paying for an app, run a quick trial: test hover, draw a light-to-heavy stroke, test tilt shading, and try the pen's side button in the actual desktop app you plan to use.

## Notes

### SuperDisplay

* Site: [https://superdisplay.app/](https://superdisplay.app/) (see [SuperDisplay Help](https://superdisplay.app/help/) for Windows Ink setup)
* Host OS: Windows only
* Connectivity: USB (wired) and Wi-Fi
* Cost: Paid (one-time purchase, with a free trial)
* Performance: Very good in my testing, especially over USB.
* Pen support: Pressure, tilt, and hover supported; supports mapping pen buttons.

### EasyCanvas

* Site: [https://www.easynlight.com/en/easycanvas](https://www.easynlight.com/en/easycanvas) (check the exact edition - for example, [EasyCanvas2025](https://www.easynlight.com/en/easycanvas2025) lists Windows 11 only; verify macOS host support for your specific Android edition before buying)
* Connectivity: USB (wired) and Wi-Fi
* Cost: Paid (subscription or one-time option depending on version)
* Pen hover: Not supported in versions I tested (verify on current builds)

### Wacom Instant Pen Display

* Support page: [How to use the MovinkPad 11 / MovinkPad Pro 14 as a Pen Display](https://support.wacom.com/hc/en-us/articles/35307611485463-How-do-I-use-the-MovinkPad-11-MovinkPad-Pro-14-as-a-Pen-Display-second-display-on-my-computer)
* Compatibility (check the Wacom support page for updates):
  * Android: Wacom MovinkPad 11 and Wacom MovinkPad Pro 14 (with Pro Pen 3)
  * Desktop: Windows 11 (Windows 10 and Windows on ARM are not supported) and macOS 14, 15, and 26 on Apple silicon (Intel Macs are not supported)
  * Connectivity: USB-C wired or Wi-Fi (extended-display-only mode at 4K or higher)

### Artemis (with Apollo)

* Sites: [Apollo (PC host server)](https://github.com/ClassicOldSong/Apollo) and [Artemis (Android client)](https://github.com/ClassicOldSong/moonlight-android)
* Host OS: Windows only
* Cost: Free and open source
* Notes: Originally built for low-latency game streaming, so pen/stylus features and pressure reliability can vary by app
* Hotkey mapping: Not built in
* Connectivity: Local network over Wi-Fi or USB tethering/Ethernet (not direct USB video)
* Performance: Very low latency over a wired network connection.

### spacedesk

* Site: [https://www.spacedesk.net/](https://www.spacedesk.net/)
* Host OS: Windows only
* Connectivity: USB and Wi-Fi
* Cost: Free for personal use
* Notes: Good as a general second monitor with Android stylus support, though drawing latency and pen behavior can vary by app.

### Samsung Second Screen

* Built-in feature on supported Samsung Galaxy Tab models (Galaxy Tab S7 and later running One UI 3.1+; see [Samsung Second Screen guide](https://www.samsung.com/ca/support/mobile-devices/galaxy-tablet-use-the-second-screen-feature/))
* Host OS: Windows (requires a PC with Miracast / wireless display support, and enabling pen/mouse input permission in Windows)
* Connectivity: Wireless
* Cost: Free (built in)
* Notes: Convenient with no third-party host software required, but wireless latency is higher than wired USB options and pen pressure support can be inconsistent across desktop drawing apps.

## Links

* [Teoh on Tech - Best External Display Apps for iPad, Android, Mac and Windows](https://www.youtube.com/watch?v=5Fm9c_gvO9E) 2022-05-14
  * Apps discussed: Duet, Luna Display, SuperDisplay, Samsung Second Screen, Sidecar
