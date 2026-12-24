# DisplayPort passthrough to USB-C

## Overview

DisplayPort passthrough to USB-C is a feature found on some desktop computers with a discrete GPU.

These computers have a USB-C port capable of sending a video signal. However, you will not receive a video signal from your discrete GPU by default (and may receive no video signal at all if your CPU has no integrated graphics or it is disabled).

This setup is required if your CPU has no integrated graphics, and useful even when it does if you want your discrete GPU driving the pen display directly. To route the signal from your discrete GPU through the motherboard's USB-C port, connect a DisplayPort output on the GPU to a DisplayPort input (`DP IN`) on your motherboard's I/O panel.

If your motherboard does not have a `DP IN` port, see [If your desktop has no DisplayPort input](#if-your-desktop-has-no-displayport-input) below.

## Step 1: Verify the requirements

<figure><img src="../../../.gitbook/assets/dp-in-shallow-step-0.png" alt="Rear of a desktop PC showing the motherboard I/O panel with DP IN, HDMI, and USB-C ports next to a discrete GPU with DisplayPort and HDMI outputs"><figcaption></figcaption></figure>

### Ports

* **Identify the paired USB-C port:** Check your motherboard manual to find out which USB-C port is paired with the `DP IN` port. On many boards with multiple USB-C ports, only that specific port carries video from your discrete GPU.
* **Confirm your motherboard has a `DP IN` port:** Your motherboard I/O panel must have a DisplayPort input (either full-size DisplayPort or Mini DisplayPort). This feature is not available on every motherboard.
* **Do not confuse `DP IN` with `DP OUT`:** A DisplayPort output on the motherboard is not a DisplayPort input. Check the labels on your motherboard I/O panel and consult the motherboard manual if the labels are unclear.
* **Pick a free GPU DisplayPort output:** Most GPUs have multiple DisplayPort outputs. Any free output should work (note that it counts toward your GPU's display limit), though you may need to try another if one does not.
* **Skip hubs and docks for the first test:** Plug the pen display directly into the motherboard USB-C port rather than through a USB-C hub or dock.

### Cables

* **DisplayPort loopback cable:** Use a DisplayPort cable that matches your motherboard's input (full-size or Mini DisplayPort - some motherboards include a short cable in the box) and supports your pen display's resolution and refresh rate (a DisplayPort 1.4 cable is a safe choice for 4K).
* **USB-C cable:** Start with the manufacturer's USB-C video cable, or a full-featured USB-C cable that supports both [DisplayPort Alt Mode](../../pen-displays/usbc-dp-alt-mode.md) (video) and USB data. A USB 2.0 USB-C cable lacks the wires needed for video, though it still carries USB data (so the pen may move the cursor while the screen shows NO SIGNAL). A charge-only cable carries neither.
* **Tablet-side port and fit:** Connect to the pen display's video-capable USB-C port, not its power-only USB-C socket. If your tablet has a [recessed USB-C port](../recessed-usbc-ports.md), make sure the cable housing seats all the way in.

### Power

* **Check the exact port's power output against your tablet:** Desktop motherboard USB-C ports often supply limited power (frequently 15W or less). Single-cable power often works for smaller displays and is roughly 50/50 at 16 inches, while 19-inch and larger displays almost always need external power.
* **Use external power if needed:** Compare the power output of the **specific video USB-C port** against your tablet's power requirements (a high-wattage charging rating on a different USB-C port does not help). If the port cannot supply enough power, connect the tablet's external power adapter. See [Connecting a pen display with USB-C](connecting-pen-display-usbc.md) for more details.

## Step 2: Connect a GPU DisplayPort output to the motherboard DisplayPort input

Connect a short DisplayPort cable from an available DisplayPort output on your discrete GPU to the `DP IN` port on your motherboard I/O panel.

<figure><img src="../../../.gitbook/assets/dp-in-shallow-step-2.png" alt="Blue DisplayPort loopback cable connecting a DisplayPort output on the discrete GPU to the DP IN port on the motherboard I/O panel"><figcaption></figcaption></figure>

## Step 3: Connect the motherboard USB-C port to your pen display

Connect your USB-C video cable from the paired USB-C port on the motherboard I/O panel to your pen display's video-capable USB-C port. Attach your pen display's external power adapter if required, turn on the display, and select its USB-C input if needed.

<figure><img src="../../../.gitbook/assets/dp-in-shallow-step-4.png" alt="Blue DisplayPort cable connecting the GPU to motherboard DP IN, and an orange USB-C cable running from the motherboard USB-C port toward the pen display"><figcaption></figcaption></figure>

## Step 4: Verify the connection (and restart if needed)

If you do not get a video signal right away, **restart your computer** with both cables connected - some systems will not route the `DP IN` signal until after a restart.

Once you have a picture, verify both video and pen input:

* **Confirm which GPU is driving the display:** If your CPU has integrated graphics, seeing a picture does not by itself prove that passthrough is working. On Windows 11, go to **Settings > System > Display > Advanced display**, select your pen display, and confirm it is connected to your discrete GPU.
* **Confirm pen input:** Touch the pen to the screen and verify that the pointer moves, since video and pen data can fail independently.

## Troubleshooting

* **Pen moves the cursor, but no picture:**
  * Verify that you plugged into the specific USB-C port paired with `DP IN` in your motherboard manual.
  * Confirm the pen display is powered on (with external power attached if required) and set to its USB-C input.
  * Make sure you are using a full-featured USB-C video cable (not a USB 2.0 cable).
  * Try another DisplayPort output on your GPU, or test a lower refresh rate.
  * Check your motherboard's BIOS/UEFI settings to confirm that Thunderbolt/USB4 is enabled (and check your manual if your board documents a video source setting), and update your BIOS and Thunderbolt/USB4 drivers/firmware.
  * See also: [TSG: NO SIGNAL](../../../troubleshoot/tsg-no-signal.md).
* **Picture works, but no pen input:**
  * Confirm the tablet is plugged directly into the motherboard USB-C port (no dock or hub), test the manufacturer's USB-C cable, and check USB device detection and your tablet driver before changing video settings.

## If your desktop has no DisplayPort input

Many desktop motherboards do not have a `DP IN` port. If yours does not, use one of these alternatives instead:

* **HDMI with a 3-in-1 cable:** Usually the simplest option on a desktop PC. See [Connecting with HDMI](connecting-pen-display-hdmi.md).
* **DisplayPort-to-USB-C cable:** Use a unidirectional cable made specifically for a DisplayPort source and a USB-C display (ordinary USB-C-to-DP monitor adapters work in the opposite direction). Because this cable only carries video, you will also need separate cables for pen data and power - see [Connecting a pen display with USB-C](connecting-pen-display-usbc.md).
