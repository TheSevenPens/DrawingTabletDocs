# OpenTabletDriver updates

## Overview

OpenTabletDriver (OTD) gets new versions a few times a year. This page explains, in plain words, the biggest changes from the last two years, so you can tell what is different if you have not kept up.

{% hint style="info" %}
This page covers the important changes, not every change. For the complete technical list for each version, see the official release notes: [https://github.com/OpenTabletDriver/OpenTabletDriver/releases](https://github.com/OpenTabletDriver/OpenTabletDriver/releases).
{% endhint %}

### How to read a version number

OTD versions look like `v0.6.8.1`.

* A change in the **third** number (for example, `0.6.7` to `0.6.8`) is a big update with new features.
* A change in the **fourth** number (for example, `0.6.8` to `0.6.8.1`) is a small fix-up release that comes soon after a big one.

### The short version

If you only read one part of this page, read this.

* **The latest version is `v0.6.8.1`** (October 2026).
* **Windows users must install a new version of .NET** (.NET 10) to run OTD `v0.6.8` or later. See [Install OpenTabletDriver on Windows](../install/windows-install.md).
* **Mac users get pressure and tilt.** This started with `v0.6.5`. Before that, OTD on a Mac could not do pressure.
* **Apple Silicon Macs (M1 and later) get their own download** starting with `v0.6.8`. You no longer need Rosetta.
* **Wheels and dials on many tablets now work**, starting with `v0.6.7`.
* **OTD no longer updates itself.** Since `v0.6.5.1`, you download each new version yourself.
* **Windows has a new output mode to try.** The **Windows Pen Pointer** plugin (see below) gives pressure and tilt without the VMulti driver, on Windows 11 version 24H2 or later. The recommended setup is still **Windows Ink** with VMulti, because some apps have problems with Windows Pen Pointer.

## Plugin news: Windows Pen Pointer

Plugins are add-ons you install from inside OTD. They get updated separately from OTD itself.

**Windows Pen Pointer** is an OTD plugin for Windows. It first appeared in June 2026, and on November 28, 2026 it got an important update.

* **What it does:** It sends your pen's position, pressure, tilt, and rotation to Windows using a feature built into Windows itself. Before, you had to install a separate driver called VMulti to get pressure and tilt on Windows.
* **What changed in November 2026:** On Windows 11, it now sends the pen's position more precisely than a single screen pixel, which keeps lines smooth. Before this, VMulti was the only way to get that precision.
* **What this means for you:** Keep **Windows Ink** (with VMulti) as your default. The Windows install instructions have you install both plugins, so on Windows 11 version 24H2 or later, with recent Windows updates, you can try Windows Pen Pointer and switch back if an app has problems with it.
* **Why it is not the default (December 2026):** Earlier versions of these docs recommended Windows Pen Pointer on Windows 11 version 24H2 or later. Some apps turned out to have problems with it, so the recommendation changed back to Windows Ink.

See [Install OpenTabletDriver on Windows](../install/windows-install.md) for how to set up both, and how to switch.

## Updates by version

Newest first.

### v0.6.8.1 — October 29, 2026

A small fix-up release, one day after `v0.6.8`.

* Fixes a crash on Windows when you used certain smoothing plugins (the kind called "interpolators"). If you use smoothing plugins on Windows, use this version instead of `v0.6.8`.

### v0.6.8 — October 28, 2026

**Big changes**

* **Windows: needs .NET 10.** OTD is built on a Microsoft component called .NET, which must be installed on your PC. OTD now uses .NET 10 instead of .NET 8, because Microsoft is ending support for .NET 8. If you are upgrading from an older OTD, you must install the .NET 10 Desktop Runtime, or OTD will not start. Mac users do not need to do anything, because the Mac download includes .NET.
* **Native Apple Silicon support.** There is now a separate download for Macs with Apple M-series chips (`osx-arm64`). Before, those Macs had to run OTD through Rosetta, Apple's translation tool. Intel Macs keep using the `osx-x64` download.
* **Windows on ARM download.** There is now a download for Windows PCs with ARM processors (`win-arm64`). The setup guides on this site do not cover it yet.
* **Pen rotation.** OTD can now read the rotation of the pen (twisting it in your fingers) on pens and tablets that support it. There is a new **Disable Rotation** option in **Pen Settings** if you do not want it. Whether your apps receive the rotation depends on your output mode. See [Limitations of OpenTabletDriver](../before-you-install/limitations.md) for details.

**Other improvements**

* **Safer with your tablet.** Some of OTD's diagnostic tools could accidentally put certain tablets into a special "firmware update" state. OTD now skips those risky checks by default and shows a warning before you use tools that could affect the tablet.
* **Display area fixes.** Locking the aspect ratio now behaves correctly when you change the display area. When a display is rotated, the preview now rotates the display instead of the tablet area, which is easier to understand.
* **XP-Pen fix.** Some XP-Pen tablets sent signals when plugged in that OTD mistook for button presses. Those are now ignored.
* **More wheels.** Wheel and roller support was added for more tablets, including some Huion, Parblo, UGEE, and Wacom models.
* **Easier scroll settings.** A scroll binding now has an **Invert** checkbox to reverse the direction, instead of having to type a negative number.
* **Mac keyboard fix.** On a Mac, pen or tablet buttons set to the `=` and `/` keys now send the right keys.
* **Plugin Manager** now shows a checkmark next to plugins you have installed.
* OTD now warns you if parts of it are from different versions, which can happen after an incomplete upgrade.

### v0.6.7 — April 25, 2026

This was OTD's largest update so far, after more than half a year of work.

**Big changes**

* **Wheel and dial support.** You can now use the wheels, dials, and rollers on many tablets, such as the Wacom Intuos Pro, Huion Kamvas Gen 3, and several XP-Pen models. Not every tablet's wheel is supported yet. To check yours, see the list of supported tablets at [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).
* **Scroll bindings.** You can set a button to scroll, as if you were turning a mouse wheel. This does not work in Windows Ink mode, which is the mode the Windows setup guide on this site uses.
* **About 60 more tablets.** Support was added for many tablets from Wacom, XP-Pen, Huion, Gaomon, VEIKK, UGEE, and others.

**Other improvements**

* **Clearer errors.** If you pick a button setting that cannot work with your output mode (for example, scrolling in Windows Ink mode), OTD now tells you in its log instead of silently doing nothing.
* **Meta Quest fix.** Newer Meta Quest headsets could not connect to a PC while OTD was running. That is fixed.
* **Silence update messages.** You can turn off OTD's "new version available" notice by starting OTD with the `--skipupdate` option. Most people do not need this.
* **Saving presets** no longer replaces an existing preset with the same name by accident.
* The **Tablet Debugger**, a tool for troubleshooting tablets, was rebuilt and made more detailed.

### v0.6.6.2 — October 17, 2025

A small fix-up release. If `v0.6.6.1` worked for you, you did not need this one.

* Pen buttons no longer get "stuck" if you lift the pen away from the tablet while holding a button.
* Fixes for keyboard modifier keys (such as Shift) on a Mac, and for exporting diagnostics on Linux.

### v0.6.6.1 — October 11, 2025

A small fix-up release.

* **Tilt fixed on many large Huion, Gaomon, and Artisul tablets.** About 30 models had tilt that was wrong.
* **Better at spotting other drivers.** OTD is better at noticing when another tablet driver, such as XP-Pen's, is still installed and interfering.
* Fixes for XP-Pen pressure, the Wacom eraser, and several Mac problems, including pressure in Adobe apps.

### v0.6.6 — September 28, 2025

An update after more than half a year of work.

**Big changes**

* **Adaptive Binding.** This is the new default setting for the pen tip, eraser, and pen buttons. It automatically does the right thing for the output mode you choose, so most people do not need to change anything. See [Customize pen buttons](../customize/pen-buttons.md).
* **Turn off pressure or tilt.** You can now switch off pressure or tilt for a tablet in **Pen Settings**, for example if an app misbehaves with them.
* **Switch presets with a button.** You can set a pen or tablet button to load one of your saved presets.
* **Tilt fix for many Huion, Gaomon, and Artisul tablets** whose tilt was reversed.
* **About 22 more tablets**, including newer Wacom Intuos Pro and Cintiq Pro models, Huion Kamvas models, and XP-Pen Artist Pro (Gen 2) models.

### v0.6.5.1 — February 2, 2025

**Big change**

* **OTD no longer updates itself.** OTD's built-in updater was unreliable, so it was removed. When a new version comes out, OTD shows a link to it, and you download and install it yourself. The OTD team does not plan to bring the updater back for this series of versions.

**Other improvements**

* Saving and applying settings while using the pen no longer crashes OTD.
* Mac fixes: the Command and Option keys were swapped, pressure did not work in Adobe apps, and OTD used more and more memory over time.
* About 8 more tablets, including the XP-Pen Artist 24 and Deco 01 V3, and the Huion Kamvas 13 (Gen 3).
* Support for the 10moons 1060N tablet was temporarily removed because it did not work correctly. It came back in `v0.6.6`.

### v0.6.5 — December 18, 2024

**Big changes**

* **Pressure and tilt on Mac.** For the first time, OTD on a Mac sends pressure and tilt to drawing apps. This made OTD a real option for artists on a Mac. See [Install OpenTabletDriver on macOS](../install/macos-install.md).
* **Windows: needed .NET 8.** OTD moved from .NET 6 to .NET 8. (`v0.6.8` later moved it again, to .NET 10.)
* **Better tablet detection**, especially for tablets that show up to the computer as several devices at once.
* **About 24 more tablets**, including the Huion Kamvas Pro 16 (4K), Wacom CTH-300, and several XP-Pen models.

**Other improvements**

* Smoothing and similar plugins use much less of the computer's processor on a Mac.
* The pressure needed before the pen starts drawing now has a sensible default.
* On Linux, the default mode is now one that supports pressure.

## Related topics

* [Install OpenTabletDriver on Windows](../install/windows-install.md)
* [Install OpenTabletDriver on macOS](../install/macos-install.md)
* [Limitations of OpenTabletDriver](../before-you-install/limitations.md)
* [OpenTabletDriver vs manufacturer drivers](../before-you-install/otd-vs-manufacturer-drivers.md)
