# Troubleshoot Windows Pen Pointer

## Overview

Use this page if you are using Windows Pen Pointer and the pen does not move, or pressure does not work. Windows Pen Pointer needs Windows 11 version 24H2 or later.

## Things to check

* **Check your Windows version again** with `winver` (see STEP 1.4 of [Install OpenTabletDriver on Windows](../install/windows-install.md)). The only tested configuration for these docs is Version 26H2 (OS Build 26300.10075).
* **Install all Windows updates.** Open **Settings** > **Windows Update**, install everything available, and restart. Windows Pen Pointer needs a Windows feature that Microsoft added in 2026, so a PC that has not been updated in a while may not have it yet.
* **Look for an error in OTD.** Open the **Console** tab in OTD and look for red error messages that mention `WinPenPointer` or `CreateSyntheticPointerDevice2`. An error that mentions `CreateSyntheticPointerDevice2` most likely means your copy of Windows does not have the feature yet. Update Windows, or switch back to Windows Ink.
* **Check that the Mode is set to Windows Pen Pointer** (STEP 4.1 of [Install OpenTabletDriver on Windows](../install/windows-install.md)), and that you clicked **Apply**.

## If only some apps have problems

Some apps have problems with Windows Pen Pointer even when it works in other apps. If an app works with Windows Ink but not with Windows Pen Pointer, use Windows Ink.

## If nothing helps

Switch back to **Windows Ink**, the recommended setup: change the **Mode** dropdown to **Windows Ink Absolute Mode**, then click **Apply** and **Save** (STEP 4.4 of [Install OpenTabletDriver on Windows](../install/windows-install.md)). You do not need to uninstall the Windows Pen Pointer plugin. Windows Ink needs [VMulti](../windows-ink/vmulti.md), which the install instructions have you install in STEP 1.5.

## Related topics

* [Install OpenTabletDriver on Windows](../install/windows-install.md)
* [VMulti](../windows-ink/vmulti.md)
* [Technical notes for OpenTabletDriver on Windows](../windows-ink/windows-tech-notes.md)
