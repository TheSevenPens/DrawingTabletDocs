# Connecting with HDMI

## Overview

{% hint style="info" %}
Read this first: [Connecting a pen display](./) - once you understand the basics, this guide will be much easier to follow.
{% endhint %}

There are two common ways to get a video signal to a pen display: an **HDMI** cable or a **USB-C** cable. This page covers the **HDMI** approach - how to connect to an HDMI port, and what to do if you don't have one. For the other approach, see [Connecting a pen display with USB-C](connecting-pen-display-usbc.md).

## Video

[Seven Pens - Connecting a Pen Display: HDMI for video](https://youtu.be/iKl_3NYjlsY) 2024-12-30

{% embed url="https://youtu.be/iKl_3NYjlsY" %}

## Cabling when HDMI is used (including 3-in-1 cables)

**HDMI** carries only the video signal, so power and data are handled by separate cables. Typically, this is either three separate cables (power, data, and HDMI) or a **3-in-1 cable** that combines them into a single connector on the tablet end (almost always USB-C, though a few older cables use a proprietary plug) and splits into three ends for the computer and power adapter.

<figure><img src="../../../.gitbook/assets/image (71).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (97).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (39).png" alt=""><figcaption></figcaption></figure>

**Why pen displays use a 3-in-1 cable:**

* **Fewer ports on the tablet:** Instead of separate HDMI, power, and USB-A ports, the tablet only needs a USB-C port.
* **Easier cable management:** One bundled cable instead of three loose ones.
* **Works with older and desktop PCs:** Lets you connect using standard HDMI and USB-A ports when your computer lacks a video-capable USB-C port (DP Alt Mode) or can't supply enough power over USB-C.

## Getting power

Most of a pen display's power goes to the screen, so the bigger the pen display gets, the more power it needs. Beyond smaller models, a computer's USB port cannot supply enough power on its own, so you need to plug the power cable into an external wall power adapter.

The power cable will typically be marked with a red connector or a tag that is red or has a power symbol. Depending on the tablet, the power end connects to a power adapter via USB-A, USB-C, or a proprietary plug.

<figure><img src="../../../.gitbook/assets/3-in-1-cable-power-lead-1.jpg" alt="" width="563"><figcaption></figcaption></figure>

A power adapter usually comes with the tablet (though occasionally it must be purchased separately). Use it.

<figure><img src="../../../.gitbook/assets/image (46).png" alt=""><figcaption></figcaption></figure>

Some tablets also include a power extension cable to help reach a wall outlet when the adapter is far from the computer.

<figure><img src="../../../.gitbook/assets/image (69).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (100).png" alt=""><figcaption></figcaption></figure>

If your 3-in-1 cable is not long enough overall, see [Extension cables](../../../catalog/accessories/extension-cables.md).

## Important reminder

ALL THREE CABLES/CONNECTIONS MUST BE USED.

<figure><img src="../../../.gitbook/assets/image (76).png" alt=""><figcaption></figcaption></figure>

**If the DATA cable is not connected,** the screen will still show an image, but the tablet driver will report that the tablet is not detected and the pen will not work. Check the USB-A data cable first, or see [TSG: Tablet driver does not detect the tablet](../../../troubleshoot/tsg-tablet-driver-does-not-detect-tablet.md).

**If the POWER cable is not connected,** a smaller tablet (typically 13 inches or smaller) MIGHT get enough power from the USB data cable alone, depending on your computer's USB port. At 16 inches and above, computer USB ports usually cannot supply enough power. Leaving the power cable unplugged won't damage the tablet, but even if it appears to work, I strongly recommend connecting the power cable to the supplied wall adapter so you aren't guessing.

<figure><img src="../../../.gitbook/assets/image (77).png" alt=""><figcaption></figcaption></figure>

If the power cable is not connected (or not getting enough power), you might see a variety of problems:

* The pen display will not turn on (the screen is black and the power button may not light up).
* The pen display screen turns on briefly (around half a second), then goes dark for a few seconds, repeating over and over. See [TSG: Pen display turns on and off constantly](../../../troubleshoot/tsg-pen-display-turns-on-and-off.md).
* The pen display's screen shows something but cannot reach maximum brightness.

**If the HDMI cable is not connected,** the screen will turn on, but you will see a NO SIGNAL message (possibly followed by a POWER SAVING message). You might also see the screen cycle between RED, GREEN, and BLUE (see [TSG: Pen display keeps flashing different colors every few seconds](../../../troubleshoot/tsg-pen-display-flashing-colors.md)). Remember that **POWER SAVING does not mean a power problem** - it means there is no video signal so the screen is turning off to save energy, and the pen may still work like a screenless tablet. The NO SIGNAL problem can occur for many reasons even when the cable is plugged in. For a detailed troubleshooting guide, see [TSG: Pen display shows NO SIGNAL message](../../../troubleshoot/tsg-no-signal.md).

<figure><img src="../../../.gitbook/assets/image (78).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/connecting-pen-display-hdmi-8.jpg" alt="" width="563"><figcaption></figcaption></figure>

## Which USB-C port on the tablet to use?

Modern pen displays usually have **two** USB-C ports. The 3-in-1 cable needs to be plugged into the right one. Which port to use - or whether both can be used - depends on the specific tablet. Consult the user manual.

* Sometimes the top USB-C port is intended for the 3-in-1 cable.
* Sometimes the bottom USB-C port is intended for the 3-in-1 cable.
* Read the user manual or contact customer support if you are not sure.

<figure><img src="../../../.gitbook/assets/image (79).png" alt=""><figcaption></figcaption></figure>

## Do not mix and match 3-in-1 cables

3-in-1 cables are designed for specific tablet models:

* Do **not** assume a 3-in-1 cable from Wacom, Huion, or XPPen will work with another brand.
* Do **not** even assume a 3-in-1 cable from one model will work with a different model from the **same** brand (for example, one Huion tablet's 3-in-1 cable may not work with another Huion tablet).

If you need a replacement 3-in-1 cable, verify compatibility with your exact model on the brand's official store or ask customer support first.

## Alternative cable designs (2-in-1 and 3-in-2)

Not all HDMI pen displays use a classic 3-in-1 cable. Two common variations are:

* **2-in-1 cable + separate power cable:** One dedicated cable handles power, while a 2-in-1 cable handles data and video from the computer.
* **3-in-2 cable:** Splits into three ends on the computer/power side and plugs into **two** USB-C ports on the pen display.

Everything in this document still applies to these variations.

<figure><img src="../../../.gitbook/assets/image (81).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (80).png" alt=""><figcaption></figcaption></figure>

## Picking an HDMI port

If your computer has multiple HDMI ports, you need to pick the right one.

**Laptops.** It shouldn't matter. Any HDMI port should work.

**Small form factor / mini PCs.** Also shouldn't matter. Any HDMI port should work.

**Desktop PCs with a separate graphics card.** This is where it gets complicated. You might have HDMI ports in two different locations:

* On the **graphics card (GPU)**.
* On the **motherboard I/O panel**.

Always use the **GPU HDMI port** first and treat the **motherboard HDMI port** as a port of last resort:

* GPU HDMI ports offer better performance.
* Some motherboards include a physical HDMI port without the internal hardware (integrated graphics) needed to drive it.
* The motherboard HDMI port may be disabled in BIOS, which is non-standard and tricky to change.
* Some motherboards automatically disable their HDMI port whenever a dedicated GPU is installed.

More here: [Motherboard HDMI vs GPU HDMI ports](motherboard-vs-gpu-hdmi.md).

## Covered HDMI ports

Sometimes a port you are looking for is there, but it is covered by a small plastic cap.

You may see these caps referred to as:

* port dust covers
* port dust plugs
* port protectors
* port caps

These caps are often black and easy to miss. They pull off with almost no effort, and they do **not** mean the port is unusable - they only protect the port from dust and damage. I mention this because people often conclude they "don't have a port" when it is simply capped and they do not realize what they are looking at.

## Not enough HDMI ports?

A very common situation: your computer has one HDMI port, but it is already being used by a monitor.

Before you buy anything, know that **most modern GPUs have only one HDMI port but several DisplayPort ports**. So you often have more video outputs than you think - they just aren't HDMI. Here are your options, roughly best to worst:

* **Move your monitor to a DisplayPort connection.** Many monitors accept DisplayPort. If you connect the monitor with DisplayPort, that frees up the HDMI port for your pen display.
* **Use an adapter** to convert another video output (DisplayPort, USB-C, DVI, VGA) to HDMI. See below and [Using HDMI adapters with pen displays](../../pen-displays/hdmi-adapters/).
* **Use a Thunderbolt dock** (for laptops/mini PCs with Thunderbolt 3, Thunderbolt 4, or USB4 ports) to add extra display outputs. Note that some Thunderbolt docks are incompatible with plain USB 3.x USB-C ports, so verify compatibility before buying.
* **Add or upgrade a graphics card** so you have more - and better - video outputs.
* **Avoid HDMI splitters.** They can be flaky, they can only mirror the same image to both displays (at the same resolution and refresh rate), and your computer sees them as a single display. More here: [Using HDMI splitters with pen displays](../../pen-displays/hdmi-splitters.md).

## No HDMI ports at all? Using HDMI adapters

If you need an HDMI connection but have no available HDMI ports, you can convert another video output to HDMI with an adapter (male port on the computer side, female HDMI on the cable side).

Keep these general rules in mind:

* **Prefer a direct connection when possible** - every adapter is one more component that can introduce flakiness.
* **Verify resolution and refresh rate support.** For example, some adapters handle 1080p at 60 Hz but drop to 4K at 30 Hz instead of 60 Hz.
* **Prefer digital-to-digital adapters** over analog-to-digital conversion.

Your adapter options, roughly best to worst:

* **[DisplayPort to HDMI](../../pen-displays/hdmi-adapters/dp-to-hdmi-adapters.md) (most reliable):** Works with full-size DisplayPort, Mini DisplayPort, and older Thunderbolt 1 / Thunderbolt 2 ports (which share the Mini DisplayPort shape).
* **[USB-C to HDMI](../../pen-displays/hdmi-adapters/usbc-to-hdmi-adapters.md):** Works well *only* if the computer's USB-C port supports **DisplayPort Alt Mode** (look for a DP symbol, a Thunderbolt symbol with an arrow at the bottom - not a plain lightning bolt, which means power - or USB4, or check your computer's manual). See [USB-C DisplayPort alt mode](../../pen-displays/usbc-dp-alt-mode.md).
* **[DVI to HDMI](../../pen-displays/hdmi-adapters/dvi-to-hdmi-adapters.md):** Older digital option. DVI has multiple physically different connector subtypes, so make sure the adapter matches your port.
* **[VGA to HDMI](../../pen-displays/hdmi-adapters/vga-to-hdmi-adapters.md) (last resort):** VGA is analog, so converting it to digital HDMI can reduce signal quality.

Full details on every adapter type: [Using HDMI adapters with pen displays](../../pen-displays/hdmi-adapters/).

In theory, if you have a GPU, you could buy a different one with multiple HDMI ports. The challenge is that there are vanishingly few such GPUs.
