# TSG: Tablet driver does not detect the tablet

## Overview

The "tablet not connected/detected" problem is fundamentally that your driver cannot "see," "find," or "communicate" with the drawing tablet. The driver will often claim that the tablet "is not connected" or "is not detected." This may happen even if the tablet is connected with the correct cables.

* If this happens with a **pen tablet (a screenless tablet)**, then the tablet isn't functional at all.
* If this happens with a **pen display (a screen tablet)**, the display will work, but you will not be able to use the pen. The pen display works only as a monitor.

## Keeping it real

{% hint style="info" %}
I want to be candid with you. If simple cabling issues do not cause this problem, it is usually difficult to diagnose and solve. In those cases, I have never discovered a consistent solution or a root cause.
{% endhint %}

## Quick triage: does your computer see the tablet at all?

The same generic "Device Disconnected" message can come from very different causes. Before trying fixes at random, run these two quick checks to narrow down where the breakdown is:

1. **Does the operating system notice the USB connection?** Unplug and replug the tablet's USB cable. Listen for a USB connect chime on Windows, or check **Device Manager** (Windows) / **System Information → USB** (macOS) to see if a device appears.
   * **If NO:** The tablet driver is not the culprit - the USB data signal never reached your computer. Focus on the **Connection troubleshooting**, **3-in-1 cable**, **Depowering**, and **Test with another computer** sections below. Reinstalling drivers will not fix a dead USB link.
2. **Does the pen still move the cursor (or work with Windows PNP)?** If the operating system *does* see the tablet - or the pen moves the cursor when no driver is running (see [DIAG: Testing with Windows PNP drawing tablet drivers](diag-windows-pnp-tablet-drivers.md)) - then **your hardware and cable are working**. Focus on **permissions, driver services, driver version, or software conflicts** below.

## Driver message

Here are several examples of how the driver indicates the tablet is not connected.

{% tabs %}
{% tab title="Huion" %}
<figure><img src="../.gitbook/assets/tsg-tablet-driver-does-not-detect-tablet-1.png" alt="" width="563"><figcaption></figcaption></figure>
{% endtab %}

{% tab title="Wacom Center" %}
<figure><img src="../.gitbook/assets/tsg-tablet-driver-does-not-detect-tablet-2.png" alt="" width="563"><figcaption></figcaption></figure>
{% endtab %}

{% tab title="XP-Pen" %}
<figure><img src="../.gitbook/assets/tsg-tablet-driver-does-not-detect-tablet-3.png" alt="" width="563"><figcaption></figcaption></figure>
{% endtab %}
{% endtabs %}

## Why this error can be very confusing

The problem can occur even if your tablet is physically connected to the computer.

Your operating system may "beep" when you plug the tablet in and may even list the tablet as a device. At the same time, the driver may insist the tablet is not connected.

## What is not being detected

**The digitizer**

Your tablet is a plastic shell that contains at least one component - the tablet digitizer. This digitizer is the fundamental component that interacts with the pen. When a driver says your tablet is not connected, it refers to this digitizer.

For a pen display (screen tablet), there is another component - the screen. Your computer detects the screen separately from the tablet digitizer. This explains why the display still works.

**Ignore messages about keyboards**

The digitizer is the primary component of a pen tablet (screenless tablet), although some pen tablets have other components. You may, for example, see your tablet detected as a keyboard because it has keyboard-like buttons.

## NO SIGNAL for pen displays

Another kind of connection problem is the "NO SIGNAL" problem. It has nothing to do with the digitizer and is a completely unrelated topic. It means a pen display cannot detect a video signal from the computer. If you are experiencing the NO SIGNAL problem, then go here: [TSG: Pen display shows NO SIGNAL message](tsg-no-signal.md).

## Basic troubleshooting

