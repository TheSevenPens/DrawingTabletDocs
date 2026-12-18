# Windows PnP support for drawing tablets

## Introduction

Windows has built-in support for many types of devices, including mice, keyboards, and some drawing tablets.

This means Windows can provide basic pen functionality for some drawing tablets without installing the manufacturer's tablet driver.

Depending on the tablet, features such as pen position, hover, pressure, tilt, and pen buttons may work. However, Windows' built-in support does not provide many of the configuration features available in manufacturer tablet drivers.

## Why use PnP drivers

Windows PnP drivers are useful in some cases:

* You do not need the customization features that the manufacturer's tablet driver provides, such as pressure curves, custom button mappings, or active area adjustments. For example, you might only need basic drawing or intend to use the tablet as a mouse replacement - for pointing, selecting, and clicking.
* You need to troubleshoot problems with the manufacturer's tablet drivers.
* You need to use PnP drivers as a last resort because your manufacturer's tablet driver is not working.

## Limitations of PnP drivers

* Not all tablets work with Windows PnP tablet drivers. Notably, Wacom Intuos Pro tablets tend not to work with Windows PnP drivers.
* The drivers are extremely limited in what they can do in terms of configuring and customizing how the tablet behaves.
* Windows PnP drivers only provide pen input through [Windows Ink](winink/README.md), not WinTab. Apps must be configured to use Windows Ink to get pressure and tilt; apps that only support WinTab will not get pen pressure.

## Feature support status

### **Basic features**

* **hover** - supported
* **pressure sensitivity** - supported
* **tilt sensitivity** - supported (if the tablet reports tilt in PnP mode; most modern PnP-compatible tablets do)
* **barrel rotation** - supported by Windows in principle, though very few pens support barrel rotation and most of those tablets do not work with Windows PnP

### Mapping buttons to actions

* **pen button actions** - limited support. Windows recognizes basic built-in pen button functions (such as the primary barrel button for right-click, or an eraser if the pen reports one), but you cannot remap pen buttons to custom keystrokes or actions without third-party software. In practice, on many drawing tablets only the lower pen button is detected over PnP while the upper button is not recognized. (The button shortcut options in [Windows Pen & Windows Ink settings](windows-pen-and-windows-ink-settings.md) apply to Bluetooth top-cap buttons like on a Surface Pen, not standard drawing tablet barrel buttons.)
* **tablet button and dial actions** - customization is not supported (most buttons and dials will not work, though some tablets may still send hardcoded default keystrokes)

### Active area mapping

Windows treats pen tablets (screenless tablets) and pen displays differently.

* **mapping across the entire virtual desktop** –
  * For pen tablets, this is typically the default behavior - the pointer spans all connected displays.
  * For pen displays, you generally want the pen mapped to the pen display's own screen rather than the entire desktop.
* **mapping to a single specific display** –
  * For pen displays, supported, though Windows does not always identify the correct monitor automatically for external USB pen displays - you may need to assign the display manually through [Windows Tablet PC Settings](windows-tablet-pc-settings.md) (**Setup**).
  * For pen tablets, sometimes supported through [Windows Tablet PC Settings](windows-tablet-pc-settings.md), depending on how the tablet reports itself to Windows, though it does not work for every pen tablet.
* **force proportions** - not supported. Mismatched aspect ratios between the tablet and display will stretch or squash your strokes (for example, tracing a circle on the tablet creates an oval on the display). For more information, see [Matching aspect ratios with Force Proportions](../../customizing/force-proportions.md).
* **pen position calibration for pen displays** - supported through the **Calibrate** option in [Windows Tablet PC Settings](windows-tablet-pc-settings.md) (which runs `tabcal.exe`). I have not used this tool, so I cannot share specific experience with it.

### Other

* **WinTab API** - not supported (Windows Ink only)
* **pressure curve adjustment** - not supported
* **active area resizing, cropping, or rotation (e.g., left-handed mode)** - not supported
* **per-app settings** - not supported

## Forcing Windows to use PnP drivers

