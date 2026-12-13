# VMulti

## Overview

VMulti is a driver that OpenTabletDriver (OTD) needs for the **Windows Ink** output mode, which is the recommended setup on all versions of Windows. This page explains how to download and install it.

Install VMulti even if you have Windows 11 version 24H2 or later. The newer **Windows Pen Pointer** mode does not need VMulti, but these instructions keep Windows Ink as the default, and Windows Ink needs VMulti.

{% hint style="info" %}
This is STEP 1.5 of [Install OpenTabletDriver on Windows](../install/windows-install.md). The instructions below use the `C:\OpenTabletDriver` folder you created there. When you finish, go back and continue with STEP 1.6.
{% endhint %}

## STEP 1: Download VMulti

* Download `VMulti.Driver.zip` from this location:
  * [https://github.com/X9VoiD/vmulti-bin/releases/download/v1.0/VMulti.Driver.zip](https://github.com/X9VoiD/vmulti-bin/releases/download/v1.0/VMulti.Driver.zip)
* Place the zip file inside `C:\OpenTabletDriver`.
* Right-click the zip file, then select **Extract All**.
  * This creates a `C:\OpenTabletDriver\VMulti.Driver` folder.

## STEP 2: Install VMulti

{% hint style="danger" %}
<mark style="color:red;">The next step may restart your computer without warning. Close any applications before you install VMulti.</mark>
{% endhint %}

* Close all applications.
* In the `C:\OpenTabletDriver\VMulti.Driver` folder, right-click `install_hiddriver.bat`, then select **Run as Administrator**.

## Uninstalling VMulti

See [Uninstall OpenTabletDriver on Windows](../maintain/windows-uninstall.md).

## Related topics

* [Install OpenTabletDriver on Windows](../install/windows-install.md)
* [Windows Ink versus WinTab](windows-ink-vs-wintab.md)