* **Restart your computer.** On Windows, choose **Restart** rather than **Shut down** - Windows Fast Startup partially hibernates drivers on Shut down instead of resetting them.
* **Restart the driver's background service (especially after sleep).** Tablet drivers have two parts: a background service (such as `Wacom Professional Service`) and the settings window you open. After waking from sleep, the background service can hang so the settings app claims no device is connected. Try restarting the driver service directly (for example, **Wacom Center → Settings → Restart Driver**, or in Windows **Services** (`services.msc`)).
* **Verify you installed the right driver for your exact model and generation.** Often, if a driver does not support your tablet (especially with Wacom), the driver will explicitly say that the tablet is not supported (see [TSG: Driver no longer supports a drawing tablet](tsg-driver-drops-drawtab-support.md)). However, in some cases - such as installing the wrong driver branch or generation for Huion or XPPen (for example, v14 vs. v15, or Gen 1 vs. Gen 2) - the driver may simply show "Device Disconnected."
* **Uninstall and reinstall the driver.** Then restart the computer.
* **Check for a more recent version of the driver.** Install it, then restart the computer.
* **If you are using a pen display, verify it is getting enough power.**
* **Wireless tablets: don't use wired and wireless at the same time.** If your tablet supports Bluetooth or a wireless USB dongle, unplug the dongle and turn off Bluetooth while testing over a wired USB cable.

## Connection troubleshooting

* Make sure your USB port can send and receive data by testing with other devices such as a keyboard or mouse.
* Try unplugging other USB devices, leaving only the tablet, then plug the other devices back in.
* If you have a USB hub, try not using it. You can also try a different hub.
* If your USB cable connects through a USB adapter, try connecting it directly to the computer.
* If your USB cable connects through an extension cable, try connecting it directly to the computer.
* Check that the USB ports and cable ends are clean. Remove any lint or debris.
* Try a different USB cable. Make sure the cable supports data, not only power.
* Try a different USB port.
* Unplug and reconnect the USB cable.
* Check your tablet documentation. Some tablets have a "reset" option.

## Test the tablet with another computer

The issue may be specific to your computer, so try with another computer.

* If it doesn't work there (and neither computer plays a USB connect chime), that strongly suggests a problem with the cable or the tablet's internal hardware.
* If it does work there, then retry with your own computer.

## 3-in-1 cable: Check that the data cable is not connected to power

A 3-in-1 cable often has three ends:

* USB-A or USB-C for power. This often has a red end or flag.
* USB-A for data.
* HDMI.

Things to try:

* Double-check how it is connected.
* Make sure all three cables are connected.
* The cable for power (usually marked with red plastic or a red label) should go into a power adapter, and the black USB data cable must go into a USB data port on your computer.

## Reset the tablet

* This is an option for SOME tablets. More here: [DIAG: Resetting a drawing tablet](diag-reset-drawtab.md)

## Windows checks

### Check if Windows PNP drivers work

Windows has some limited built-in support for tablets. Not all tablets work with Windows PNP, but many do. Try this test: [DIAG: Testing with Windows PNP drawing tablet drivers](diag-windows-pnp-tablet-drivers.md).

If it works correctly with PNP drivers, it points to a problem with the manufacturer's driver rather than the tablet hardware.

### Check for competing or leftover tablet drivers

It is worth checking whether you have drivers installed from more than one tablet brand (or leftover files from an older driver or OpenTabletDriver). Tablet drivers can conflict when multiple drivers try to claim the same device.

To be clear, I have seen "Device Disconnected" happen even on systems with only a single tablet driver installed, so this is not always the cause - but it is still worth ruling out. Uninstall all tablet drivers, run the cleanup tool, restart your computer, and reinstall only the one driver you need:

* [Using multiple tablet drivers on the same computer](../guides/drivers/multiple-tablet-drivers.md)
* [Tablet Driver Cleanup tool](../guides/drivers/tablet-driver-cleanup-tool.md)

### Check for interfering background software

Certain background utilities (such as gaming/controller tools or peripheral suites) can interfere with how Windows handles USB HID devices. See [TSG: Background software interfering with the tablet driver](tsg-background-software.md).

### Huion: Administrator privileges button

On Windows, Huion's v14 and v15 drivers include an **Administrator privileges** button (in v15: **Settings → General → Administrator privileges**). Personally, I hate the idea that anyone should have to run a tablet driver with administrator privileges, but Huion officially recommends trying it and some users report that it resolves "Device Disconnected."

### Power options for the tablet

Some people say this has helped them. I'm not sure.

* In **Device Manager**, select **View > By container**.
* Find your tablet.
* A list of devices appears under it.
* For each device under the tablet, right-click and select **Properties**.

