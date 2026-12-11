# The Windows Ink hover cursor with OpenTabletDriver

## Overview

When you use OpenTabletDriver (OTD) on Windows with the **Windows Pen Pointer** setup, the pointer looks different while you use the pen. Instead of the normal mouse arrow, you see a small, fuzzy diamond. This is the **Windows Ink hover cursor**.

This page explains what it is, and how to switch back to the normal mouse pointer if you do not like it.

{% hint style="info" %}
**The Windows Ink hover cursor is normal.** It is Windows' standard pointer for pens. It does not mean anything is wrong, and it does not affect drawing. I do **not** recommend turning it off unless it really bothers you.
{% endhint %}

## What it looks like

To see what the Windows Ink hover cursor looks like next to the normal mouse pointer, see [Windows Ink hover cursor](https://docs.sevenpens.com/drawtab/guides/platforms/windows/windows-pnp-support#windows-ink-hover-cursor).

## Why you see it

The Windows Pen Pointer plugin tells Windows that your tablet is a pen. When Windows sees a pen, it hides the mouse arrow and shows its own pen cursor instead.

## Switch back to the normal mouse pointer

{% hint style="warning" %}
These steps change the Windows Registry. Follow them exactly. You need to be an administrator on your computer.
{% endhint %}

The change does two things:

* It stops Windows from hiding the normal mouse pointer when you use a pen. (`EnableCursorSuppression` set to `0`.)
* It turns off Windows' pen cursor and pen visual effects, such as the small ripple when you tap. (`PenVisualization` set to `0`.)

### Option 1: Use the registry file (easiest)

* Download [windows-ink-hover-cursor-off.reg](.gitbook/assets/windows-ink-hover-cursor-off.reg).
* Double-click the file.
* Windows asks whether you want to allow **Registry Editor** to make changes. Click **Yes**.
* Windows asks if you are sure you want to continue. Click **Yes**.
* Windows says the keys and values were added. Click **OK**.
* **Restart your computer.**

{% hint style="info" %}
**You will not see any difference until you restart.** This is expected.
{% endhint %}

### Option 2: Make the change by hand

* Press **Windows key + R**, type `regedit`, then press **Enter**. Click **Yes** if Windows asks for permission.
* Go to `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System`.
  * Find `EnableCursorSuppression`. Double-click it, set **Value data** to `0`, then click **OK**.
* Go to `HKEY_CURRENT_USER\Control Panel\Cursors`.
  * Find `PenVisualization`. If it is not there, right-click in the right pane, select **New** > **DWORD (32-bit) Value**, and name it `PenVisualization`.
  * Double-click `PenVisualization`, set **Value data** to `0`, then click **OK**.
* Close Registry Editor.
* **Restart your computer.**

## Undo the change (bring back the Windows Ink hover cursor)

This puts both settings back to Windows' normal values.

### Option 1: Use the registry file

* Download [windows-ink-hover-cursor-on.reg](.gitbook/assets/windows-ink-hover-cursor-on.reg).
* Double-click the file, and click **Yes**, **Yes**, then **OK**, as before.
* **Restart your computer.**

### Option 2: Undo it by hand

* In Registry Editor, set `EnableCursorSuppression` back to `1`.
* Set `PenVisualization` back to `23` (hexadecimal), which is `35` in decimal. This is the Windows default, which turns on both the pen cursor and pen visual effects.
* **Restart your computer.**

{% hint style="info" %}
If you had changed Windows' pen settings before, for example by turning off **Show visual effects** in **Settings** > **Bluetooth & devices** > **Pen & Windows Ink**, the undo turns them back on. You can change them again in that same Settings page.
{% endhint %}

## Related topics

* [Install OpenTabletDriver on Windows](otd-windows-install.md)
* [Windows PnP support for drawing tablets](https://docs.sevenpens.com/drawtab/guides/platforms/windows/windows-pnp-support)
* [Notes on OpenTabletDriver](otd-notes.md)
