# Install OpenTabletDriver on Windows

## Overview

This document is for creatives who want to use OpenTabletDriver (OTD) on Windows and need features such as pressure sensitivity and tilt.

## Consider using OpenTabletArtist

OpenTabletDriver (OTD) can be challenging to install and configure, especially on Windows. If you want the simplest possible experience, consider using OpenTabletArtist (OTA). OTA Is not a driver, but a user experience that talks to OTD and just makes it much simpler to use.

More here: [OpenTabletArtist](https://docs.sevenpens.com/opentabletartist)

### Some expertise is required

Using OTD for artwork is an advanced setup. Try this only if you are confident in your technical skills or can get someone to help you.

### Get familiar with OpenTabletDriver

#### What OTD is

If you do not know about OTD or why you might use it, read [OpenTabletDriver](./).

#### What OTD cannot do

OTD does not do everything a manufacturer's driver does. See [Limitations of OpenTabletDriver](limitations.md).

#### Your drawing apps must use Windows Ink

OTD on Windows only works with apps that use Windows Ink, not WinTab. See [Windows Ink versus WinTab](windows-ink-vs-wintab.md).

#### Where to get help

Use the OTD Discord server: [https://discord.gg/9bcMaPkVAR](https://discord.gg/9bcMaPkVAR)

* **Do** ask questions in the `#support-windows` channel.
* **Do not** ask for support via DMs.

Your tablet manufacturer **will not** help you with OTD.

### Version information

#### OTD version

* These instructions cover OTD version `v0.6.8.1`.
* Starting with `v0.6.8`, OTD requires the **.NET 10** Desktop Runtime. Earlier versions used .NET 8.

#### Windows versions

* These instructions are for Windows x64 systems only.
* OTD does not support 32-bit versions of Windows.
* OTD now publishes a Windows on ARM build (`win-arm64`), but these instructions do **not** cover it.

#### Supported versions of Windows

These instructions work on Windows 10 and Windows 11. The setup is the same on both.

### The setup these instructions use

Everyone follows the same steps, whatever their version of Windows:

* Install a driver called **VMulti**.
* Install **both** of these OTD plugins: **Windows Ink** and **Windows Pen Pointer**.
* Set each tablet to use **Windows Ink** (the output mode called **Windows Ink Absolute Mode**). This is the recommended setting.

**Windows Pen Pointer** is a newer output mode. It does not need VMulti, and it needs Windows 11 version 24H2 or later. It works well in many apps, but some apps have problems with it. That is why these instructions use Windows Ink as the default, and keep Windows Pen Pointer as something you can try. Because both plugins are installed, you can switch between the two at any time. See [PHASE 4: Try Windows Pen Pointer](windows-install.md#phase-4-try-windows-pen-pointer-optional).

## PHASE 1: Preparation

### STEP 1.1: Verify that OTD supports your tablet

OTD supports 360+ tablets from different brands as of December 2026 (OTD `v0.6.8.1`).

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

### STEP 1.4: Check your Windows version

You do not need this to install OTD. You need it later, to know whether you can try Windows Pen Pointer, which needs Windows 11 version 24H2 or later.

* Press **Windows key + R**, type `winver`, then press **Enter**.
* A window called **About Windows** opens.
* Find your version of Windows, for example **Windows 11**.
* Look at the line that starts with **Version**, for example `Version 24H2 (OS Build 26100.xxxx)`.

### STEP 1.5: Install VMulti

Install VMulti, whatever your version of Windows. The Windows Ink output mode needs it. Follow the instructions here: [VMulti](vmulti.md).

### STEP 1.6: Install the .NET 10 Desktop Runtime

* Right-click the **Start** button, then select **Terminal**. On Windows 10, select **Windows PowerShell**.
* Copy this command, paste it into the window, then press **Enter**:

```powershell
winget install --id Microsoft.DotNet.DesktopRuntime.10 -e --source winget
```

* If Windows asks for permission to make changes, click **Yes**.
* Wait for the message that says the installation was successful, then close the window.

#### If the winget command does not work

Download and install the runtime yourself:

* Open [https://dotnet.microsoft.com/download/dotnet/10.0](https://dotnet.microsoft.com/download/dotnet/10.0).
  * The OTD site also links to it from [https://opentabletdriver.net/Framework](https://opentabletdriver.net/Framework).
* There are several things listed on this page:
  * .**NET Runtime** -> you don't need this and downloading it will not help
  * **SDK** -> you don't need this and downloading it will not help
  * **.NET Desktop Runtime** -> this is what you need
* Find the section called **.NET Desktop Runtime 10.0.x**, where `x` is the latest update number.
  * Make sure it says **Desktop Runtime**.
* In that section, next to **Windows**, under **Installers**, click **x64**.
  * A download will start for a file with a name like `windowsdesktop-runtime-10.0.16-win-x64.exe`.
* Once the `.exe` file downloads, run it to install the .NET Runtime.

### STEP 1.7: Download OpenTabletDriver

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
* If you see a message that ".NET 10 Desktop Runtime X64 is not installed," follow its instructions, or go back to STEP 1.6. Then relaunch `OpenTabletDriver.UX.Wpf.exe`.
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

At this point, the checked items should work. The unchecked items will not work yet. We will cover them soon.

* [x] OTD detects your tablet
* [x] Moving the pen on the tablet moves the mouse pointer
* [ ] The mouse pointer is on the correct monitor
* [ ] Pressure
* [ ] Tilt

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

### STEP 3.3: Install both plugins and set the output mode to Windows Ink

You should have already installed VMulti in STEP 1.5.

1. In the OTD app, navigate to **Plugins** > **Open Plugin Manager**.
2. Click the **Windows Ink** plugin, then click **Install**.
3. Click the **Windows Pen Pointer** plugin, then click **Install**.
4. Close the **Plugin Manager** window.
5. At the bottom of the OTD app, change the **Mode** dropdown from **Absolute Mode** to **Windows Ink Absolute Mode**.
6. Click **Apply**, then click **Save**.

Installing Windows Pen Pointer now does not change anything yet. It lets you try it later without going back to the Plugin Manager. See [PHASE 4](windows-install.md#phase-4-try-windows-pen-pointer-optional).

{% hint style="danger" %}
**Did you click Apply, and then Save?** If not, do it now. Your pen pressure will not work without **Apply**, and you will lose your changes without **Save**.
{% endhint %}

### STEP 3.4: Configure the pen

Navigate to the **Pen Settings** tab and take a look. By default, the pen will be configured as shown below. Notice that the tip settings, eraser settings, and buttons use `Adaptive Binding`. For now, leave these unchanged.

<figure><img src=".gitbook/assets/otd-windows-install-3.png" alt=""><figcaption><p>The default Pen Settings, with tip, eraser, and buttons all set to Adaptive Binding</p></figcaption></figure>

Click **Apply**, then click **Save**.

To change what the pen buttons do, see [Customize pen buttons](pen-buttons.md).

### STEP 3.5: Configure your drawing application to use Windows Ink

* The specific instructions vary by app.
* See [Configure Windows Ink for apps](https://docs.sevenpens.com/drawtab/guides/platforms/windows/winink/winink-config-apps).

If pressure does not work in a particular app, check that app's own tablet or pressure settings first. Also check if the same problem exists in another app. This will help troubleshoot the problem.

This step is the same for all versions of Windows.

### STEP 3.6: Checkpoint

To test, I suggest that you install Krita and configure it to use Windows Ink. Then try some basic drawing.

At this point, everything should work:

* [x] OTD detects your tablet
* [x] Moving the pen on the tablet moves the mouse pointer
* [x] The mouse pointer is on the correct monitor
* [x] Pressure
* [x] Tilt

## PHASE 4: Try Windows Pen Pointer (optional)

**Windows Pen Pointer** is a new output mode for OTD. It sends your pen's position, pressure, tilt, and rotation to Windows using a feature built into Windows itself, instead of going through VMulti. Many apps work well with it. But some apps have problems with it, so these instructions keep **Windows Ink** as the default. Try Windows Pen Pointer, and keep using it only if all of your apps work well with it.

{% hint style="info" %}
Windows Pen Pointer needs **Windows 11 version 24H2 or later**, with all Windows updates installed. You checked your version in STEP 1.4. If you have an older version of Windows, skip this phase and keep using Windows Ink.
{% endhint %}

### STEP 4.1: Switch to Windows Pen Pointer

You installed the Windows Pen Pointer plugin in STEP 3.3.

1. At the bottom of the OTD app, change the **Mode** dropdown from **Windows Ink Absolute Mode** to **Windows Pen Pointer**.
2. Click **Apply**, then click **Save**.

### STEP 4.2: Your pointer will look different when you use the pen

With Windows Pen Pointer, you will see the **Windows Ink hover cursor**, a small diamond, when you use the pen. This is normal.

When you use your mouse, you will still see the normal mouse pointer.

<figure><img src=".gitbook/assets/windows-ink-hover-cursor.png" alt="The normal mouse pointer, a white arrow, next to the Windows Ink hover cursor, a small diamond" width="563"><figcaption><p>The normal mouse pointer (left) and the pointer you see when you use the pen (right), both enlarged</p></figcaption></figure>

If you do not like it, see [how to switch back to the normal mouse pointer](windows-ink-hover-cursor.md#switch-back-to-the-normal-mouse-pointer).

### STEP 4.3: Test your apps

Draw in each app you use, not just one. Check pressure, tilt, and that the pen goes where you expect. A problem may show up in one app and not in others.

* If the pen does not move at all, or pressure does not work in any app, see [Troubleshoot Windows Pen Pointer](windows-pen-pointer-troubleshooting.md).
* If an app misbehaves with Windows Pen Pointer but worked with Windows Ink, switch back (STEP 4.4).

### STEP 4.4: Switch back to Windows Ink

1. At the bottom of the OTD app, change the **Mode** dropdown back to **Windows Ink Absolute Mode**.
2. Click **Apply**, then click **Save**.

You do not need to uninstall either plugin. Keep both installed, so you can switch whenever you like.

## PHASE 5: Optional customization

* **Pressure curves** - By default, OTD does not use a pressure curve to modify how the pressure data is interpreted. However, you can edit the pressure curve by following these instructions: [Customize pressure curves](pressure-curves.md)
* **Smoothing** - [Customize smoothing](smoothing.md)
* **Tablet buttons** - [Customize tablet buttons](tablet-buttons.md)
* **Pen buttons** - [Customize pen buttons](pen-buttons.md)
* **To start OpenTabletDriver when Windows starts** - See [Start OpenTabletDriver automatically](auto-start.md).
* **Pen hover height** - OTD does not limit how high above the tablet your pen is detected. Some people prefer a lower hover height. To set a limit, see [Customize pen hover height](hover-height.md).

### Display toggle

OTD does not have a built-in display toggle. To switch between monitors, use presets. Save one preset for each monitor, each mapping the tablet to a different monitor. Then switch between them:

* **In the OTD app**: load a different preset by hand.
* **With a pen or tablet button**: starting with OTD `v0.6.6`, you can set a button to load a saved preset (**Preset Binding**). See [OpenTabletDriver updates](updates.md).
* **With a keyboard shortcut**: OTD does not have its own global keyboard shortcuts. A separate tool such as AutoHotKey can be used for this.

A plugin called **Monitor Toggle** has offered display switching in the past, but as of OTD `v0.6.8.1` it is not listed in the OTD Plugin Manager. See [https://opentabletdriver.net/Plugins](https://opentabletdriver.net/Plugins).

## Related topics

* [Uninstall OpenTabletDriver on Windows](windows-uninstall.md) - There is no uninstaller. You remove OTD by hand.
* [Start OpenTabletDriver automatically](auto-start.md)
* [OpenTabletDriver application data directory](app-data-directory.md)
* [Limitations of OpenTabletDriver](limitations.md)
* [Technical notes for OpenTabletDriver on Windows](windows-tech-notes.md)