Uncheck **Power Management > Allow the computer to turn off this device to save power** if that option exists for the device.

## macOS checks

{% hint style="info" %}
I do not have extensive personal experience troubleshooting macOS, so treat the items below as starting points to investigate rather than guaranteed fixes.
{% endhint %}

* **Check Input Monitoring, Accessibility, and Login Items:** Modern macOS can silently block a tablet driver from reading USB input unless the driver is allowed in **System Settings → Privacy & Security → Input Monitoring** and **Accessibility**, as well as enabled under **General → Login Items & Extensions**.
* **Re-add "stale" permissions after updates:** After a macOS or driver update, a permission checkbox may still look enabled even though macOS stopped trusting the updated binary. Select the driver entry, click **`-`** to remove it, click **`+`** to add it back (for Wacom, you may need to press `Cmd + Shift + .` in the file picker to reveal the hidden `WacomTabletDriver` binary), and reboot.
* **Check accessory permissions (Apple Silicon):** On Apple Silicon Macs, check **System Settings → Privacy & Security → Allow accessories to connect**. If a prompt was accidentally dismissed, set it to **Ask for New Accessories** or **Always** and reconnect the tablet.

## Manufacturer support pages

* **Wacom**: What does the error message “A supported tablet is not found on the system” or "No Wacom device connected to your computer" mean and how do I fix it? ([**link**](https://support.wacom.com/hc/en-us/articles/1500006339862))
* **Huion**: What To Do When Huion Driver Shows Device Disconnected? ([**link**](https://support.huion.com/en/support/solutions/articles/44001163422-what-to-do-when-the-huion-driver-shows-device-disconnected-or-no-devices-connected-))

## Depowering and time

Sometimes, waiting out the problem is all you can do. Some people report leaving their tablet disconnected for a few days, after which it starts working again. Both times I have encountered this problem, nothing I did seemed to work. I waited, and it eventually resolved itself.

One likely reason this happens is that the **internal USB controller/hub** inside the tablet (especially on pen displays) can lock up and stay stuck until all residual electrical charge drains out. Before waiting days, try forcing that reset deliberately:

* **Fully depower the tablet:** Turn off the tablet, unplug **all** cables (both power and USB), wait several minutes, and reconnect.
* **Using a laptop?** Try a [laptop hard power reset (Embedded Controller / EC reset)](tsg-no-signal.md#hard-power-reset-your-laptop-embedded-controller-ec-reset) to reset a stuck USB-C controller on the laptop side.

## Hardware failure and modification

Inside a pen display, the LCD screen and the pen digitizer are separate boards wired through an internal USB hub. If a pen display shows a normal image on screen but produces **zero** USB connection chime on two different computers, that internal USB hub or ribbon cable may have failed while the display panel itself still works.

I do not recommend opening your tablet, as it will likely void your warranty. However, people have addressed this problem on some models by modifying internal hardware.

* Huion Kamvas 22 Plus modification: [**r/huion - DIY Huion Kamvas 22 Plus Fix for Device Disconnected / pen stopped working.**](https://www.reddit.com/r/huion/comments/1hl1ozv/diy_huion_kamvas_22_plus_fix_for_device/) 2024-12-23

## Still not solved?

If none of these suggestions are helping, then contact support: [Contacting support](../basics/support.md).

In the meantime, you may be able to use alternative drivers on Windows:

* Windows PNP drivers: [Windows PNP support for drawing tablets](../guides/platforms/windows/windows-pnp-support.md)
* OpenTabletDriver: [Install OpenTabletDriver on Windows](https://docs.sevenpens.com/opentabletdriver/otd-windows-install)

## Notes

* When you plug in or unplug the tablet, check whether the computer beeps. This at least indicates the computer recognizes a connected device.
* Sometimes this problem is sporadic. I have experienced it with a tablet that started working after about 30 minutes of restarts.
* Some vendors like Huion recommend disabling antivirus when reinstalling the drivers. I do not recommend this, but some people say it has helped.

## Other threads

* 2025-01-13 - [**r/huion - This might also help u with "Device Disconnected" screen is working fine but pen is not working. I tried this process and it worked for me**](https://www.reddit.com/r/huion/comments/1i0g95y/this_might_also_help_u_with_device_disconnected/) 2025-01-13
