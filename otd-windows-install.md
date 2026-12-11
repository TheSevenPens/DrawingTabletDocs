# Install OpenTabletDriver on Windows

## Overview

This document is for creatives who want to use OpenTabletDriver on Windows and need features such as pressure sensitivity and tilt.

{% hint style="info" %}
If you do not know about OpenTabletDriver or why you might use it, read [OpenTabletDriver](./).

To uninstall it, see [Uninstall OpenTabletDriver on Windows](otd-windows-uninstall.md).
{% endhint %}

{% hint style="info" %}
What follows are the detailed steps I personally use to install OTD on Windows. This document **does not** replace the official OTD documentation: [https://opentabletdriver.net/Wiki](https://opentabletdriver.net/Wiki).
{% endhint %}

### Some expertise is required

Using OTD for artwork is an advanced setup. Try this only if you are confident in your technical skills or can get someone to help you.

### Get familiar with OpenTabletDriver

**Use the OTD Discord to get help**

* Join the OTD Discord server: [https://discord.gg/9bcMaPkVAR](https://discord.gg/9bcMaPkVAR)
* **DO** ask questions in the `#support-windows` channel.
* **DO NOT** ask for support via DMs.

**Your tablet manufacturer will not help with OTD**

<mark style="color:red;">**Your tablet manufacturer WILL NOT help or support you in any way when you are using OpenTabletDriver instead of their own drivers.**</mark>

**Know what OTD cannot do** - OTD does not do everything a manufacturer's driver does. See [Limitations of OpenTabletDriver](otd-limitations.md).

**Your drawing apps must use Windows Ink** - OTD on Windows only works with apps that use **Windows Ink**, not **WinTab**. See [Windows Ink versus WinTab](otd-windows-ink-vs-wintab.md).

### Supported tablets

* OTD supports 360+ tablets from different brands as of December 2026 (OTD `v0.6.8.1`).
* See the complete list of supported tablets at [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).
* In that list, your tablet may be marked as needing `Zadig WinUSB`. There are special requirements for that case. These instructions do **not** cover them.

### Version information

#### OTD version

* These instructions cover OTD version `v0.6.8.1`.
* Starting with `v0.6.8`, OTD requires the **.NET 10** Desktop Runtime. Earlier versions used .NET 8.

#### Windows versions

* These instructions are for Windows x64 systems only.
* OTD does not support 32-bit versions of Windows.
* OTD now publishes a Windows on ARM build (`win-arm64`), but these instructions do **not** cover it.

#### Supported versions of Windows

OTD `v0.6.8.1` needs the .NET 10 Desktop Runtime, so it can only be supported on versions of Windows that Microsoft supports for .NET 10.

* **Supported by Microsoft for .NET 10:** Windows 11 version 24H2 and later, plus some Enterprise, IoT, and LTSC editions of Windows 10 and of older Windows 11. See Microsoft's list: [.NET 10 supported operating systems](https://github.com/dotnet/core/blob/main/release-notes/10.0/supported-os.md).
* **Not on that list:** for example, Windows 10 Home and Pro, and Windows 11 Home and Pro older than version 24H2. OTD and .NET 10 may still install and run there, but that is not supported, and it may stop working.

### Two ways to set up OTD on Windows

For pressure and tilt to work on Windows, OTD needs a way to pass your pen's input to Windows. There are two ways to do this. Which one you use depends on your version of Windows.

| Setup | Use it if you have | What you install |
| --- | --- | --- |
| **Windows Pen Pointer** (recommended) | Windows 11, version 24H2 or later, with recent updates installed | Only the **Windows Pen Pointer** plugin, from inside OTD |
| **VMulti** (legacy) | Older versions of Windows that can still run OTD and the .NET 10 Desktop Runtime (see [Supported versions of Windows](#supported-versions-of-windows)) | The **VMulti** driver, plus the **Windows Ink** plugin from inside OTD |

**Windows Pen Pointer** is a newer OTD plugin. It uses a feature built into Windows 11 to send your pen's position, pressure, tilt, and rotation straight to Windows. You do not need to install the separate VMulti driver, which makes OTD easier to set up and to uninstall. It also sends the pen's position more precisely than a screen pixel, which keeps lines smooth.

**VMulti** is the older way. It adds a separate driver to Windows that acts like a pen. It still works, and it is the path to use if your Windows version cannot use Windows Pen Pointer.

Either way, you still need the **.NET 10 Desktop Runtime** (STEP 1.7), and a few tablet models also need **Zadig WinUSB** (see [Supported tablets](#supported-tablets)). Windows Pen Pointer only removes the need for VMulti.

{% hint style="info" %}
**Why "with recent updates"?** The precise-position feature that Windows Pen Pointer needs on Windows 11 was added by Microsoft in 2026, for Windows 11 version 24H2 and later. Microsoft first released it to software developers in July 2026. Microsoft has not said exactly which monthly Windows update brought it to users, so the simplest rule is: make sure Windows Update has nothing left to install.

**Confirmed working:** Windows 11 Pro, Version 26H2 (OS Build 26300.10075), with OTD `v0.6.8.1` and Windows Pen Pointer `v0.5.6`, and with VMulti not installed. This is the only combination tested for these docs. Other builds may work, but they have not been tested. If Windows Pen Pointer does not work for you, see [If Windows Pen Pointer does not work](#if-windows-pen-pointer-does-not-work).
{% endhint %}

{% hint style="info" %}
**Pressure:** Windows Pen Pointer reports pressure to Windows as a value from 0 to 1024. That is the range Windows uses for pen pressure in its pointer input (see Microsoft's [POINTER\_PEN\_INFO](https://learn.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-pointer_pen_info) documentation), so it is a range of values, not a count of the physical pressure steps your pen can sense. A larger "pressure levels" number in a tablet's specifications is not, by itself, a reason to choose the VMulti setup.
{% endhint %}

## PHASE 1: Preparation

### STEP 1.1: Verify that OTD supports your tablet

* Find your tablet at [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).
  * Some tablets are listed by name, and some are listed by model number.
  * To find your tablet's model number, see [Finding the model number of your drawing tablet](https://docs.sevenpens.com/drawtab/guides/general/finding-tablet-model-number).

{% hint style="warning" %}
If your tablet is marked as `Zadig WinUSB`, there are special installation requirements that are **not** covered in this document. Consult the OTD documentation for help.
{% endhint %}

### STEP 1.2: Uninstall existing tablet drivers

{% hint style="danger" %}
<mark style="color:red;">You</mark> <mark style="color:red;">**MUST**</mark> <mark style="color:red;">uninstall any existing tablet drivers on your computer. If you leave them installed, they will interfere with OTD.</mark>
{% endhint %}

* Follow [these instructions](https://docs.sevenpens.com/drawtab/guides/drivers/uninstalling-tablet-drivers) to uninstall tablet drivers.
* To ensure nothing remains, run the [Tablet Driver Cleanup tool](https://docs.sevenpens.com/drawtab/guides/drivers/tablet-driver-cleanup-tool).

### STEP 1.3: Create a folder for OTD

* Create a folder somewhere on your computer called `OpenTabletDriver`.
* I prefer to use `C:\OpenTabletDriver`.
* All instructions in this document use `C:\OpenTabletDriver`.

### STEP 1.4: Check your Windows version and choose your setup

* Press **Windows key + R**, type `winver`, then press **Enter**.
* A window called **About Windows** opens. Look at the line that starts with **Version**, for example `Version 24H2 (OS Build 26100.xxxx)`.
* Use this table to choose your setup:

| What **About Windows** shows | Your setup |
| --- | --- |
| Windows 11, Version **24H2**, **25H2**, **26H2**, or later | **Windows Pen Pointer**. First, open **Settings** > **Windows Update** and install all available updates. |
| Windows 11, Version **21H2**, **22H2**, or **23H2** | Best: update Windows to version 24H2 or later, then use **Windows Pen Pointer**. Otherwise: **VMulti** (legacy path), if your system can run OTD and the .NET 10 Desktop Runtime. |
| Windows 10 | **VMulti** (legacy path). Only if your system can run OTD and the .NET 10 Desktop Runtime. See [Supported versions of Windows](#supported-versions-of-windows). |

{% hint style="success" %}
**Windows Pen Pointer setup:** Skip STEP 1.5 and STEP 1.6. Go straight to STEP 1.7.
{% endhint %}

### STEP 1.5: Download the VMulti driver (VMulti setup only)

{% hint style="warning" %}
Do this step and the next one **only** if you chose the **VMulti** setup in STEP 1.4. If you use Windows Pen Pointer, skip to STEP 1.7.
{% endhint %}

* Download `Multi.Driver.zip` from this location:
  * [https://github.com/X9VoiD/vmulti-bin/releases/download/v1.0/VMulti.Driver.zip](https://github.com/X9VoiD/vmulti-bin/releases/download/v1.0/VMulti.Driver.zip)
* Place the zip file inside `C:\OpenTabletDriver`.
* Right-click the zip file, then select **Extract All**.
  * This creates a `C:\OpenTabletDriver\VMulti.Driver` folder.

### STEP 1.6: Install the VMulti driver (VMulti setup only)

{% hint style="danger" %}
<mark style="color:red;">The next step may restart your computer without warning. Close any applications before you install VMulti.</mark>
{% endhint %}

* Close all applications.
* In the `C:\OpenTabletDriver\VMulti.Driver` folder, right-click `install_hiddriver.bat`, then select **Run as Administrator**.

### STEP 1.7: Install the .NET 10 Desktop Runtime

{% hint style="warning" %}
OTD requires a specific version of the .NET Runtime to be installed on your computer. It will not work otherwise.

Starting with OTD `v0.6.8`, that version is **.NET 10**. If you installed the .NET 8 runtime for an older version of OTD, you must still install .NET 10. You can leave .NET 8 installed. It does no harm.
{% endhint %}

* Open [https://dotnet.microsoft.com/download/dotnet/10.0](https://dotnet.microsoft.com/download/dotnet/10.0).
  * The OTD site also links to it from [https://opentabletdriver.net/Framework](https://opentabletdriver.net/Framework).
* Find the section called **.NET Desktop Runtime 10.0.x**, where `x` is the latest update number.
  * Make sure it says **Desktop Runtime**. The plain **.NET Runtime** is not enough for the OTD app on Windows.
* In that section, next to **Windows**, under **Installers**, click **x64**.
  * A download will start for a file with a name like `windowsdesktop-runtime-10.0.16-win-x64.exe`.
* Once the `.exe` file downloads, run it to install the .NET Runtime.

### STEP 1.8: Download OpenTabletDriver

* Open a browser and go to:
  * [https://github.com/OpenTabletDriver/OpenTabletDriver/releases/latest](https://github.com/OpenTabletDriver/OpenTabletDriver/releases/latest)
* Scroll down to the **Assets** section.
* Look for a file with a name like `OpenTabletDriver-0.6.8.1_win-x64.zip`.
  * Do not pick the `win-arm64` file unless you have a Windows on ARM computer. These instructions do not cover that case.
* Download that zip file.
* Move the zip file into the `C:\OpenTabletDriver` folder.
* Right-click the zip file, then select **Extract All**.
  * This creates a folder with a name like `C:\OpenTabletDriver\OpenTabletDriver-0.6.8.1_win-x64`.

## PHASE 2: OTD basics and connecting to a tablet

### STEP 2.1: Launch the OpenTabletDriver app for the first time

{% hint style="warning" %}
Do **not** launch the OTD app with **Run as Administrator**. This will cause problems with OTD.
{% endhint %}

* In the `C:\OpenTabletDriver\OpenTabletDriver-n.n.n.n_win-x64` folder, launch `OpenTabletDriver.UX.Wpf.exe`.
  * This launches the OTD app. (Do not launch it as Administrator)
* If you see a message that ".NET 10 Desktop Runtime X64 is not installed," follow its instructions, or go back to STEP 1.7. Then relaunch `OpenTabletDriver.UX.Wpf.exe`.
  * This message should not appear because you installed the .NET Runtime in a previous step.
* The **OpenTabletDriver Guide** will automatically start.
* Click the X in the upper-right corner to close the guide.
* You can get back to this guide at any time in OTD by navigating to **Help** > **Show guide**.

### STEP 2.2: Understanding the OTD app on Windows

For you to use OTD on Windows, the OTD app MUST always be running.

Although it must always be running, you do not have to keep it visible on your screen. The next step shows you how to get it out of the way.

### STEP 2.3: Minimizing the OTD app

{% hint style="info" %}
This is an important thing to learn, because you will be doing it a lot.
{% endhint %}

* You can keep the OTD app running without leaving it visible on the desktop by minimizing it.
* Once it is minimized, you can find its icon in the system tray, at the right end of the taskbar.
* You may need to click the **^** arrow to show hidden tray icons.
* Click the OTD icon to open the OTD app again.

<div align="left"><figure><img src=".gitbook/assets/otd-windows-install-2.png" alt="" width="375"><figcaption><p>The OTD icon circled in the system tray, after clicking the arrow to show hidden icons</p></figcaption></figure></div>

### STEP 2.4: Detect your tablet with OTD

* When the OTD app starts, it will automatically try to detect your tablet.
* The tablet will appear in the window title and the application window's lower-left corner.
* If needed, you can force detection by clicking **Tablets** > **Detect tablet**.

### STEP 2.5: Checkpoint

At this point, moving the pen on the tablet should move the mouse pointer.

Do not worry about which monitor the mouse is on. We will cover that soon.

Pressure and tilt will not work right now. We will cover that soon.

## PHASE 3: Configuring OTD to work with your tablet

### STEP 3.1: Configure tablet-to-display mapping

* In the OTD app, go to the **Output** tab.
* In the **Display** area, right-click anywhere, then select **Set to Display** \<displayname>, where \<displayname> is the display you want to use with the tablet.

<div align="left"><figure><img src=".gitbook/assets/otd-windows-install-1.png" alt="" width="563"><figcaption><p>Right-clicking the Display area, with the Set to display submenu listing the available displays</p></figcaption></figure></div>

* In the **Tablet** area, right-click anywhere, then select **Lock Aspect Ratio**.
* At this point, moving the pen will move the pointer on exactly one display.
* There will also be no stroke distortion. For example, a circle on the tablet will produce a circle on the monitor without stretching.
* Click **Apply**, then click **Save**.

### STEP 3.2: Understanding Apply and Save

The instructions have already asked you to click **Apply** and **Save**. Here is what they do.

You will find both buttons in the bottom-right corner of the OTD window. They stay in the same place no matter which tab you are on.

**Apply**

* **Apply** activates the current settings shown in the user interface.
* Until you click **Apply**, changes made in the UI will not take effect.

**Save**

* **Save** stores the current settings, even if you have not clicked **Apply**.
* Those settings will load the next time you open OTD.
* You can test this by clicking **Save** without clicking **Apply**, then restarting the OTD app.

To keep things simple for now, I suggest that you always click **Apply** and then **Save** whenever you make a change in the OTD app.

{% hint style="danger" %}
**If you close OTD without clicking Save, you lose your changes.**
{% endhint %}

### STEP 3.3: Install the output plugin

* In the OTD app, navigate to **Plugins** > **Open Plugin Manager**.
* Install the plugin for the setup you chose in STEP 1.4:
  * **Windows Pen Pointer setup:** click the **Windows Pen Pointer** plugin, then click **Install**.
  * **VMulti setup:** click the **Windows Ink** plugin, then click **Install**.
* The plugin will appear at the top of the plugin list.
* Close the **Plugin Manager** window.

{% hint style="info" %}
Install only one of these two plugins. You do not need both.
{% endhint %}

### STEP 3.4: Configure the output mode

* At the bottom of the OTD app, change the **Mode** dropdown from **Absolute Mode** to:
  * **Windows Pen Pointer setup:** **Windows Pen Pointer**
  * **VMulti setup:** **Windows Ink Absolute Mode**
* Click **Apply**, then click **Save**.

{% hint style="info" %}
**Note:** You will only see these modes in the dropdown after you install the matching plugin in STEP 3.3.
{% endhint %}

### STEP 3.5: Configure the pen

Navigate to the **Pen Settings** tab.

By default, the pen will be configured as shown below.

<figure><img src=".gitbook/assets/otd-windows-install-3.png" alt=""><figcaption><p>The default Pen Settings, with tip, eraser, and buttons all set to Adaptive Binding</p></figcaption></figure>

Notice that the tip settings, eraser settings, and buttons use `Adaptive Binding`. For now, leave these unchanged.

Click **Apply**, then click **Save**.

**Note:** Assigning pen buttons to mouse actions, such as left-click, right-click, or middle-click, may cause problems. So I do not recommend it.

To change what the pen buttons do, see [Customize pen buttons with OpenTabletDriver](otd-pen-buttons.md).

### STEP 3.6: Configure your drawing application to use Windows Ink

* The specific instructions vary by app.
* See [Configure Windows Ink for apps](https://docs.sevenpens.com/drawtab/guides/platforms/windows/winink/winink-config-apps).

If pressure does not work in a particular app, check that app's own tablet or pressure settings first. Also check if the same problem exists in another app. This will help troubleshoot the problem.

Both setups send the pen to apps through **Windows Ink**, so this step is the same for both.

### STEP 3.7: Checkpoint

At this point, you should be able to draw effectively with OTD. Pressure and tilt should work.

I suggest that you install Krita and configure it to use Windows Ink.

Try some basic drawing and see if everything is working.

{% hint style="info" %}
**Windows Pen Pointer setup: the pointer looks different.** When you use the pen, the normal mouse arrow is replaced by a small, fuzzy diamond. This is the **Windows Ink hover cursor**, Windows' standard pointer for pens. It is normal and does not affect drawing. You do not need to change anything. If you prefer the normal mouse arrow, [Windows Ink hover cursor](#windows-ink-hover-cursor) in PHASE 4 explains a change you can try.
{% endhint %}

### If Windows Pen Pointer does not work

If you chose the Windows Pen Pointer setup and the pen does not move, or pressure does not work:

* **Check your Windows version again** with `winver` (see STEP 1.4). Windows Pen Pointer needs Windows 11 version 24H2 or later. The only tested configuration for these docs is Version 26H2 (OS Build 26300.10075).
* **Install all Windows updates.** Open **Settings** > **Windows Update**, install everything available, and restart. Windows Pen Pointer needs a Windows feature that Microsoft added in 2026, so a PC that has not been updated in a while may not have it yet.
* **Look for an error in OTD.** Open the **Console** tab in OTD and look for red error messages that mention `WinPenPointer` or `CreateSyntheticPointerDevice2`. An error that mentions `CreateSyntheticPointerDevice2` most likely means your copy of Windows does not have the feature yet. Update Windows, or switch to the VMulti setup.
* **Check that the Mode is set to Windows Pen Pointer** (STEP 3.4), and that you clicked **Apply**.

If none of that helps, use the **VMulti** setup instead: in OTD, open the **Plugin Manager** and uninstall **Windows Pen Pointer**, then follow STEP 1.5 and STEP 1.6, and choose the VMulti options in STEP 3.3 and STEP 3.4.

## PHASE 4: Optional customization

**Pressure curves** - By default, OTD does not use a pressure curve to modify how the pressure data is interpreted. However, you can edit the pressure curve by following these instructions: [Pressure curves in OpenTabletDriver](pressure-curves-in-otd.md)

**Smoothing** - [Smoothing with OpenTabletDriver](otd-smoothing.md)

**Tablet buttons** - [Configure tablet buttons with OpenTabletDriver](otd-tablet-buttons.md)

**Pen buttons** - [Customize pen buttons with OpenTabletDriver](otd-pen-buttons.md)

**Start OpenTabletDriver when Windows starts** - See [Start OpenTabletDriver automatically](otd-start-automatically.md).

**Pen hover height** - OTD does not limit how high above the tablet your pen is detected. To set a limit, see [Pen hover height with OpenTabletDriver](otd-hover-height.md).

### Display toggle

OTD does not have a built-in display toggle. To switch between monitors, use presets. Save one preset for each monitor, each mapping the tablet to a different monitor. Then switch between them:

* **In the OTD app**: load a different preset by hand.
* **With a pen or tablet button**: starting with OTD `v0.6.6`, you can set a button to load a saved preset (**Preset Binding**). See [OpenTabletDriver updates](otd-updates.md).
* **With a keyboard shortcut**: OTD does not have its own global keyboard shortcuts. A separate tool such as AutoHotKey can be used for this.

A plugin called **Monitor Toggle** has offered display switching in the past, but as of OTD `v0.6.8.1` it is not listed in the OTD Plugin Manager. See [https://opentabletdriver.net/Plugins](https://opentabletdriver.net/Plugins).

### Windows Ink hover cursor

This only applies to the **Windows Pen Pointer** setup.

When you use the pen, Windows shows the **Windows Ink hover cursor**, a small, fuzzy diamond, instead of the normal mouse arrow. This is Windows' standard pointer for pens. It is harmless, and I recommend leaving it as it is.

If you would rather see the normal mouse arrow, you can try changing two Windows settings. The result depends on your configuration. Record your current settings first, so that you can put them back exactly. See [The Windows Ink hover cursor with OpenTabletDriver](otd-windows-ink-hover-cursor.md).

## Related topics

* [Uninstall OpenTabletDriver on Windows](otd-windows-uninstall.md) - There is no uninstaller. You remove OTD by hand.
* [Start OpenTabletDriver automatically](otd-start-automatically.md)
* [OpenTabletDriver application data directory](otd-app-data-directory.md)
* [Limitations of OpenTabletDriver](otd-limitations.md)
