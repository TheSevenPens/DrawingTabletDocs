# Windows Ink versus WinTab

## Overview

This page explains the two pen systems on Windows, and which one OpenTabletDriver (OTD) works with.

## Windows Ink versus WinTab

* There are two Pen APIs in the Windows ecosystem: **WinTab** which is older, and **Windows Ink** which is newer.
* OTD only supports **Windows Ink** so any apps you want to use it with must also support Windows Ink.
* Most creative apps support Windows Ink - Clip Studio Paint, Krita, Photoshop.
* If you want pressure sensitivity, tilt, etc. - **you MUST configure OTD to send the pen through Windows Ink** and configure your apps to also use Windows Ink.
* There are two ways to do this. On Windows 11 version 24H2 or later, use the **Windows Pen Pointer** plugin. Otherwise, use the legacy path: the **VMulti** driver with the **Windows Ink** plugin, on versions of Windows that can still run OTD and the .NET 10 Desktop Runtime. Either way, OTD itself still needs the .NET 10 Desktop Runtime, and some tablet models also need Zadig WinUSB. See [Install OpenTabletDriver on Windows](otd-windows-install.md).

## Related topics

* [Install OpenTabletDriver on Windows](otd-windows-install.md)
