# DisplayPort passthrough to USB-C

## Overview

DisplayPort pass-through to USB-C is a feature found on some desktop computers with a discrete GPU.

These computers have a USB-C port capable of sending a video signal. However, you will not receive a video signal by default.

To receive a video signal through the USB-C port, route the signal from your GPU through that port.

Connect a DisplayPort output on the GPU to a DisplayPort input on your motherboard's I/O panel.

## Step 1: Verify the requirements.

<figure><img src="../../../.gitbook/assets/dp-in-shallow-step-0.png" alt=""><figcaption></figcaption></figure>

Keep these requirements in mind:

* Your motherboard I/O panel needs a USB-C port capable of sending a video signal. Check the motherboard documentation to confirm support.
* Your motherboard I/O panel must have a DisplayPort input. This feature is not available on every motherboard.
* A DisplayPort output is not a DisplayPort input. Check the labels on your motherboard I/O panel. Consult the motherboard documentation if the labels are unclear.
* Most GPUs have multiple DisplayPort outputs. Any output should work, but you may need to try another if one does not.
* Use a USB-C cable that supports DisplayPort Alt Mode to send a video signal.
* The USB-C port on your motherboard must support data for your pen display.
* The USB-C port may provide power, but it may not provide enough for your pen display. Larger displays, especially those over 13 inches, may need an external power source.
* Your motherboard may have multiple USB-C ports. Verify which ports, if any, support video output in the motherboard documentation.

### Step 2: Connect a GPU DisplayPort output to the motherboard DisplayPort input.

<figure><img src="../../../.gitbook/assets/dp-in-shallow-step-2.png" alt=""><figcaption></figcaption></figure>

## Step 3: Restart the computer

Restart your computer after connecting the GPU to the motherboard. The USB-C port may not send a video signal until after a restart.

## Step 4: Connect a USB-C cable from your motherboard I/O panel to your pen display.

<figure><img src="../../../.gitbook/assets/dp-in-shallow-step-4.png" alt=""><figcaption></figcaption></figure>
