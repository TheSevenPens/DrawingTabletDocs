# Connecting a pen display

## Overview

Connecting a pen display to a computer can be challenging. This guide explains the fundamentals you need to make it work.

## The biggest mistake: not checking before you buy

The most common mistake people make with pen displays is buying one without verifying how it will physically connect to their computer first. People often open the box only to discover their computer lacks the right ports, needs adapters or extra cables not included in the box, or cannot drive another monitor at all.

Before you buy (or before you start plugging things in):

1. **Download and read the user manual.** Manuals are available on the manufacturer's website and include connection diagrams showing which ports and cables are required and which cables come in the box.
2. **Verify your computer's ports and monitor limits.** A pen display counts as an extra monitor - make sure your computer has compatible video ports and can drive that many displays at once.
3. **Contact customer support before buying** if you are unsure whether your computer and tablet are compatible.

## The fundamentals

A pen display has three requirements to work: **power**, **data**, and a **video signal**. Each one of these must be carried by a cable.

They could be carried by three separate cables, a single cable, or specialty cables. It depends on the specific tablet and your computer.

<figure><img src="../../../.gitbook/assets/connecting-pen-display-1.png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/connecting-pen-display-2.png" alt="" width="563"><figcaption></figcaption></figure>

## Basic connection strategies

We know there are three fundamental requirements. Now the challenge is making sure the cables and ports used to connect the tablet to the computer can meet those requirements.

You can categorize the connections by **which cable carries the video signal**.

Almost always, that cable is either HDMI or USB-C. Each guide below includes a full walkthrough video - I recommend that you <mark style="color:red;">**WATCH BOTH VIDEOS**</mark>:

* HDMI for video: [Connecting with HDMI](connecting-pen-display-hdmi.md)
* USB-C for video: [Connecting a pen display with USB-C](connecting-pen-display-usbc.md)

<figure><img src="../../../.gitbook/assets/connecting-pen-display-3.png" alt="" width="563"><figcaption></figcaption></figure>

## What happens if the requirements are not met

### No video signal (NO SIGNAL / POWER SAVING)

If there is no video signal, the tablet screen will show a message such as **NO SIGNAL**. It may also tell you which port it is looking for a signal on, then show **POWER SAVING** and turn the screen off.

* **NO SIGNAL** explicitly identifies the fundamental problem: the tablet is not receiving a video signal.
* **POWER SAVING** does **not** mean the tablet lacks power - if it lacked power, it could not show the message. It simply means the tablet has no video to display and is turning off the screen to save energy.

Because NO SIGNAL can result from issues in multiple places, it can be complex to troubleshoot. For a full guide, see [TSG: Pen display shows NO SIGNAL message](../../../troubleshoot/tsg-no-signal.md).

<figure><img src="../../../.gitbook/assets/connecting-pen-display-4.jpg" alt="" width="563"><figcaption></figcaption></figure>

If the **NO SIGNAL** message occurs and your tablet stays on, you can often still use the pen even though the screen is dark - it behaves like a screenless pen tablet. Some brands even advertise this as a feature, and some artists intentionally disconnect the video cable to use a pen display this way. At minimum, it lets you keep working while troubleshooting.

### No data (device disconnected)

If the tablet cannot send pen data to the computer, you may still see an image on the screen (like a normal monitor), but moving the pen will not move the pointer. The tablet driver will show a message such as "No device connected" or "Device disconnected."

Although the wording sounds like a cable is unplugged, this message can appear even when the cables are connected properly - a more accurate reading is that **the driver cannot communicate with or receive data from the tablet**. If you have this problem, see [TSG: Tablet driver does not detect the tablet](../../../troubleshoot/tsg-tablet-driver-does-not-detect-tablet.md).

<figure><img src="../../../.gitbook/assets/connecting-pen-display-5.png" alt="" width="563"><figcaption></figcaption></figure>

### No power or not enough power

Insufficient power shows up in a few characteristic ways:

* The pen display simply won't turn on (black screen, power LED stays off).
* It turns on for a second or two, then goes black for a few seconds - cycling repeatedly. See: [TSG: Pen display turns on and off constantly](../../../troubleshoot/tsg-pen-display-turns-on-and-off.md)
* It turns on, but the screen is dimmer than expected.
* The screen stays black, but the pen still works (behaving like a screenless tablet).

Most of a pen display's power goes to the screen, so larger pen displays need more power. If your computer's port can't supply enough, power the display from a wall adapter instead. See [Connecting a pen display with USB-C](connecting-pen-display-usbc.md) and [Connecting with HDMI](connecting-pen-display-hdmi.md).

## Connector types

This guide talks about connectors a lot, so you should know what they look like first. Read [Display connector types](../../pen-displays/display-connector-types.md) before you continue.

## Connection diagrams

Your tablet user manual contains diagrams that show you exactly how to connect the tablet to your computer. Check those diagrams before you buy - and again before you connect anything.

## Other topics

### What about connecting a pen display to mobile devices?

Go here: [Connecting a pen display to a mobile device](pen-display-with-mobile-device.md)

### What about wireless connectivity?

No pen displays connect wirelessly. They all require at least one cable to connect to your computer.
