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

* Quit the OpenTabletDriver app. If its window is hidden, click the OTD icon in the menu bar, then select **Quit**.
* Drag `OpenTabletDriver` from **Applications** to the Trash.

## STEP 3: Remove the application data and cache folders

OTD keeps your settings, presets, plugins, and logs in a separate folder from the app. Removing it deletes them all.

{% hint style="warning" %}
If you might reinstall OTD later and want to keep your settings and plugins, skip this step.
{% endhint %}

* Make sure OTD is not running (see STEP 2).
* In Finder, click **Go** > **Go to Folder**.
* Type `~/Library/Application Support`, then press **Return**.
* Drag the `OpenTabletDriver` folder to the Trash.
* Do the same for the `OpenTabletDriver` folder in `~/Library/Caches`.

For more about the application data folder, see [OpenTabletDriver application data directory](otd-app-data-directory.md).

## STEP 4: Remove the permissions

* Open **System Settings**, then go to **Privacy & Security**.
* Under **Input Monitoring**, select the OpenTabletDriver entry and click the **-** button.
* Under **Accessibility**, do the same. In macOS 27, this is called **Device Control and Data Access**.
* If you see an **OpenTabletDriver.UX.MacOS** entry in either list, remove it too.

## Going back to your manufacturer driver

If you want your manufacturer driver back, install it after removing OTD, then restart your computer.

## Related topics

* [OpenTabletDriver](./)
* [Install OpenTabletDriver on macOS](otd-macos-install.md)
* [Uninstall OpenTabletDriver on Windows](otd-windows-uninstall.md)
* [Start OpenTabletDriver automatically](otd-start-automatically.md)
* [OpenTabletDriver application data directory](otd-app-data-directory.md)
