# Windows Ink versus WinTab

## Overview

This page explains the two pen systems on Windows, and which one OpenTabletDriver (OTD) works with.

## Windows Ink versus WinTab

* There are two Pen APIs in the Windows ecosystem: **WinTab** which is older, and **Windows Ink** which is newer.
* OTD only supports **Windows Ink** so any apps you want to use it with must also support Windows Ink.
* Most creative apps support Windows Ink - Clip Studio Paint, Krita, Photoshop.
* If you want pressure sensitivity, tilt, etc. - **you MUST configure OTD to send the pen through Windows Ink** and configure your apps to also use Windows Ink.
* There are two ways to do this. The recommended way, on all versions of Windows, is the **Windows Ink** plugin with the **VMulti** driver. The newer **Windows Pen Pointer** plugin does not need VMulti and needs Windows 11 version 24H2 or later. Some apps have problems with it, so it is something to try rather than the default. The install instructions have you install both plugins, so you can switch between them. Some tablet models also need Zadig WinUSB. See [Install OpenTabletDriver on Windows](../install/windows-install.md).

## Related topics

* [Install OpenTabletDriver on Windows](../install/windows-install.md)
