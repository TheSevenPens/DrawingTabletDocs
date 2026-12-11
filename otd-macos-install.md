# Install OpenTabletDriver on macOS

## Overview

This document is for creatives who want to use OpenTabletDriver (OTD) on macOS and need features such as pressure sensitivity and tilt.

{% hint style="info" %}
If you do not know about OpenTabletDriver or why you might use it, read [OpenTabletDriver](./).

To uninstall it, see [Uninstall OpenTabletDriver on macOS](otd-macos-uninstall.md).

For Windows instructions, see [Install OpenTabletDriver on Windows](otd-windows-install.md).
{% endhint %}

{% hint style="info" %}
What follows is a detailed walkthrough for users unfamiliar with OTD. This document **does not** replace the official OTD documentation: [https://opentabletdriver.net/Wiki/Install/MacOS](https://opentabletdriver.net/Wiki/Install/MacOS).
{% endhint %}

{% hint style="warning" %}
**This document is IN PROGRESS and going through some significant edits. You might encounter incomplete sections.**
{% endhint %}

### Some expertise is required

Using OTD for artwork is an advanced setup. Try this only if you are confident in your technical skills or can get someone to help you.

### Get familiar with OpenTabletDriver

**Use the OTD Discord to get help**

* Join the OTD Discord server: [https://discord.gg/9bcMaPkVAR](https://discord.gg/9bcMaPkVAR)
* **DO** ask questions in the `#support-macos` channel.
* **DO NOT** ask for support via DMs.

**Your tablet manufacturer will not help with OTD**

<mark style="color:red;">**Your tablet manufacturer WILL NOT help or support you in any way when you are using OpenTabletDriver instead of their own drivers.**</mark>

**Know what OTD cannot do** - OTD does not do everything a manufacturer's driver does. See [Limitations of OpenTabletDriver](otd-limitations.md).

### Supported tablets

* OTD supports 360+ tablets from different brands as of December 2026 (OTD `v0.6.8.1`).
* See the complete list of supported tablets at [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).
* Some notes in that list apply only to Windows, such as needing `Zadig WinUSB`. You can ignore those on a Mac.

### Version information

#### OTD version

* These instructions cover OTD version `v0.6.8.1`.
* Use OTD version `v0.6.5` or later. Earlier versions do not support pressure or tilt on macOS.
* Use OTD version `v0.6.8` or later if you have an Apple Silicon Mac. It is the first version with a native Apple Silicon build.

#### macOS versions

* These instructions apply to macOS Tahoe (26) and macOS 27. The install and permission steps were checked on macOS 27.0.1 with the Apple Silicon build. Most of the screenshots are from Tahoe.
* In macOS 27, the **Accessibility** panel in **Privacy & Security** is called **Device Control and Data Access**.
* Earlier versions, such as Sequoia, should require similar steps.

#### CPU architecture

Starting with `v0.6.8`, OTD ships two macOS builds. Download the one that matches your Mac.

* On an **Apple Silicon** Mac (M1 and later), use the `osx-arm64` build. It runs natively. You no longer need Rosetta 2.
* On an **Intel** Mac, use the `osx-x64` build.

To check which kind of Mac you have, click the **Apple menu → About This Mac**. If the **Chip** line says **Apple M1**, **M2**, or later, you have Apple Silicon. If it shows a **Processor** line with **Intel**, you have an Intel Mac.

### Prerequisites

There are none. The macOS download is self-contained.

{% hint style="info" %}
Differences from installing OTD on Windows:

* For macOS, you do **not** need to install the .NET Runtime. The macOS build bundles it (.NET 10 as of OTD `v0.6.8`). This is why the macOS download is much larger than the Windows one.
* For macOS, there is no VMulti driver to install, and no Windows Pen Pointer or Windows Ink plugin. On macOS, pressure and tilt work through the driver itself once OTD is running.
{% endhint %}

## PHASE 1: Preparation

### STEP 1.1: Verify that OTD supports your tablet

* Find your tablet at [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).
  * Some tablets are listed by name, and some are listed by model number.
  * To find your tablet's model number, see [Finding the model number of your drawing tablet](https://docs.sevenpens.com/drawtab/guides/general/finding-tablet-model-number).

### STEP 1.2: Uninstall existing tablet drivers

{% hint style="danger" %}
**You MUST uninstall any existing tablet drivers on your Mac. If you leave them installed, they will interfere with OTD.**
{% endhint %}

* If you have a Wacom, Huion, XP-Pen, or other tablet driver, uninstall it now. See the macOS section of [these instructions](https://docs.sevenpens.com/drawtab/guides/drivers/uninstalling-tablet-drivers).
* After uninstalling it, restart your Mac.

### STEP 1.3: Download OpenTabletDriver

* Click the link for your kind of Mac:
  * **Apple Silicon:** [OpenTabletDriver 0.6.8.1 for macOS (Apple Silicon)](https://github.com/OpenTabletDriver/OpenTabletDriver/releases/download/v0.6.8.1/OpenTabletDriver-0.6.8.1_osx-arm64.tar.gz)
  * **Intel:** [OpenTabletDriver 0.6.8.1 for macOS (Intel)](https://github.com/OpenTabletDriver/OpenTabletDriver/releases/download/v0.6.8.1/OpenTabletDriver-0.6.8.1_osx-x64.tar.gz)
* This downloads a file called `OpenTabletDriver-0.6.8.1_osx-arm64.tar.gz` or `OpenTabletDriver-0.6.8.1_osx-x64.tar.gz` to your Downloads folder.
* Double-click on the tar.gz file that was downloaded.
* When extraction finishes, your **Downloads** folder will contain the extracted file called `OpenTabletDriver`.
* If an older version of OTD is running, quit it.
* Drag `OpenTabletDriver` into **Applications**. If macOS asks about an existing copy, choose **Replace**.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-1.png" alt="" width="563"><figcaption><p>Extracted file sitting next to the tar.gz file</p></figcaption></figure></div>

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-2.png" alt="" width="375"><figcaption><p>Drag the OpenTabletDriver file on the right into the Applications folder on the left</p></figcaption></figure></div>

## PHASE 2: First launch and permissions

### STEP 2.1: Launch OTD and get past Gatekeeper

* Run the OpenTabletDriver app.
* You will see a warning about verifying OTD.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-3.png" alt="" width="260"><figcaption></figcaption></figure></div>

{% hint style="info" %}
This warning is normal. macOS is protecting your device. You will still be able to install OTD.
{% endhint %}

* Click **Done**. Do **not** click **Move to Trash**, even though that button may be highlighted.
* To dismiss the “Apple is not able to verify that it is free from malware” warning, go to **System Settings → Privacy & Security**. Scroll all the way down to the **Security** section, then click **Open Anyway**.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-4.png" alt="" width="375"><figcaption></figcaption></figure></div>

* After you click **Open Anyway**, macOS asks you to confirm.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-5.png" alt="" width="260"><figcaption></figcaption></figure></div>

* Click **Open Anyway**.
* macOS then prompts you for your password.

### STEP 2.2: Grant the Input Monitoring permission

OTD needs **Input Monitoring** to receive input from your tablet.

* OTD explains that it needs the **Input Monitoring** permission. You must grant this for OTD to work correctly.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-6.png" alt="" width="375"><figcaption></figcaption></figure></div>

* Click **Open Input Monitoring Preference**.
* The **Input Monitoring** panel of **System Settings** opens. Make sure **OpenTabletDriver** is listed and its toggle is turned on.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-7.png" alt="" width="375"><figcaption></figcaption></figure></div>

* macOS also shows a **Keystroke Receiving** prompt. Click **Open System Settings**. It leads to the same **Input Monitoring** panel.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-8.png" alt="" width="375"><figcaption></figcaption></figure></div>

* Once the toggle is on, go back to the OTD message and click **Next**. Do not click **Cancel**, because that quits OTD.
* If macOS asks you to quit and reopen OTD, do that.

### STEP 2.3: Grant the Accessibility permission

OTD needs **Accessibility** to move the pointer and send pen input to your apps. This is a different job from Input Monitoring, which is why macOS asks for both.

* OTD shows another message, this time about **Accessibility**. It works the same way as the one for Input Monitoring.

{% hint style="warning" %}
**Accessibility** is a second permission, separate from **Input Monitoring**. You must grant both. If you grant only Input Monitoring, OTD will not work correctly.
{% endhint %}

* When the **Accessibility Access** prompt appears, click **Open System Settings**.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-9.png" alt="" width="375"><figcaption></figcaption></figure></div>

* In the **Accessibility** panel, turn on the toggle for **OpenTabletDriver**. You may also see a separate **OpenTabletDriver.UX.MacOS** entry, as shown below.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-10.png" alt="" width="375"><figcaption></figcaption></figure></div>

{% hint style="info" %}
**macOS 27:** this panel is called **Device Control and Data Access**. The **Accessibility** item in the System Settings sidebar is something else. The panel you need is under **Privacy & Security**.
{% endhint %}

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-18.png" alt="" width="375"><figcaption><p>The same panel in macOS 27</p></figcaption></figure></div>

* Go back to the OTD message and click **Next**. OTD then restarts itself.

#### If a permission looks granted but OTD still does not work

macOS sometimes keeps a stale permission, so the toggle appears to be on while the permission is not actually in effect. This is most likely after you replace or upgrade the app.

To fix it, for either permission:

* In the **Input Monitoring** or **Accessibility** panel, select the **OpenTabletDriver** entry.
* Click the **-** button to remove it.
* Click the **+** button, then select **OpenTabletDriver** in **Applications** to add it back.
* Make sure its toggle is on, then quit OTD and open it again.

If you upgraded from an older version of OTD, expect to do this for both permissions.

### STEP 2.4: Understanding the OTD app on macOS

For you to use OTD on macOS, the OpenTabletDriver app MUST always be running. The app starts a background program, called the daemon, that talks to your tablet.

Although it must always be running, you do not have to keep it visible on your screen. You can close or minimize the window, and OTD keeps running.

* To get the window back, click the OTD icon in the **menu bar** at the top of the screen, then select **Show OpenTabletDriver**. You can also open OTD again from **Applications**.
* If you minimize the window, the OTD icon disappears from the Dock. This is normal.

{% hint style="danger" %}
**Quitting OpenTabletDriver stops your tablet from working. Closing or minimizing the window is fine.**
{% endhint %}

### STEP 2.5: Detect your tablet with OTD

Launch OTD from **Applications**.

The first time OTD starts, the **OpenTabletDriver Guide** may open. Close it. Until you do, the main OTD window only says **Connecting to OpenTabletDriver Daemon...**. To see the guide again, go to **Help** > **Show guide**.

OTD tries to detect your tablet automatically. If needed, you can force detection by clicking **Tablets** > **Detect tablet**.

If no tablet is connected, you see the following:

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-11.png" alt="" width="375"><figcaption></figcaption></figure></div>

When you connect a tablet, the UI changes:

{% hint style="info" %}
The top blue rectangle in the example picture below covers TWO monitors: one above the other, and slightly offset.
{% endhint %}

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-12.png" alt="" width="375"><figcaption></figcaption></figure></div>

You see:

* At the bottom left, the output mode set to **Absolute Mode**.
* Below that, the identified tablet. This example shows a Wacom PTH-660, or Wacom Intuos Pro 2017 Medium.
* In the **Display** area, a blue rectangle that covers all your monitors. If you have one monitor, it covers just that one.
* In the **Tablet** area, a blue rectangle that covers the tablet's whole active area.

The tabs at the top depend on your tablet. For example, the **Wheel 1 Bindings** tab is shown here because this tablet has a touch ring.

### STEP 2.6: Checkpoint

At this point, the checked items should work. The unchecked items may not work yet. We will cover them soon.

* [x] OTD detects your tablet
* [x] Moving the pen on the tablet moves the mouse pointer
* [x] Pressure
* [x] Tilt
* [ ] The mouse pointer is on the correct monitor
* [ ] A circle you draw looks like a circle, not a stretched oval

If the pointer does not move:

* **Check the tablet name.** If it is not shown at the bottom left of the OTD window, reconnect the tablet, then click **Tablets** > **Detect tablet**.
* **Check both permissions.** See [If a permission looks granted but OTD still does not work](#if-a-permission-looks-granted-but-otd-still-does-not-work).
* **Check for another tablet driver.** Make sure your manufacturer's driver is uninstalled (STEP 1.2).
* **Look for an error.** Open the **Console** tab in OTD and look for red error messages.

## PHASE 3: Configuring OTD to work with your tablet

### STEP 3.1: Configure tablet-to-display mapping

In the OTD app, go to the **Output** tab. In the **Display** area, right-click anywhere, then select **Set to display** and choose the display you want to use with the tablet.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-13.png" alt="" width="375"><figcaption></figcaption></figure></div>

The display now looks like this:

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-14.png" alt="" width="375"><figcaption></figcaption></figure></div>

In the **Tablet** area, right-click anywhere, then select **Lock aspect ratio**.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-15.png" alt="" width="375"><figcaption></figcaption></figure></div>

The blue rectangle in the **Tablet** area changes shape to match your display. The white strips are parts of the tablet that are no longer used:

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-16.png" alt="" width="375"><figcaption></figcaption></figure></div>

This setting prevents stroke distortion.

Click **Apply**, then click **Save**.

### STEP 3.2: Understanding Apply and Save

The previous step asked you to click **Apply** and **Save**. Here is what they do.

You will find both buttons in the bottom-right corner of the OTD window. They stay in the same place no matter which tab you are on.

**Apply**

* **Apply** activates the settings currently shown in the user interface.
* Until you click **Apply**, changes you make in the UI do not take effect.

**Save**

* **Save** stores the current settings, even if you have not clicked **Apply**.
* Those settings load the next time you open OTD.
* You can test this by clicking **Save** without clicking **Apply**, then restarting the OTD app.

To keep things simple for now, always click **Apply** and then **Save** whenever you change something in the OTD app.

{% hint style="danger" %}
**If you close OTD without clicking Save, you lose your changes.**
{% endhint %}

### STEP 3.3: Configure the pen

Navigate to the **Pen Settings** tab.

By default, the pen will be configured as shown below. Notice that the tip settings, eraser settings, and buttons use `Adaptive Binding`. For now, leave these unchanged.

<div align="left"><figure><img src=".gitbook/assets/otd-macos-install-17.png" alt="" width="563"><figcaption></figcaption></figure></div>

Click **Apply**, then click **Save**.

{% hint style="info" %}
**Note:** Assigning pen buttons to mouse actions, such as left-click, right-click, or middle-click, may cause unstable input.
{% endhint %}

To change what the pen buttons do, for example to assign a keyboard shortcut, see [Customize pen buttons with OpenTabletDriver](otd-pen-buttons.md).

### STEP 3.4: Configure your drawing application

Once OTD is running and your tablet is detected, pressure and tilt are available to any app that supports a pressure-sensitive tablet. Your macOS apps do not require any additional configuration.

If pressure does not work in a particular app, check that app's own tablet or pressure settings first. Also check if the same problem exists in another app. This will help troubleshoot the problem.

### STEP 3.5: Checkpoint

To test, try some basic drawing. If you do not have a drawing app yet, I suggest that you install Krita.

At this point, everything should work:

* [x] OTD detects your tablet
* [x] Moving the pen on the tablet moves the mouse pointer
* [x] Pressure
* [x] Tilt
* [x] The mouse pointer is on the correct monitor
* [x] A circle you draw looks like a circle, not a stretched oval

## PHASE 4: Optional customization

**Pressure curves** - By default, OTD does not use a pressure curve to modify how the pressure data is interpreted. However, you can edit the pressure curve by following these instructions: [Customize pressure curves with OpenTabletDriver](pressure-curves-in-otd.md)

**Smoothing** - [Customize smoothing with OpenTabletDriver](otd-smoothing.md)

**Tablet buttons** - [Customize tablet buttons with OpenTabletDriver](otd-tablet-buttons.md)

**Pen buttons** - [Customize pen buttons with OpenTabletDriver](otd-pen-buttons.md)

**Start OpenTabletDriver when you log in** - See [Start OpenTabletDriver automatically](otd-start-automatically.md)

**Pen hover height** - OTD does not limit how high above the tablet your pen is detected. To set a limit, see [Customize pen hover height with OpenTabletDriver](otd-hover-height.md).

### Display toggle

OTD does not have a built-in display toggle. To switch between monitors, use presets. Map the tablet to one monitor, click **Apply**, then save a preset with **File** > **Save as preset**. Do the same for each of your other monitors. Then switch between them:

* **From the menu bar**: click the OTD icon in the macOS menu bar, then select a preset. You do not need to open the OTD window.
* **In the OTD app**: go to **File** > **Presets** and select a preset.
* **With a pen or tablet button**: starting with OTD `v0.6.6`, you can set a button to load a saved preset (**Preset Binding**). See [OpenTabletDriver updates](otd-updates.md).

## Related topics

* [Uninstall OpenTabletDriver on macOS](otd-macos-uninstall.md) - There is no uninstaller. You remove OTD by hand.
* [OpenTabletDriver](./)
* [Limitations of OpenTabletDriver](otd-limitations.md)
* [Install OpenTabletDriver on Windows](otd-windows-install.md)
* [Start OpenTabletDriver automatically](otd-start-automatically.md)
* [OpenTabletDriver application data directory](otd-app-data-directory.md)
* [Customize pressure curves with OpenTabletDriver](pressure-curves-in-otd.md)
* [Customize smoothing with OpenTabletDriver](otd-smoothing.md)
* [Customize tablet buttons with OpenTabletDriver](otd-tablet-buttons.md)
* [Customize pen buttons with OpenTabletDriver](otd-pen-buttons.md)
