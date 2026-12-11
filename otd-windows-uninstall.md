# Uninstall OpenTabletDriver on Windows

## Overview

This document covers removing OpenTabletDriver (OTD) from Windows.

{% hint style="info" %}
For information on OpenTabletDriver: [OpenTabletDriver](./)

To install OTD, see [Install OpenTabletDriver on Windows](otd-windows-install.md).

For macOS, see [Uninstall OpenTabletDriver on macOS](otd-macos-uninstall.md).
{% endhint %}

{% hint style="info" %}
There is no uninstaller. On Windows, OTD runs from a folder you created. You remove it by hand.
{% endhint %}

## STEP 1: Stop OpenTabletDriver from starting when your computer boots

* You only need to do this step if you previously configured OTD to run at startup.
* Press WINDOWS+R to open the **Run** window.
* In **Open**, enter `shell:startup`.
* Delete the OpenTabletDriver shortcut.

## STEP 2: Uninstall OpenTabletDriver

* If OpenTabletDriver processes are running, then stop them.
* You can use Task Manager to stop the processes, or you can run these two PowerShell commands:

```
stop-process -name OpenTabletDriver.UX.Wpf
stop-process -name OpenTabletDriver.Daemon
```

* Delete the folder that contains OpenTabletDriver.

## STEP 3: Uninstall VMulti

* You only need to do this step if you installed VMulti. If you used the **Windows Pen Pointer** setup, there is no VMulti to uninstall.
* Navigate to the folder that contains VMulti.
* Run **uninstall\_hiddriver.bat** as an administrator.

## Going back to your manufacturer driver

If you want your manufacturer driver back, install it after removing OTD, then restart your computer.

## Related topics

* [OpenTabletDriver](./)
* [Install OpenTabletDriver on Windows](otd-windows-install.md)
* [Uninstall OpenTabletDriver on macOS](otd-macos-uninstall.md)
* [Start OpenTabletDriver automatically](otd-start-automatically.md)
* [Notes on OpenTabletDriver](otd-notes.md)
