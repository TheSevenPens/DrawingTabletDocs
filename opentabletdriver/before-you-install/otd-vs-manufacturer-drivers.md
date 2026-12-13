# OpenTabletDriver vs manufacturer drivers

## Overview

OpenTabletDriver (OTD) can be very useful, but especially for those of you who are used to existing drivers from Wacom, Huion, XP-Pen, and how they work, OTD does work a little differently than you are used to. Here I will summarize the key differences that you need to be aware of and what your options are if you encounter any limitations.

This document is written from the perspective of a user who wants to DRAW/PAINT/etc. If you simply want to use OTD for playing osu, then many things here do not apply.

## Summary

In comparison to manufacturer drivers:

* Is more difficult to uninstall
* Is missing some features you might expect
* The UI is more complex
* OTD supports drivers from multiple brands
* OTD supports MANY tablet models: 360+ as of December 2026 (OTD `v0.6.8.1`). Check your exact model at [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).

## Basics

* OTD is a "user-mode" driver. Think of this more as a companion app that you run when you need to use your tablet. The part that does the work is a background program called the **daemon**. The daemon must stay running for your tablet to work.
  * On Windows and macOS, when you launch the OTD app, it starts the daemon for you, and it stops the daemon when you exit the app. So in the normal setup, keep the app running and hide it (in the system tray on Windows, or in the menu bar on macOS). If you start the daemon yourself before the app, you can open and close the app freely.
* OTD UI is more challenging to use
* OTD can use more than one tablet at the same time, starting with OTD `v0.6.0`. Not every combination of tablets has been tested.
* You cannot mix and match OTD with manufacturer drivers. You must uninstall manufacturer drivers to use OTD.

## Installation

* OTD is more difficult to install.
* OTD binaries are not signed. This means macOS and Windows will warn you when you first try to run them, and you have to take a special action to run them.
* OTD on Windows needs a plug-in for pressure and tilt (integrated download and install in the OTD UI). The recommended setup is the "Windows Ink" plug-in plus a separate driver called VMulti (separate download and install). The install instructions also have you install the newer "Windows Pen Pointer" plug-in, which does not need VMulti and works on Windows 11 version 24H2 or later. It is something to try, not the default, because some apps have problems with it. OTD also needs the .NET 10 Desktop Runtime, and some tablet models also need Zadig WinUSB.
* OTD on Windows requires your drawing app to use Windows Ink. WinTab will not work. See [Windows Ink versus WinTab](../windows-ink/windows-ink-vs-wintab.md).
* OTD uninstall is more difficult on Windows because you have to manually uninstall VMulti
* OTD is simple to install on MacOS - but will require some additional Mac security configuration just as a manufacturer driver does

## Tablet mapping to displays

* **Precision mode:** OTD does not have a built-in precision mode. A plugin called **Precision Control** has offered one, but as of OTD `v0.6.8.1` it is not listed in the OTD Plugin Manager. See [https://opentabletdriver.net/Plugins](https://opentabletdriver.net/Plugins).
* **Display toggle:** OTD does not have a built-in display toggle. Your options:
  * Save a preset for each display, and set a pen or tablet button to load a preset (**Preset Binding**, starting with OTD `v0.6.6`).
  * OTD does not have its own global keyboard shortcuts. A separate tool, such as AutoHotKey on Windows, can be used to switch presets with the keyboard.
  * A plugin called **Monitor Toggle** has offered display switching, but as of OTD `v0.6.8.1` it is not listed in the OTD Plugin Manager. See [https://opentabletdriver.net/Plugins](https://opentabletdriver.net/Plugins).

## Pen tracking

* OTD has no built-in position smoothing, which means the pointer will respond faster to your pen, but it may be a little more jittery. To smooth it out you can use a plug-in like Slimy Scylla

## Pen buttons

* OTD supports buttons for many tablets, but not all.
* On Windows, OTD can set a pen button to a keyboard shortcut or to the pen's own button action. The pen's own button action is the same for every button, so if you want a second, different action, make it a keyboard shortcut.
* Mouse actions on a pen button, such as left-click, middle-click, or scroll, are not reliable with Windows Ink or Windows Pen Pointer. See [Customize pen buttons](../customize/pen-buttons.md).

## Configuration

* OTD does not have per-application settings.
* OTD does have per-tablet model settings
* OTD does not come with support for pressure curves. You have to install a plug-in like Slimy Scylla to get pressure curves. To edit the pressure curve, you don't use UI, you enter numbers.

## Wheels

* OTD does support WHEELS, DIALS on tablets. This is a relatively new feature in OTD that launched with OTD v0.6.7 on April 25, 2026.

## Touch

* OTD's standard output modes do not turn tablet touch into pointer movement or gestures.
* On some tablets, touch may be handled by the operating system instead, or by a plugin with a limited touch mode. This depends on the exact model. Check [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).

## Wireless

* OTD does not support tablets connected over Bluetooth. Connect the tablet with a USB cable.
* OTD has partial support for tablets connected through a USB wireless dongle. Check your exact model at [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).
