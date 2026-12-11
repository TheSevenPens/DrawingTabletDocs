# Uninstall OpenTabletDriver on macOS

## Overview

This document covers removing OpenTabletDriver (OTD) from macOS.

{% hint style="info" %}
For information on OpenTabletDriver: [OpenTabletDriver](./)

To install OTD, see [Install OpenTabletDriver on macOS](otd-macos-install.md).

For Windows, see [Uninstall OpenTabletDriver on Windows](otd-windows-uninstall.md).
{% endhint %}

{% hint style="info" %}
There is no uninstaller. On macOS, OTD runs from an app you dragged into **Applications**. You remove it by hand.
{% endhint %}

## STEP 1: Stop OpenTabletDriver from starting when you log in

* You only need to do this step if you previously configured OTD to start at login.
* Open **System Settings**.
* Go to **General** > **Login Items & Extensions**.
* Under **Open at Login**, select **OpenTabletDriver**, then click the **-** button.

## STEP 2: Uninstall OpenTabletDriver

* Quit the OpenTabletDriver app.
* Drag `OpenTabletDriver` from **Applications** to the Trash.

## STEP 3: Remove the settings and cache folders

* Remove its settings folder at `~/Library/Application Support/OpenTabletDriver`.
* Remove its cache folder at `~/Library/Caches/OpenTabletDriver`.

## STEP 4: Remove the permissions

* Open **System Settings**, then go to **Privacy & Security**.
* Under **Input Monitoring**, select the OpenTabletDriver entry and click the **-** button.
* Under **Accessibility**, do the same.

## Going back to your manufacturer driver

If you want your manufacturer driver back, install it after removing OTD, then restart your computer.

## Related topics

* [OpenTabletDriver](./)
* [Install OpenTabletDriver on macOS](otd-macos-install.md)
* [Uninstall OpenTabletDriver on Windows](otd-windows-uninstall.md)
* [Start OpenTabletDriver automatically](otd-start-automatically.md)
* [Notes on OpenTabletDriver](otd-notes.md)
