# Install OpenTabletArtist on Windows

## Before you start

* **Windows version** - OTA currently works with **Windows 11, 64-bit (x64)**. Windows 7, 32-bit Windows, and Windows on ARM are not supported.
* **Verify your tablet is supported** by OTD by checking the [supported tablets list](https://opentabletdriver.net/Tablets).

## Step 1 Download and run

Get the [latest release](https://github.com/TheSevenPens/OpenTabletArtist/releases/latest) and run **OpenTabletArtist.exe**.&#x20;

**Do not run it as Administrator.**

## Step 2 Follow OTA's guidance

Check **Needs attention** on the right side of the **Home** page. If anything appears there, follow its directions. OTA will:

* Detect conflicting tablet drivers and guide you through removing them.
* Help you install the **VMulti** driver, which is required for pressure sensitivity and tilt.&#x20;
  * When you install VMulti, OTA will recommend that you restart your computer. Do that!
* Tell you if the **.NET 10 runtime** is missing, which OpenTabletDriver requires. On **Advanced → Daemon**, **Get .NET 10 from Microsoft** opens Microsoft's download page. Run the installer, then come back and choose **Check again**. Having only .NET 8, which earlier versions of OTA needed, is not enough.

## Step 3 Configure your drawing apps

Make sure your drawing apps use **Windows Ink**, not **Wintab**.

## Stopping OTA or the OTD daemon

To stop OTA or the OTD daemon, right-click the OTA icon in the taskbar's system tray and use its menu.

<figure><img src=".gitbook/assets/image.png" alt="" width="375"><figcaption></figcaption></figure>

<figure><img src=".gitbook/assets/image (1).png" alt="" width="375"><figcaption></figcaption></figure>
