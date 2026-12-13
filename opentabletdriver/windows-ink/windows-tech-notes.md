# Technical notes for OpenTabletDriver on Windows

## Overview

This page has extra technical details about the **Windows Pen Pointer** plugin. You do not need any of this to install or use OpenTabletDriver (OTD). For the instructions, see [Install OpenTabletDriver on Windows](../install/windows-install.md).

## Why Windows Pen Pointer needs recent Windows updates

The precise-position feature that Windows Pen Pointer needs on Windows 11 was added by Microsoft in 2026, for Windows 11 version 24H2 and later. Microsoft first released it to software developers in July 2026. Microsoft has not said exactly which monthly Windows update brought it to users, so the simplest rule is: make sure Windows Update has nothing left to install.

## Tested configuration

Windows 11 Pro, Version 26H2 (OS Build 26300.10075), with OTD `v0.6.8.1` and Windows Pen Pointer `v0.5.6`, and with VMulti not installed. This is the only combination tested for these docs. Other builds may work, but they have not been tested. If Windows Pen Pointer does not work for you, see [Troubleshoot Windows Pen Pointer](../troubleshoot/windows-pen-pointer-troubleshooting.md).

## Pressure range

Windows Pen Pointer reports pressure to Windows as a value from 0 to 1024. That is the range Windows uses for pen pressure in its pointer input (see Microsoft's [POINTER\_PEN\_INFO](https://learn.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-pointer_pen_info) documentation), so it is a range of values, not a count of the physical pressure steps your pen can sense. A larger "pressure levels" number in a tablet's specifications is not, by itself, a reason to choose the VMulti setup.

## Related topics

* [Install OpenTabletDriver on Windows](../install/windows-install.md)
* [Windows Ink versus WinTab](windows-ink-vs-wintab.md)
* [OpenTabletDriver updates](../maintain/updates.md)