* Uninstall your manufacturer's tablet driver (and stop or uninstall any third-party tablet drivers such as OpenTabletDriver).
* Restart your computer.

When your computer starts back up, it should use the PnP drivers. (Note that Windows Update may occasionally reinstall a manufacturer's driver automatically for some tablets, especially Wacom models.)

## A clue that Windows is using PnP drivers

The easiest way to see if this is how Windows is interacting with your tablet is to look at the system pointer while you are looking at the desktop.

### Windows Ink hover cursor

On the desktop, your pointer normally looks like a standard arrow when you use a mouse, and most manufacturer tablet drivers show that same arrow. When Windows handles the tablet directly as a native pen (including with PnP drivers), it usually replaces the arrow with a small, fuzzy diamond, commonly called the "Windows Ink hover cursor."

> **Note:** Seeing this cursor is a clue, not proof by itself that PnP is active - other setups that feed native pen input into Windows, such as OpenTabletDriver with its Windows Pen Pointer plugin or some manufacturer drivers in Windows Ink mode, can show the same cursor.

<figure><img src="../../../.gitbook/assets/mouse-vs-ink-16x9-actual-size-8x-blue-labeled.png" alt=""><figcaption></figcaption></figure>

> **Note:** It is hard to capture this pointer onscreen. This image uses a phone camera.

### The Windows Ink hover cursor may not appear, even with PnP drivers

In some apps, you might not see the Windows Ink hover cursor even when Windows uses the PnP driver. This might be because:

* **"Show cursor"** or **"Show visual effects"** is disabled in [Windows Pen & Windows Ink settings](windows-pen-and-windows-ink-settings.md).
* Some applications hide or replace the Windows pen cursor.

## Using PnP drivers for testing and diagnosing problems

If you have tablet problems, PnP drivers can help diagnose them. They can identify whether the manufacturer's tablet driver causes the problem. For more information, see [DIAG: Testing with Windows PnP drawing tablet drivers](../../../troubleshoot/diag-windows-pnp-tablet-drivers.md).

## Interactions between tablet drivers and PnP drivers

When you install the manufacturer's tablet driver, the driver normally becomes responsible for translating the tablet's input and providing tablet-specific features. Exactly how this works varies by manufacturer and tablet.

Windows may occasionally fall back to Windows PnP drivers even when a tablet driver is installed. This typically happens when:

* The manufacturer's tablet software is still starting up. On some tablets, Windows' built-in pen handling may briefly take over and show the PnP cursor for a few seconds (occasionally up to 30 seconds). I experience this once or twice a year.
* The tablet driver has problems working with Windows or crashes.

## Which tablets are compatible with Windows PnP?

See [Windows PnP driver compatibility testing](windows-pnp-compat-testing.md).

## Links

* [Tablet Pro - Windows 11 Stylus Settings Every Digital Artist Should Know - The ULTIMATE guide](https://www.youtube.com/watch?v=dz9nvS5NXyA) 2025-08-14

## Technical notes

### Terminology

Although we may say "PnP driver," PnP handles device discovery and other low-level tasks. The built-in Windows HID driver stack (over USB or Bluetooth) is what actually supports tablets. In conversation, it is easier to call these "PnP drivers."

When you connect a PnP-compatible tablet without installing a tablet driver, Windows uses its built-in HID driver stack to interpret the tablet's standard HID pen reports, which can include pen position, pressure, tilt, and button status.

### Why some tablets do not work with PnP drivers

When a HID device connects, it sends a report descriptor explaining how its data is organized. Many consumer tablets expose a **standard HID Digitizer (Pen) report descriptor** that Windows' built-in HID support can interpret directly.

Some tablets - particularly Wacom professional tablets such as the Intuos Pro (PTH-460, PTH-660, and PTH-860) - do not expose a standard HID pen report descriptor by default. Instead, they use vendor-specific reports (or require a vendor-specific initialization command) that Windows' built-in pen stack cannot interpret. In this situation, a dedicated tablet driver (such as the manufacturer's driver or OpenTabletDriver) is required to communicate with the device.
