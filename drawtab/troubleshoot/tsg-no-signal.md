# TSG: Pen display shows NO SIGNAL message

## Overview

The "No Signal" message is common when using a pen display. It can be challenging to diagnose and fix, but it is often resolvable. This practical, step-by-step guide contains techniques that can help identify and fix the problem.

## Be prepared to contact customer support

Even this guide may not be enough. <mark style="color:red;">**Be prepared to contact your tablet manufacturer's customer support team early.**</mark>

Do not spend hours guessing or buy expensive replacement cables before asking for help. Contacting support early can often get you to the right answer much faster, and it gives manufacturers the feedback they need to improve their setup instructions and hardware. If you reach that point, see [Contacting customer support](#contacting-customer-support) at the end of this page for what details to include in your ticket.

## Quick start: check these 5 things first

If you want to rule out the most common causes right away, check these first:

1. **Check OS Display Settings:** Does your computer detect the pen display as a second monitor? On Windows, press `Win + P` and make sure it is set to **Extend** or **Duplicate** (not "PC screen only"). See [Verify that the operating system detects the tablet's display](#verify-that-the-operating-system-detects-the-tablets-display).
2. **Desktop PC using HDMI?** Plug the HDMI cable into your **graphics card (GPU)**, not the motherboard - and never into another monitor. See [GPU HDMI vs motherboard HDMI](#gpu-hdmi-vs-motherboard-hdmi).
3. **Using USB-C?** Make sure the computer port supports video (DP Alt Mode / Thunderbolt), the cable is a full-featured video cable, and it is plugged into the **video-capable USB-C port on the tablet** (not a power-only port). See [USB-C connection options](#usb-c-connection-options).
4. **Remove anything in the middle:** Temporarily unplug docks, USB hubs, HDMI splitters, KVM (keyboard-video-mouse) switches, and adapters, and test a direct connection. See [Simplify the connection options and environment](#simplify-the-connection-options-and-environment).
5. **Restart or depower:** Restart your computer once, or fully unplug and depower the pen display for a minute. See [Restart your computer](#restart-your-computer) and [Depower your pen display](#depower-your-pen-display).

## Understanding the NO SIGNAL message

### The NO SIGNAL message

The "No Signal" message takes several forms on a pen display. Most often, you see it when you turn on the pen display. A box appears with the words "no signal." This message might also indicate which port is not receiving a signal. In the example below, it is the USB-C port.

One confusing aspect of the "no signal" message is that it does not specify the signal type. The message refers to a video signal.

<figure><img src="../.gitbook/assets/image (98).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (99).png" alt=""><figcaption><p>In this case, the message indicates that the USB-C port on the tablet is where the pen display is looking for the signal.</p></figcaption></figure>

### Flashing colors as a NO SIGNAL message

Most of the time, when a pen display does not receive a video signal, it shows a "no signal" message. However, some pen displays flash colors instead. The screen cycles continuously through red, green, and blue. There may be no other message. These flashing colors indicate that the pen display is not receiving a video signal. More here: [TSG: Pen display keeps flashing different colors every few seconds](tsg-pen-display-flashing-colors.md).

<figure><img src="../.gitbook/assets/image (135).png" alt=""><figcaption></figcaption></figure>

### The POWER SAVING message

Sometimes you will see a single message. Other times, you will also see "power saving" in the same box or in a separate message. The pen display usually shuts down a few seconds later.

<figure><img src="../.gitbook/assets/image (112).png" alt=""><figcaption></figcaption></figure>

The power-saving message can be confusing. It has nothing to do with power reaching the tablet. It indicates that the pen display is not receiving a video signal. The display shuts down to avoid wasting power.

If you see the power-saving message, do not investigate the display's power supply. The display is receiving enough power. Do not spend time solving power problems that do not exist.

### A note about getting enough power

A NO SIGNAL message requires that the pen display receives some power. If a pen display is not receiving enough power, it usually keeps turning on and off or looks too dim rather than showing NO SIGNAL. That said, make sure any required power cable (such as the red USB power lead on a 3-in-1 cable, or the dedicated wall power adapter) is connected as shown in the manual so the display hardware initializes properly.

### What you can tell from the NO SIGNAL message

The "no signal" message indicates a problem with the video signal. Because you can see the message, it also rules out several other problems.

* **The pen display is receiving power.** If the tablet were not receiving power, you would not see a NO SIGNAL message.
* **The backlight inside the display panel is working.** If the tablet's backlight were not working, this message would not be visible, or it would be incredibly difficult to read.
* **The display panel itself is working.** If the tablet is showing anything, the display panel can render pixels. Other components inside the tablet may still have problems, including the USB ports, HDMI circuitry, or internal cabling. These components can cause the NO SIGNAL problem.

### The pen still works

People are often surprised when the pen still works with a "no signal" message. The pen display can still function as a screenless tablet. It can send pen data to the computer even when it cannot receive a video signal.

### What has to happen for a picture to appear (3 steps)

When you plug a pen display into your computer, three things have to happen in order before you see an image:

1. **Your computer notices a screen is plugged in (physical detection).** The cable and port tell your computer, *"A monitor is attached here."*
2. **Your computer asks what the screen can handle (identity check).** The pen display replies with its name and supported resolutions and refresh rates (this info is called EDID - Extended Display Identification Data).
3. **Your computer sends a video signal the tablet can display.** Your graphics card (GPU) starts streaming the picture at a resolution and refresh rate the pen display supports.

**Why this helps you troubleshoot:**

* **Computer does NOT see the display + tablet shows NO SIGNAL:** Something failed in **Step 1 or Step 2** - usually the wrong port, a cable or adapter that doesn't carry video, a disabled laptop GPU port, or a stuck OS/GPU detection state.
* **Computer DOES see the display in Display Settings + tablet still shows NO SIGNAL:** Steps 1 and 2 worked, and **Step 3** failed - usually an unsupported resolution or refresh rate, a cable/adapter that can't handle the bandwidth, or a GPU display-output limit.

## Fundamentals of connecting a pen display

To troubleshoot a no-signal problem, understand how to connect a pen display correctly. This knowledge helps you identify, test, and solve connection problems.

There are three fundamental requirements for a pen display to work correctly when connected to your computer.

* First, the pen display must receive enough power.
* Second, the pen display must be able to send data to the computer. This data includes the pen's position, pressure, and tilt. If it cannot send this data, the pen will not work.
* Third, the pen display must receive a video signal from the computer. If it does not receive a video signal, you will see the "no signal" message.

To stress this point: if you see a "no signal" message, it relates to the video signal, not pen data.

Next, understand how cabling works. Some pen displays require three separate cables. Others require two cables or a three-in-one cable. Some displays support several options. Consult your pen display's documentation or customer support to determine the correct option.

### <mark style="color:$danger;">WATCH THESE VIDEOS!!!</mark>

Now that you know the fundamentals, watch these videos. They show how pen displays connect to computers with different cable types. Watch them before continuing with this guide. They may solve your problem directly.

{% embed url="https://youtu.be/iKl_3NYjlsY" %}

{% embed url="https://youtu.be/eyHkd3kcOZk" %}

### A map of the problem space

To guide your investigation, understand the overall problem space and where to direct your attention. This will also help you understand the topics introduced later in this guide.

Here is a list of problem areas, roughly in order from the computer to your tablet.

* First is the GPU, or graphics card. It may have a problem sending a video signal. The issue may involve specific GPU ports or the GPU driver.
* Next are the GPU ports. They may be obstructed or contain dust.
* Next is the cable from the GPU port to the drawing tablet. Consider only the cable that carries the video signal.
* Next are the drawing tablet's ports and internal components, including the display panel and backlight.
* Finally, consider the operating system and its configuration.

The problem might exist in any of these components. Troubleshoot each component to find the root cause.

## First troubleshooting steps

### Is this a new problem?

You might have bought a new pen display that has never worked - you have always seen this NO SIGNAL message. Or you may have used your pen display successfully before and suddenly started seeing a NO SIGNAL message.

As a general thought, you might want to prioritize different investigations depending on your situation:

* **If it NEVER worked**: prioritize wrong cabling, unsupported USB-C video, wrong port (on the computer or on the tablet), incompatible or one-way adapter, incomplete 3-in-1 connections, bad cable, or your computer already hitting its maximum number of screens.
* **If it WORKED BEFORE**: prioritize loose/failing cable, port/dock/adapter failure, OS/GPU update, display configuration change, sleep/wake state, resolution/refresh changes, or hardware failure.

### Restart your computer

One of the simplest ways to diagnose or resolve a "no signal" problem is to restart your computer. This can force the computer to redetect displays, and your pen display might start showing a video signal. It may not always work, but it is worth trying. If it does not work after one or two restarts, do not repeat it.

**Windows users - choose Restart, not Shut down:** By default, Windows 10 and 11 use a feature called **Fast Startup** that turns **Shut down** into a partial hibernation, saving driver state instead of resetting it. Clicking **Restart** forces a full reset of your display drivers. If your pen display repeatedly shows NO SIGNAL after powering on, try disabling Fast Startup (*Control Panel → Power Options → Choose what the power buttons do*).

### Verify that the operating system detects the tablet's display

If you plug in a pen display, the computer should detect it as another monitor. In your operating system's **Display Settings** (Windows **Settings → System → Display**, or macOS **System Settings → Displays**), you should see two displays. One should be your tablet's display.

This is the MOST IMPORTANT early investigation step. If the computer cannot detect the pen display's screen, it will never send a video signal.

If the computer does not see the display from the tablet, try the OS and GPU detection steps in [TSG: Computer does not detect the display](tsg-display-detection.md) first. If it still isn't detected, continue with the cable and port checks below.

| Windows 11                                                                     | macOS (Ventura and later)                   |
| ------------------------------------------------------------------------------ | ------------------------------------------- |
| <img src="../.gitbook/assets/tsg-no-signal-3.png" alt="" data-size="original"> | ![](../.gitbook/assets/tsg-no-signal-1.png) |

### Simplify the connection options and environment

* Temporarily:
  * Remove everything "in the middle" of the video connection. Try a direct connection from your computer to the video cable to the pen display. Remove docks, hubs, KVM (keyboard-video-mouse) switches, HDMI switches, HDMI adapters, and extension cables.
  * Remove additional docks, dongles, adapters, and video capture devices. These devices can interfere with how your operating system sends a video signal.
* **Using a laptop? Plug it into its wall charger while testing.** Some laptops reduce USB-C power/video output or power down their dedicated graphics card (GPU) when running on battery, which can cause NO SIGNAL on external video ports.

### Verify cable connections

* The user manual for your tablet includes connection diagrams that show which cable goes where. Make sure your connections are set up as shown in the manual.
* Key things to check:
  * Based on the connection diagram, are all the required cables used?
  * Are the cables seated properly in ports? Some might not be in all the way.
  * Check for dust, lint, or any other foreign objects in the port. They can prevent the connection from working.

### Check the input source on the pen display

Larger and higher-end pen displays (such as Wacom Cintiq Pro, Huion Kamvas Pro, XPPen Artist Pro, and Xencelabs models) have multiple video inputs - for example, HDMI, DisplayPort, and USB-C.

If the pen display's built-in on-screen display (OSD) menu (opened with the physical buttons on the tablet) is set to the wrong input, or if automatic input switching gets stuck, it will show NO SIGNAL even when your cables are fine. Open the tablet's OSD menu and manually select the port you actually plugged into.

### Verify that the operating system is trying to use the display

Even if your computer detects the display on your drawing tablet, your operating system might not be configured to use it. The operating system will not send a video signal to a display it is configured to ignore.

* **Windows:** Press **`Win + P`** and choose **Extend** or **Duplicate** (not "PC screen only"). In **Display Settings**, make sure the tablet is not set to "Disconnect this display" or "Show only on Display \<X>".
* **GPU control panel (Windows):** If Windows still will not enable the screen, open **NVIDIA Control Panel** (under *Set up multiple displays*), the **NVIDIA App** (*System → Display*), or **AMD Software: Adrenalin Edition**, and verify that the pen display is checked/enabled there.

### Isolate the cable, computer port, and pen display

These three quick swap tests pinpoint which component is at fault:

* **Test the video cable on another display:** Connect the HDMI or USB-C cable to a normal monitor or TV to rule out a bad cable.
* **Test the computer port with a known-good display:** Disconnect your pen display and plug a working monitor or TV into that same port on your computer. (This is easiest with HDMI; fewer regular monitors support USB-C video.)
* **Test the pen display with another HDMI source:** Connect your pen display to another PC, laptop, game console (such as an Xbox or Switch), or camera that outputs HDMI. If it shows an image there, the pen display's screen and HDMI input are working. More here: [DIAG: Checking if a pen display shows an HDMI video signal from other devices](diag-hdmi-from-other-sources.md).

### Depower your pen display

* Follow these steps in order. Do not skip any.
  * Turn off the tablet using the **power button**.
  * Disconnect all cables from the tablet. Do not disconnect only the power cable.
  * Wait 30 seconds to several minutes.
  * Reattach all cables.
  * Turn on the tablet.
* Variations to try:
  * Some people recommend disconnecting power, then holding the tablet's power button for a long time, such as 30 seconds, before reconnecting.
  * Some people recommend leaving the tablet disconnected for an extended period, such as 30 minutes, before reconnecting.

### Hard power reset your laptop (Embedded Controller / EC reset)

Just like a pen display can get stuck and need depowering, a laptop's internal power and USB-C controller - called the **Embedded Controller (EC)** - can lock up after static discharge, a sleep/wake glitch, or a flaky dock. When that happens, USB-C video can stop working completely (even if charging or USB data still works), and a normal Windows restart does **not** reset it because the battery keeps the controller powered.

To do a full hardware power reset on a laptop:

1. Shut down the laptop completely (not Sleep, not Restart).
2. Unplug **everything** - the laptop's wall charger, the pen display, and all other USB devices.
3. Press and hold the laptop's **power button for 30 to 60 seconds** (keep holding even if lights blink).
4. Wait 1 to 5 minutes, plug the charger back in, turn the laptop on, and reconnect the pen display.

## HDMI connection options

For the full setup walkthrough (including 3-in-1 cables), see [Connecting with HDMI](../guides/connecting/connecting-pen-display/connecting-pen-display-hdmi.md).

### The HDMI cable goes to your computer

Many people new to drawing tablets connect the HDMI cable from their pen display to their monitor. This never works because both the pen display and monitor wait to receive a video signal.

The HDMI cable from your tablet connects to your computer. Do not connect it to your monitor. Monitors do not send HDMI signals; they only receive them. Connecting your pen display to your monitor will not work.

### Use a different HDMI port on your computer

Your computer may have multiple HDMI ports. Try different ones.

### GPU HDMI vs motherboard HDMI

If you have a desktop computer, you may have HDMI ports on the GPU or motherboard. Always try the GPU's HDMI ports first. Use the motherboard's HDMI ports only as a last resort. (Also check for small black plastic dust caps covering unused GPU ports - they pull right off.)

Sometimes motherboard HDMI ports cannot send a video signal because of missing internal hardware. They may also be disabled in the computer's BIOS and difficult to enable. Do not spend time troubleshooting motherboard HDMI problems early in your investigation.

More here: [Motherboard HDMI vs GPU HDMI ports](../guides/connecting/connecting-pen-display/motherboard-vs-gpu-hdmi.md).

### HDMI adapters

If your PC has a DisplayPort or DVI output, or a USB-C port that supports DisplayPort Alt Mode, you may need an adapter. Test without an adapter first if possible, because adapters are a frequent source of NO SIGNAL problems.

* **Watch out for unidirectional (one-way) adapters:** Many DisplayPort-to-HDMI and USB-C-to-HDMI adapters only send video in one direction. Make sure the adapter is designed for your **computer's output port → the tablet's input port** (for example, DisplayPort source to HDMI display, not HDMI source to DisplayPort display).
* **Avoid cheap USB-A to HDMI adapters:** Standard USB-A ports do not output native video. Adapters that add HDMI over USB-A rely on DisplayLink drivers and often cause lag, color issues, or NO SIGNAL problems with pen displays.

More here: [Using HDMI adapters with pen displays](../guides/pen-displays/hdmi-adapters/).

### Avoid HDMI splitters

HDMI splitters can also be a bit "flaky" and can cause a NO SIGNAL problem. More here: [Using HDMI splitters with pen displays](../guides/pen-displays/hdmi-splitters.md)

* Try connecting without an HDMI splitter.

### Swap HDMI ports

If you already have a working external monitor, try swapping its connection with your pen display. For example, if the monitor works through an HDMI port, connect the pen display to that port. Changing which ports you use can resolve the problem.

### Check for a worn 3-in-1 cable or loose tablet port

If your pen display used to work with a 3-in-1 cable and suddenly shows NO SIGNAL - even though the screen powers on and the pen still moves the cursor - there may be physical wear where the cable meets the tablet.

Repeated bending where the cable exits the pen display (or hangs over the edge of a desk) can break the thin internal HDMI video wires inside a 3-in-1 cable while leaving the thicker USB data and power wires intact - or it can loosen and damage the tablet's USB-C port itself.

**Quick check:** While everything is plugged in, gently support or slightly move the cable near the tablet's plug (without forcing it). If the image briefly flickers or your computer plays a device connect/disconnect chime, see [TSG: Tablet is sensitive to how the USB-C cable is plugged in](tsg-usbc-cable-jiggle.md) to determine whether the cable or the tablet's port is at fault.

## USB-C connection options

For the full setup walkthrough (one-, two-, and three-cable options), see [Connecting a pen display with USB-C](../guides/connecting/connecting-pen-display/connecting-pen-display-usbc.md).

### Windows says "Display connection might be limited"

If Windows pops up a notification saying **"Display connection might be limited"** when you plug in your pen display, it means Windows detected a device trying to send video over USB-C (DisplayPort Alt Mode), **and the video connection failed**.

The most common reasons:

* **Your computer's USB-C port does not support video** (it only handles data/charging).
* **Your USB-C cable cannot carry video** (charging or data-only cable, or not full-featured).
* **You are plugged into a plain USB-C hub** rather than directly into the computer (standard USB-C hubs almost never pass video through their downstream USB-C ports).
* **Your laptop's USB-C controller is stuck** and needs a [full laptop power reset](#hard-power-reset-your-laptop-embedded-controller-ec-reset).

### Verify you are using the right USB-C port on the pen display

Many modern pen displays (including Huion Kamvas, XPPen Artist Gen 2 / Pro Gen 2, and Wacom models) have **two USB-C ports** that are not interchangeable. Typically, one port is **full-featured** (video + data) and the other is **power-only** (or dedicated to the 3-in-1 cable).

If you plug your video cable into the power-only port, the tablet may turn on and show NO SIGNAL. Check the icons next to the ports or your tablet's manual and try the other USB-C port.

### Verify you are using a USB-C cable that can carry a video signal

USB-C describes a connector shape. Most of the time, you cannot tell by looking at a USB-C cable whether it can carry a video signal. More here: [USB-C DisplayPort Alt Mode](../guides/pen-displays/usbc-dp-alt-mode.md).

Do not use arbitrary USB-C cables. For example, charging cables carry only power. Other USB-C cables carry only data. A data-only USB-C cable lets your pen work, but does not resolve the NO SIGNAL problem. Use a cable that carries a video signal.

USB-C cables are not always marked, but look for these signs:

* Is it a USB-C Thunderbolt cable? It should have a Thunderbolt logo.
* USB-C cables described as "full-featured" carry a video signal.
* The cable documentation may explicitly say that it carries a video signal or supports DisplayPort Alt Mode, often abbreviated as DP Alt Mode.

### Verify you are using the correct USB-C cable that came with the tablet

**Note:** Some pen displays come with multiple USB-C cables. Usually, one carries the video signal, and the other supplies power. These cables may look exactly alike or be difficult to tell apart.

### Try a different USB-C cable orientation

Most USB-C cables work in either orientation. This is an intentional feature of the USB specification. However, some cables or ports appear sensitive to cable orientation. Flip the cable and test the other orientation.

The **Wacom One 2019 (DTC-133) is very sensitive to the orientation** of the 3-in-1 cable in its USB-C port. The working orientation has the cable extend from the left side of the Wacom One. As far as I know, this is the only pen display with a deliberate preference for USB-C cable orientation.

### Try other USB-C ports on your computer

USB-C ports on your computer may or may not support a video signal.

You might see indicators next to a port that it can carry a display signal. These include a **Thunderbolt** symbol (which has an arrow at the bottom - do not confuse it with a plain lightning bolt, which only means charging/power), or labels such as "VIDEO," "DP ALT MODE," "DP," or "USB4."

If your computer has multiple USB-C ports, not all may support a video signal. It could be all, some, or none of them. Many working ports (like on MacBooks or mini PCs) have no label at all, so read your computer's documentation to be sure.

### Avoid plugging into a plain USB-C hub

Standard USB-C hubs (the inexpensive multi-port dongles that add USB-A, SD card, and HDMI ports) almost never pass a USB-C video signal (DisplayPort Alt Mode) through their downstream USB-C ports. Those extra USB-C ports on a hub are usually data-only or power-only.

If you plug a pen display's USB-C video cable into a plain USB-C hub, you will get NO SIGNAL (or Windows' "Display connection might be limited" message). Plug directly into a video-capable USB-C port on your computer - or, if you must use a hub/dock, use a true Thunderbolt 4 / USB4 dock that explicitly supports downstream USB-C video.

### USB-C ports on your computer's motherboard

Most desktop PCs do not support video over USB-C at all - switching to an HDMI / 3-in-1 cable is usually the easiest fix. If your desktop motherboard's I/O panel *does* have a Thunderbolt or video-capable USB-C port, it may still have no video signal until you route video from your GPU into it:

* Connect a DisplayPort cable from your GPU to a DP IN port on the motherboard I/O panel.
* Restart the computer.

More here: [DisplayPort passthrough to USB-C](../guides/connecting/connecting-pen-display/dp-to-usbc-passthrough.md).

### USB-C ports on a GPU

These are rare. If you have a GPU with a USB-C port, it can almost always send a video signal. However, it usually sends only a video signal. USB-C ports on a GPU typically do not support data or power. More here: [Connecting a pen display to a USB-C port on a GPU](../guides/connecting/connecting-pen-display/connecting-pen-display-gpu-usbc.md).

### Manufacturer versus third-party cables

In theory, any USB-C cable that carries a video signal will work. However, start by testing the USB-C cable provided by the manufacturer. Some pen displays also have recessed USB-C ports that physically prevent thicker third-party cable housings from seating all the way. More here: [Recessed USB-C ports](../guides/connecting/recessed-usbc-ports.md), [TSG: USB-C cable does not fit into USB-C port](tsg-usbc-port-too-small.md), and [Using 3rd-party cables with your drawing tablet](../guides/connecting/3rd-party-cables-for-drawtab/).

## Display limits, settings, and edge cases

### Test with your pen display as your only display

* If your computer has other displays connected, disconnect them. Then connect **only** your pen display. Sometimes computers have problems when multiple displays are in use, so this can force the system to use the pen display.
* If that works, start reconnecting the other displays until they are all plugged back in and working.

### Desktop PCs: watch for the boot logo (BIOS / POST test)

When testing with **only** your pen display connected directly to your desktop GPU (HDMI is most reliable for this test), restart your computer and watch the pen display closely as the PC powers on:

* **You see the motherboard logo, BIOS screen, or Windows spinning logo, and *then* it switches to NO SIGNAL once Windows loads:** This proves your pen display, cable, and GPU port hardware are all working. The problem is strictly an **operating system setting, unsupported resolution/refresh rate, or GPU driver**.
* **You see NO SIGNAL even during startup:** This points toward a **cable, wrong port, adapter, or hardware** problem. *(Note: many laptops and USB-C video ports do not show startup logos on external displays, so this test is mainly reliable on desktop PCs using HDMI or DisplayPort.)*

### Maximum number of display outputs (desktop GPUs and MacBooks)

Your computer may have more physical video ports than active displays it can drive at once:

* **Desktop GPUs and high-refresh gaming monitors (DSC limit):** Many modern GPUs (including NVIDIA RTX 30/40/50 series) have **4 internal display outputs ("heads")**, which people assume means 4 monitors. However, a high-resolution, high-refresh monitor that uses **DSC (Display Stream Compression)** - such as a 4K 144Hz/240Hz or super-ultrawide gaming monitor - can silently use **2 internal heads** instead of 1. That means two high-refresh gaming monitors can use up all 4 internal outputs, leaving an open physical port on the GPU with NO SIGNAL when you plug in a pen display.
  * **10-second test:** Temporarily drop your main gaming monitor(s) to **60 Hz**. If the pen display suddenly appears in Display Settings, DSC output limits were the cause. You can lower one monitor's refresh rate, disable DSC in that monitor's on-screen display (OSD), or plug a secondary non-drawing monitor into your motherboard's integrated graphics (if available).
* **Apple Silicon MacBooks:** Base **M1 and M2** MacBook Air and MacBook Pro models natively support only **one** external display (and base **M3** models support a second external display only with the laptop lid closed). If you already have an external monitor connected, plugging in a pen display will result in NO SIGNAL. Disconnect the other external monitor to test.

### Gaming and creator laptops: check GPU / "Eco Mode" settings

Many gaming and creator laptops have **two graphics chips**: integrated graphics (built into the CPU for battery life) and a dedicated graphics card (GPU, such as NVIDIA GeForce or AMD Radeon). On these laptops, individual HDMI and USB-C ports are physically wired to *one* of those chips.

If your laptop is set to an **Eco Mode** or **integrated-only (iGPU-only)** power profile to save battery - for example in **ASUS Armoury Crate**, **Lenovo Vantage**, **MSI Center**, or **HP OMEN Gaming Hub** - it shuts off the dedicated GPU, which makes any HDMI or USB-C port wired to that GPU go completely dead (NO SIGNAL and not detected by Windows).

**What to try:**

* Open your laptop's control utility and switch the GPU mode to **Standard** or **Hybrid** (not Eco / iGPU-only), then restart.
* Plug the laptop into its wall charger while testing.
* *(NVIDIA laptops)* Open **NVIDIA Control Panel → Configure Surround, PhysX** - the diagram shows which physical HDMI and USB-C ports belong to the NVIDIA GPU versus the built-in graphics.

### Test mirror vs extend for your desktop

* Your PC will typically already have one monitor attached. The pen display will be the second screen.
* You have two options in your operating system:
  * Mirror the contents of your desktop across both screens. This means they will show the same thing.
  * Extend the contents of your desktop across both screens. This means that the screens will show different things.
* If you get no signal in extended mode, try mirrored mode, and vice versa.

### Test video resolution and refresh rates

If your computer recognizes an attached display but you still get no signal, try changing the resolution and refresh rate for that display. Sometimes a misconfigured refresh rate or unsupported resolution causes the computer to stop sending a signal - for example, a Windows update can reset the refresh rate to an unsupported value. Changing it back to 60 Hz can make the display work again.

1. As a baseline, set your computer to your pen display's **native resolution and 60 Hz**.
2. If that still gives no signal, lower the resolution (even down to a low fallback resolution) and refresh rate separately to see if an image appears.
3. If it works at lower settings, step back up to what the tablet supports.

If it only works at lower settings, it often points to a cabling or adapter bandwidth issue. For example, an older HDMI cable may support 1920 × 1080 at 60 Hz but show no signal at 2560 × 1440 at 60 Hz. This is another reason to test with the cables provided by the manufacturer.

### Turn off HDR, 10-bit color, and Variable Refresh Rate (VRR)

If your computer **does** detect the pen display in Display Settings, yet the screen still shows NO SIGNAL or keeps flashing black, your GPU may be sending a signal feature the pen display (or cable/adapter) rejects:

* **HDR (High Dynamic Range):** Turn **Use HDR** off for the pen display in Windows Display Settings or macOS Displays.
* **Color depth (10-bit / 12-bit):** Drop output color depth to **8 bpc (8-bit)** in NVIDIA Control Panel or AMD Software: Adrenalin Edition - 10-bit color requires extra bandwidth that can push a cable or adapter over its limit.
* **VRR (Variable Refresh Rate) / FreeSync / G-Sync:** Some pen displays reject variable refresh rate signals. Disable Variable Refresh Rate (Windows) or FreeSync / G-Sync / Auto Refresh in your GPU control panel and lock the display to **60 Hz**.
* **HDCP (High-bandwidth Digital Content Protection):** Occasionally an older pen display or adapter fails copy-protection negotiation (especially when streaming DRM video). If your GPU control panel allows disabling HDCP for testing, or if you can switch from HDMI to DisplayPort, try that to isolate it.

### macOS accessory permissions

On Apple Silicon Macs, macOS can prompt you to allow USB-C or Thunderbolt accessories to connect. If a prompt was accidentally dismissed or denied, check **System Settings → Privacy & Security → Allow accessories to connect** and try setting it to **Ask for New Accessories** or **Always**, then reconnect the tablet.

### Get the tablet to work with another computer, then reattach it to your computer

Some users report that, after seeing NO SIGNAL on their pen display, they connect it to another computer where it works. They then reconnect it to the first computer, where it also starts working.

See this Reddit comment: [**r/huion - No signal - imac**](https://www.reddit.com/r/huion/comments/109wjgx/comment/j41ekyk/?utm_source=share\&utm_medium=web2x\&context=3) (2023-01-12).

The reason this process might work is unclear. Fully depowering the pen display may help. The connection to another computer may also change something inside the pen display. Try this if the problem continues.

## Drivers, firmware, and triggers

### Reinstalling drawing tablet drivers is not going to be helpful

Drawing tablet drivers do not affect the video signal. Updating or reinstalling them will not solve a "no signal" problem. Some people report that the problem disappeared after they installed a tablet driver, but this is often indirect. Installing the driver usually requires a reboot, which may fix the problem.

Do not reinstall your tablet driver repeatedly. It will not help.

### Reinstalling or updating GPU drivers might help

Sometimes your computer randomly fails to detect a display or stops sending it a video signal. This can result from a GPU driver issue, so reinstalling or updating the driver might help. Some sources also recommend testing an older GPU driver version.

### Tablet firmware updates

Some monitors require firmware updates before they can correctly receive a display signal. For example, [this ASUS monitor required a firmware update](https://www.asus.com/lk/support/FAQ/1045839/) to receive video over USB-C.

**Important:** Do not install firmware updates in the general hope that they will improve things. Consult your manufacturer or support team to verify whether they recommend a firmware update.

### Possible triggers

One surprising aspect of the NO SIGNAL problem is that it can occur on a previously working system.

These events can trigger it:

* A GPU driver update
* An operating system update
* Your computer was sleeping or hibernating
  * **Windows sleep/wake fix:** If your pen display works after a restart but shows NO SIGNAL every time Windows wakes from sleep, check two Windows power-saving settings (*Control Panel → Power Options → Change plan settings → Change advanced power settings*):
    * **USB settings → USB selective suspend setting:** Set to **Disabled** (stops Windows from powering down USB-C/Thunderbolt links during sleep).
    * **PCI Express → Link State Power Management:** Set to **Off** (prevents GPU/Thunderbolt wake drops).

## Advanced troubleshooting

If you are comfortable editing system files, booting into Safe Mode, or using a terminal - and want to try clearing a corrupted Windows/macOS display cache, performing a clean GPU driver reinstall with Display Driver Uninstaller (DDU), or running Linux `drm`/`dmesg` diagnostics - see [TSG: Advanced NO SIGNAL and display detection fixes](tsg-no-signal-advanced.md).

## Contacting customer support

If the steps above did not solve the issue - or if you want help before spending more time troubleshooting - reach out to your tablet manufacturer's support team. Including these details in your first message will save several rounds of back-and-forth:

* Your exact **tablet model number** and **operating system** (Windows/macOS version).
* **How it is connected** (3-in-1 cable, single USB-C, HDMI + USB, and any adapters/docks).
* Whether it **never worked** or **worked previously** and stopped.
* Whether the **pen still moves the cursor** on your main monitor.
* Whether the tablet appears in **OS Display Settings** as a second monitor.
* Results of any swap tests (for example, whether the tablet worked on another computer or HDMI source).

## Other resources

### Reddit threads

* [**r/XPpen - Tips when there is "No Signal" and/or tablet is recognized as a keyboard and not as a display monitor for PC + additional stuff**](https://www.reddit.com/r/XPpen/comments/z2h51j/tips_when_there_is_no_signal_andor_tablet_is/) 2022-11-22

### OS troubleshooting guides

* [Microsoft Support - Troubleshoot external monitor connections in Windows](https://support.microsoft.com/en-us/windows/troubleshoot-external-monitor-connections-in-windows-10-5b46f4a4-9634-06bb-7622-f960facdfd49)
* [Windows Central - How to fix a second monitor not being detected on Windows](https://www.windowscentral.com/how-fix-your-second-monitor-not-being-detected-windows-10)
* [TheHowToGuy123 - How To Enable Motherboard HDMI Port for Multiple Monitors - Use Graphics Card & Integrated Graphics](https://youtu.be/_Ftk8jQhsqE) 2020-07-03

### Manufacturer guidance

#### Huion

* [Huion Support - What to do if your Huion pen display shows a black screen or No Signal](https://support.huion.com/en/support/solutions/articles/44001154156-what-to-do-if-your-huion-pen-display-shows-a-black-screen-or-no-signal)
* [Huion Support - How to fix Kamvas 13 No Signal / black screen problem](https://support.huion.com/en/support/solutions/articles/44001949665-how-to-fix-my-kamvas-13-no-signal-black-screen-problem-)

#### Wacom

* [Wacom Support - My Wacom Pen Display has no image on the screen. What do I do?](https://support.wacom.com/hc/en-us/articles/1500006336902-My-Wacom-Pen-Display-has-no-image-on-the-screen-What-do-I-do)

#### XPPen

* [XPPen FAQ - Connecting Artist 2nd Gen displays using a USB-C to USB-C cable (No Signal / Power Saving)](https://www.xp-pen.com/faq/how-do-i-connect-artist-10-2nd-artist-12-2nd-artist-13-2nd-artist-16-2nd-to-my-computer-using-usb-c-to-usb-c-cable.html)
