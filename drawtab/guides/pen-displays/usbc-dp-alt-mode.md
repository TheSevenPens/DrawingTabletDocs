# USB-C DisplayPort Alt Mode

## Overview

If you want to send a display signal from your computer to a pen display via a USB-C cable, the computer's port, the tablet's video input port, and the cable all need to support **DisplayPort Alternate Mode (DP Alt Mode)** - and the cable must also carry USB data for the pen.

<mark style="color:red;">**NOT ALL USB-C PORTS OR CABLES SUPPORT DP ALT MODE.**</mark>

Support for DP Alt Mode is something you must verify for your ports and your cables. Start with the video cable included with your pen display when available. Sometimes verifying support is not straightforward; you will find multiple techniques described below.

## Verifying if your USB-C port or cable supports DP Alt Mode

### A quick clue: is the USB-C port on a GPU?

A USB-C port directly on a graphics card (such as the VirtualLink port on RTX 20-series cards or select AMD/NVIDIA models) is a strong clue that it carries video, though it is still worth confirming in the card's specs. Most modern desktop GPUs do not have a USB-C port at all, so desktop PC users usually connect via an HDMI / 3-in-1 cable or a **DisplayPort-to-USB-C** adapter/injector instead.

*Watch out for adapter direction:* A standard USB-C (computer) to DisplayPort (monitor) adapter is **one-way** and will not work in reverse. If you are connecting a desktop's DisplayPort output to a USB-C pen display, you need an adapter specifically designed for **DisplayPort source to USB-C display** - and you must also account for how USB pen data and tablet power are connected, or you may get a picture with no working pen.

A USB-C port anywhere else (on the motherboard I/O panel, on a laptop, etc.) may or may not support video, so keep reading.

### Option 1: DisplayPort Alt Mode symbol

The DisplayPort symbol (a stylized "D" with a "P" inside) indicates that a port or cable supports DP Alt Mode. Unfortunately, many cables that do support DP Alt Mode do not have this logo.

<div align="left"><figure><img src="../../.gitbook/assets/usbc-dp-alt-mode-1.png" alt="DisplayPort Alt Mode logo (stylized D with P inside)" width="140"><figcaption></figcaption></figure></div>

### Option 2: Thunderbolt symbol

* **Ports:** Thunderbolt 4 and 5 host ports always support video via DP Alt Mode. Most Thunderbolt 3 ports do too, though some desktop Thunderbolt 3 ports (especially PCIe add-in cards) only output video if a DisplayPort *input* cable from your graphics card is plugged into them.
* **Cables:** Passive Thunderbolt 3 cables and all Thunderbolt 4 and 5 cables fall back to DP Alt Mode and USB data cleanly. However, some older **active or optical Thunderbolt 3 cables** (typically 2 m and longer) do *not* support native DP Alt Mode or USB data for non-Thunderbolt devices like pen displays. To be safe, stick to **Thunderbolt 4 or 5 cables** (or the tablet's supplied video cable).

Here is an example of two USB-C ports with the Thunderbolt symbol (a jagged lightning bolt ending in a downward arrowhead).

<div align="left"><figure><img src="../../.gitbook/assets/usbc-dp-alt-mode-2.jpg" alt="Two USB-C ports labeled with the Thunderbolt arrowhead lightning symbol" width="188"><figcaption></figcaption></figure></div>

Here is an example of a cable with a Thunderbolt symbol.

<div align="left"><figure><img src="../../.gitbook/assets/usbc-dp-alt-mode-3.jpg" alt="USB-C cable plug marked with the Thunderbolt symbol" width="169"><figcaption></figcaption></figure></div>

Unfortunately, many USB-C Thunderbolt ports and cables simply do not have the Thunderbolt logo on them.

{% hint style="warning" %}
**Don't confuse the Thunderbolt symbol with a plain lightning-bolt symbol.** Some USB-C ports have a plain lightning-bolt icon (without the downward arrowhead) that only means the port can deliver **power** (charging). That is NOT the Thunderbolt symbol, and it tells you nothing about DP Alt Mode.
{% endhint %}

### Option 3: USB4 host ports

**USB4** host ports on Windows PCs and Macs support DP Alt Mode (though a computer with multiple USB4 ports may not be able to drive displays from every port at the same time if the GPU has fewer display outputs than ports). The catch is that USB4 ports usually aren't labeled, so you may need to check your device's documentation to confirm that a port is USB4 in the first place.

### Option 4: Unlabeled ports and cables

If your cable or port does not clearly indicate DP Alt Mode, you still have several strategies:

* **Read the documentation**. Look for the words "Thunderbolt" or "DP Alt Mode." Sometimes the documentation will say something more ambiguous, like "supports display."
* **Contact product support** from your manufacturer. Just ask them!
* **Reach out to an online community** and ask if anyone has been able to use that port with their tablet to receive a display signal.

## Things to keep in mind

* **Verify all three links in the chain:** Your computer's USB-C port, the pen display's USB-C video input port, and the USB-C cable must all support DP Alt Mode (and USB data for the pen).
* **Watch out for USB 2.0 and charge-only cables:** Charging cables that come with a MacBook or phone are usually USB 2.0 *data* cables (they can carry pen data, but lack the high-speed lanes needed for DP Alt Mode video), while true charge-only cables carry neither video nor data.
* **Cable length matters:** As shopping guidance, passive full-featured USB-C cables capable of high-bandwidth DP Alt Mode video generally top out around 1 m for the fastest rates and up to 2 m for lower rates. Longer active or optical cables require explicit verification that they support both native DP Alt Mode and USB data.
* **Bandwidth and refresh rates:** DP Alt Mode can run on 2 lanes (when sharing the cable with USB 3 data) or 4 lanes, which can limit high resolutions and refresh rates. See [Pen display refresh rate](refresh-rate.md).
* **Mac external display limits:** Some Apple Silicon Macs (such as base M1/M2 models, or M3 MacBook Air with the lid open) only support one external display at a time. If you already have an external monitor plugged in, a pen display on a second DP Alt Mode port won't get a signal - this is a Mac display-count limit, not a missing DP Alt Mode port.
* **Avoid DisplayLink docks and hubs:** Some USB-C docks use DisplayLink (software-compressed video over USB) rather than native DP Alt Mode. DisplayLink often causes noticeable lag and pen-mapping issues with pen displays.
* **Physical plug clearance:** Many pen displays have [recessed USB-C ports](../connecting/recessed-usbc-ports.md) that can block thick third-party cable housings.
* **Power is separate:** DP Alt Mode has nothing to do with whether the port or cable can carry power or carry enough power. See [Power delivery](../../core/power/power-delivery.md).
* Once you've confirmed DP Alt Mode support, see [Connecting a pen display with USB-C](../connecting/connecting-pen-display/connecting-pen-display-usbc.md) (or [USB-C to HDMI adapters](hdmi-adapters/usbc-to-hdmi-adapters.md) if your tablet uses HDMI).
