# DisplayPort passthrough to USB-C

## Overview

DisplayPort passthrough to USB-C is a feature found on some desktop computers with a discrete GPU.

These computers have a USB-C port capable of sending a video signal. However, you will not receive a video signal from your discrete GPU by default (and may receive no video signal at all if your CPU has no integrated graphics or it is disabled).

To receive a video signal from your discrete GPU through the USB-C port, route the signal from your GPU through that port.

Connect a DisplayPort output on the GPU to a DisplayPort input on your motherboard's I/O panel.

## Step 1: Verify the requirements.

<figure><img src="../../../.gitbook/assets/dp-in-shallow-step-0.png" alt=""><figcaption></figcaption></figure>

Keep these requirements in mind:

* Your motherboard I/O panel needs a USB-C port capable of sending a video signal. Check the motherboard documentation to confirm support.
* Your motherboard I/O panel must have a DisplayPort input (either full-size DisplayPort or Mini DisplayPort). This feature is not available on every motherboard.
* A DisplayPort output is not a DisplayPort input. Check the labels on your motherboard I/O panel. Consult the motherboard documentation if the labels are unclear.
* Most GPUs have multiple DisplayPort outputs. Any output should work, but you may need to try another if one does not.
* Use a DisplayPort cable that matches your motherboard's input (full-size or Mini DisplayPort — many motherboards include a short loopback cable in the box) and supports your pen display's resolution and refresh rate (for example, DisplayPort 1.4 for 4K).
* Use a full-featured USB-C cable that supports both DisplayPort Alt Mode (video) and USB data for your pen display. Charge-only or USB 2.0 cables will not work.
* Desktop motherboard USB-C ports often supply limited power (frequently 15W or less), which may not be enough for your pen display. Some 12–13 inch displays — and almost all displays over 13 inches — will need an external power source.
* Your motherboard may have multiple USB-C or DisplayPort input ports. Check the motherboard documentation to verify which USB-C ports support video output and whether a specific DisplayPort input is paired with a specific USB-C port.

## Step 2: Connect a GPU DisplayPort output to the motherboard DisplayPort input.

<figure><img src="../../../.gitbook/assets/dp-in-shallow-step-2.png" alt=""><figcaption></figcaption></figure>

## Step 3: Restart the computer

Restart your computer after connecting the GPU to the motherboard. The USB-C port may not send a video signal until after a restart.

If you still do not get a video signal after restarting, check your motherboard's BIOS/UEFI settings to confirm that Thunderbolt/USB4 is enabled and that the DisplayPort source is set to external DP-in (rather than integrated graphics).

## Step 4: Connect a USB-C cable from your motherboard I/O panel to your pen display.

<figure><img src="../../../.gitbook/assets/dp-in-shallow-step-4.png" alt=""><figcaption></figcaption></figure>
