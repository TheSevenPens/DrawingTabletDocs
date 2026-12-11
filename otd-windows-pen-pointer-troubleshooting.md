# Troubleshoot Windows Pen Pointer

## Overview

Use this page if you are using Windows Pen Pointer and the pen does not move, or pressure does not work. Windows Pen Pointer needs Windows 11 version 24H2 or later.

## Things to check

* **Check your Windows version again** with `winver` (see STEP 1.4 of [Install OpenTabletDriver on Windows](otd-windows-install.md)). The only tested configuration for these docs is Version 26H2 (OS Build 26300.10075).
* **Install all Windows updates.** Open **Settings** > **Windows Update**, install everything available, and restart. Windows Pen Pointer needs a Windows feature that Microsoft added in 2026, so a PC that has not been updated in a while may not have it yet.
* **Look for an error in OTD.** Open the **Console** tab in OTD and look for red error messages that mention `WinPenPointer` or `CreateSyntheticPointerDevice2`. An error that mentions `CreateSyntheticPointerDevice2` most likely means your copy of Windows does not have the feature yet. Update Windows, or switch to VMulti.
* **Check that the Mode is set to Windows Pen Pointer** (STEP 3.3 of [Install OpenTabletDriver on Windows](otd-windows-install.md)), and that you clicked **Apply**.

## If nothing helps

Use **VMulti** instead: in OTD, open the **Plugin Manager** and uninstall **Windows Pen Pointer**. Then install [VMulti](otd-vmulti.md), and follow the instructions for older versions of Windows in STEP 3.3 of [Install OpenTabletDriver on Windows](otd-windows-install.md).

## Related topics

* [Install OpenTabletDriver on Windows](otd-windows-install.md)
* [VMulti](otd-vmulti.md)
* [Technical notes for OpenTabletDriver on Windows](otd-windows-tech-notes.md)
