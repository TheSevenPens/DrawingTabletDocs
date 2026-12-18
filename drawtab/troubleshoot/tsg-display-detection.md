# TSG: Computer does not detect the display

## Overview

* To use your pen display, your computer must detect the display panel inside it as an additional monitor.
* Most of the time, when you plug your tablet into your computer, this happens automatically.
* Unfortunately, sometimes your operating system or GPU needs help detecting the screen.

Open your operating system's **Display Settings** (Windows **Settings → System → Display**, or macOS **System Settings → Displays**). If you don't see a second monitor listed there, your computer does not think the display part of your pen display is attached. (For the broader video-signal troubleshooting guide - and a quick overview of the [3 steps required for a picture to appear](tsg-no-signal.md#what-has-to-happen-for-a-picture-to-appear-3-steps) - see [TSG: Pen display shows NO SIGNAL message](tsg-no-signal.md).)

<figure><img src="../.gitbook/assets/tsg-display-detection-3.png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/tsg-display-detection-4.png" alt="" width="563"><figcaption></figcaption></figure>

## Don't bother reinstalling the tablet drivers

Your computer treats your pen display as two separate devices:

* A pen tablet (input device) - talked to by the **tablet driver**.
* A monitor (display device) - talked to by your **operating system and GPU**.

Reinstalling the tablet driver will not make the operating system detect the monitor. Focus on the OS, GPU, and physical video connection instead.

## Restart the computer

Before digging into settings, restart your computer once. A clean reboot often triggers display detection. On Windows, choose **Restart** rather than **Shut down** (Windows Fast Startup partially hibernates drivers on Shut down instead of resetting them).

## Windows display detection tools

### Use Windows built-in display detection

In **Settings → System → Display → Multiple displays**, click **Detect** to force Windows to scan for attached screens.

<div align="left"><figure><img src="../.gitbook/assets/tsg-display-detection-5.png" alt="" width="375"><figcaption></figcaption></figure></div>

### Check `Win + P`

Press **`Win + P`** to open the Project menu. Try switching to **Extend** or **Duplicate** to see if it makes a difference.

<figure><img src="../.gitbook/assets/image (16).png" alt="" width="375"><figcaption></figcaption></figure>

### Reset the graphics driver (`Win + Ctrl + Shift + B`)

Press **`Win + Ctrl + Shift + B`** to restart the Windows graphics driver without rebooting. Your screen will flash black briefly and you may hear a beep.

* [Puget Systems - How Ctrl+Win+Shift+B Changed My Life](https://www.pugetsystems.com/support/guides/how-ctrlwinshiftb-changed-my-life/)

### Check Windows Device Manager

Right-click the **Start** button → open **Device Manager** → click **View → Show hidden devices**. Look for four specific clues:

* **Display adapters → "Microsoft Basic Display Adapter":** If Windows fell back to this generic driver (common after a Windows update or fresh install), **multi-monitor output is disabled** - only one screen will work until you install the actual NVIDIA, AMD, or Intel graphics driver.
* **Display adapters → Yellow warning triangle (Code 43 / Code 10):** Your GPU driver failed to start and needs to be reinstalled or updated.
* **USB Connector Managers → `UCM-UCSI ACPI Device` with a yellow warning triangle:** Common on Windows laptops - this means the laptop's USB-C controller crashed, which kills USB-C video even if charging or USB data still works. Try a [laptop hard power reset (Embedded Controller / EC reset)](tsg-no-signal.md#hard-power-reset-your-laptop-embedded-controller-ec-reset).
* **Monitors → Greyed-out ("ghost") or duplicate Generic PnP Monitor entries:** Stale monitor entries can sometimes interfere with re-detection. Right-click any greyed-out monitor entries → **Uninstall device**, then click **Action → Scan for hardware changes** (or restart).

## GPU-specific detection tools (Windows)

### NVIDIA Rigorous Display Detection

If you have an NVIDIA GPU, the NVIDIA Control Panel has a **Rigorous Display Detection** option that can find displays Windows misses:

* Open the **NVIDIA Control Panel** (or check *System → Display* in the **NVIDIA App** to verify the display isn't unchecked).
* Navigate to **Display → Set up multiple displays → Select the displays you want to use**.
* Click **My display is not shown...** to launch the **Detect Missing Display** dialog.
* Click **Rigorous Display Detection**.

![](../.gitbook/assets/tsg-display-detection-1.png)

![](../.gitbook/assets/tsg-display-detection-2.png)

### Intel Graphics Command Center

If your computer (such as a laptop or mini PC) uses an integrated Intel GPU on Windows, install and open the **Intel Graphics Command Center** from the Microsoft Store to scan for and enable additional displays.

### AMD Software: Adrenalin Edition

If you have an AMD GPU, open **AMD Software: Adrenalin Edition → Gaming → Display** (or the Display settings panel) to verify the pen display is recognized and enabled.

## macOS display detection tools

* **Force Detect Displays:** Open **System Settings → Displays**, then press and hold the **`Option`** key on your keyboard. A **Detect Displays** button will appear in the lower-right corner - click it.
* **Allow USB-C / Thunderbolt accessories:** On Apple Silicon Macs, check **System Settings → Privacy & Security → Allow accessories to connect**. If a connection prompt was previously dismissed, set it to **Ask for New Accessories** or **Always** and reconnect the tablet.
* **Check external display limits:** Base M1 and M2 MacBooks natively support only one external display (and base M3 models support a second only with the lid closed). Disconnect any other external monitor to test.
* **Check macOS System Information:** Hold **`Option`**, click the **Apple menu**, and choose **System Information…**
  * Under **Hardware → Graphics/Displays**, check whether macOS detects the pen display at the hardware level even if it is blank or missing from *System Settings*.
  * Under **Hardware → Thunderbolt/USB4** and **USB**, check whether the Mac sees *anything* plugged into that port. If the tablet appears under USB (pen digitizer) but nothing appears under Graphics/Displays, the video path (cable, port, or adapter) is failing.
* **Test in Safe Mode:** Starting your Mac in Safe Mode helps rule out third-party display utilities, virtual display drivers, or login items interfering with external monitors.
* Apple's official guide: [Apple Support - If your external display isn't detected or appears blurry on Mac](https://support.apple.com/en-us/guide/mac-help/mchla25b377d/mac)

## Still not detected? Check the physical connection

If the OS and GPU tools above still cannot see the pen display, the issue is usually a cable, port, adapter, or hardware problem rather than an OS detection glitch:

* Work through the physical connection, HDMI, USB-C, adapter, and depowering checks in [TSG: Pen display shows NO SIGNAL message](tsg-no-signal.md).
* **Using a gaming or creator laptop?** Make sure it isn't in an Eco / integrated-GPU-only mode that disables dedicated-GPU video ports: see [Gaming and creator laptops: check GPU / "Eco Mode" settings](tsg-no-signal.md#gaming-and-creator-laptops-check-gpu-eco-mode-settings).
* **USB-C video suddenly stopped working on a laptop?** Try a full [laptop hard power reset (Embedded Controller / EC reset)](tsg-no-signal.md#hard-power-reset-your-laptop-embedded-controller-ec-reset) to unstick the USB-C controller.
* Test the pen display on another computer or HDMI source (like a game console) to confirm the tablet's display hardware works: [DIAG: Checking if a pen display shows an HDMI video signal from other devices](diag-hdmi-from-other-sources.md).
* **Comfortable with advanced OS troubleshooting?** For Windows display-cache registry resets, macOS WindowServer `.plist` resets, clean GPU driver removal with DDU, or Linux `drm`/`dmesg` checks, see [TSG: Advanced NO SIGNAL and display detection fixes](tsg-no-signal-advanced.md).

## If all else fails

Contact your tablet manufacturer's customer support team. See [Contacting customer support](tsg-no-signal.md#contacting-customer-support) for the details to include in your ticket.
