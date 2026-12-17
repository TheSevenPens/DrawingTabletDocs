# Install OpenTabletArtist on Windows

## Before you start

* **Windows version** - OTA currently works with **Windows 11, 64-bit (x64)**. Windows 7, 32-bit Windows, and Windows on ARM are not supported.
* **Verify your tablet is supported** by OTD by checking the [supported tablets list](https://opentabletdriver.net/Tablets).

## Step 1 Install the .NET 10 runtime

OTA and the OpenTabletDriver daemon it ships both need the **.NET 10 runtime**, and neither includes it. Install it once, before you run OTA.

1. [Open Microsoft's download page for the .NET 10 runtime](https://aka.ms/dotnet-core-applaunch?missing_runtime=true&arch=x64&rid=win-x64&os=win10&apphost_version=10.0.0). It takes you to the **x64** installer.
2. Run the installer.

You can skip this step if you already have .NET 10. Having only .NET 8 or .NET 9 is not enough.

## Step 2 Download and run

Get the [latest release](https://github.com/TheSevenPens/OpenTabletArtist/releases/latest) and run **OpenTabletArtist.exe**.

**Do not run it as Administrator.**

If Windows says "You must install .NET to run this application" instead of opening OTA, the .NET 10 runtime is missing. Install it from Step 1, then run OTA again.

## Step 3 Follow OTA's guidance

Check the **health** page. If anything is listed, follow its directions. OTA will:

* Detect conflicting tablet drivers and guide you through removing them.
* Help you install the **VMulti** driver, which is required for pressure sensitivity and tilt.
  * When you install VMulti, OTA will recommend that you restart your computer. Do that!

## Step 4 Configure your drawing apps

Make sure your drawing apps use **Windows Ink**, not **Wintab**.

## Step 5 Check which display your tablet uses

OTA maps a new tablet to your main display, with its proportions kept, so you can start drawing. To use another display, pick it on the [Mapping tab](../use-ota/tablet/mapping-tab.md).

**If you have a pen display, pick its own screen there.** OTA can't tell a pen display from other tablets yet.

## Stopping OTA or the OTD daemon

To stop OTA or the OTD daemon, right-click the OTA icon in the taskbar's system tray and use its menu.

<figure><img src="../.gitbook/assets/image.png" alt="" width="375"><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (1).png" alt="" width="375"><figcaption></figcaption></figure>
