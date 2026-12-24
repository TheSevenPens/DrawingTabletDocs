# DisplayPort to USB-C passthrough

## Overview

DisplayPort passthrough to USB-C is a feature found on some desktop computers with a discrete GPU.

These computers have a USB-C port capable of sending a video signal. However, you will not receive a video signal from your discrete GPU by default (and may receive no video signal at all if your CPU has no integrated graphics or it is disabled).

This setup is required if your CPU has no integrated graphics, and useful even when it does if you want your discrete GPU driving the pen display directly. To route the signal from your discrete GPU through the motherboard's USB-C port, connect a DisplayPort output on the GPU to a DisplayPort input (`DP IN`) on your motherboard's I/O panel.

If your motherboard does not have a `DP IN` port, see [If your desktop has no DisplayPort input](dp-to-usbc-passthrough.md#if-your-desktop-has-no-displayport-input) below.

### MacOS hardware

Pass-through like this depends on a specific GPU and motherboard combination. And because of that, it's only effectively ever available on PCs that are running Windows or perhaps Linux. There are no macOS machines that support this pass-through as far as I'm aware.

## Step 1: Verify the requirements

<figure><img src="../../../.gitbook/assets/dp-in-shallow-step-0.png" alt="Rear of a desktop PC showing the motherboard I/O panel with DP IN, HDMI, and USB-C ports next to a discrete GPU with DisplayPort and HDMI outputs"><figcaption></figcaption></figure>

### Ports

* **Identify which motherboard USB-C port is paired with the DP IN port.** If your motherboard has multiple USB-C ports, it may be that only a specific one can carry the video that comes from your discrete GPU.
* **Confirm that your motherboard has a DP IN port.** This is still a relatively uncommon feature on motherboards. Keep in mind that the specific port used may either be a full-size DisplayPort or a mini DisplayPort.&#x20;
* **Do not confuse `DP IN` with  normal DisplayPort port.** Usually, a DP IN port will be specifically labeled as DP IN. So if you're not sure which port to use to receive the video signal from the GPU, consult your motherboard documentation.&#x20;
* **Pick any available GPU DisplayPort output:** Most GPUs have multiple DisplayPort outputs. Any DP output should work. If you pick one port that doesn't work, then try another until you find one that does. Do remember that your GPU may have a limit on how many ports it can simultaneously use. So even if you have 4 DP ports, you may only be able to use 3 of them.
* **Avoid  hubs and docks:** Plug the pen display directly into the motherboard USB-C port rather than through a USB-C hub or dock. A hub or dock may not be able to carry the video signal or may have other issues that interfere with sending the video signal. It is always in your best interest to use a direct connection from the GPU to the motherboard.

### Cables

* **DisplayPort cable:** Some motherboards actually include a short DisplayPort cable for this pass-through case. If your motherboard did not come with one, then you need to use a DisplayPort cable that supports your pen display's resolution and refresh rate. A DisplayPort 1.4 cable is a safe choice for a 4K signal at 60 Hz.
* **USB-C cable:** Your computer may have come with a USB-C cable that's capable of supporting video. If you didn't get one, then you can use a USB-C cable that supports both [DisplayPort Alt Mode](../../pen-displays/usbc-dp-alt-mode.md) (video) and USB data.&#x20;
  * Note that:
    * A USB 2.0 USB-C cable lacks the wires needed for video, though it still carries USB data (so the pen may move the cursor while the screen shows NO SIGNAL).
    * A charge-only USB-C cable carries Neither video nor data.
* **Tablet USB-C port:** A pen display might have multiple USB-C ports. Which one you can use for the video and data depends on your specific pen display. So consult its documentation. It may be that both ports on your pen display can be used, or that one of them can be used. And in some cases, Or older pen displays, typically, it can even be that none of those ports can be used.&#x20;
  * Also: If your tablet has a [recessed USB-C port](../recessed-usbc-ports.md), make sure the USB-C cable seats all the way in.

### Power

* **Pen display power requirements:** Desktop motherboard USB-C ports often supply limited power (frequently 15W or less). Usually this is enough for 13-inch pen displays and quite a few 16-inch pen displays. But starting at 16 inches and then certainly by 19 inches, pen displays almost always need external power.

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
