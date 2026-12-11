# VMulti

## Overview

VMulti is a driver that OpenTabletDriver (OTD) needs on older versions of Windows (Windows 10, or Windows 11 before version 24H2). This page explains how to download and install it.

If you have Windows 11 version 24H2 or later, you do not need VMulti.

{% hint style="info" %}
This is STEP 1.5 of [Install OpenTabletDriver on Windows](otd-windows-install.md). The instructions below use the `C:\OpenTabletDriver` folder you created there. When you finish, go back and continue with STEP 1.6.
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

See [Uninstall OpenTabletDriver on Windows](otd-windows-uninstall.md).

## Related topics

* [Install OpenTabletDriver on Windows](otd-windows-install.md)
* [Windows Ink versus WinTab](otd-windows-ink-vs-wintab.md)
