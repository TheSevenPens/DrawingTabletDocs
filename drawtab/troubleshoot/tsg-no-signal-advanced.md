# TSG: Advanced NO SIGNAL and display detection fixes

## Overview

{% hint style="warning" %}
**Advanced steps - proceed with care.** Only use this page if you have already worked through [TSG: Pen display shows NO SIGNAL message](tsg-no-signal.md) and [TSG: Computer does not detect the display](tsg-display-detection.md), and you are comfortable editing system files, booting into Safe Mode, or using a terminal. If you are not comfortable with these steps, **contact your tablet manufacturer's customer support first**.
{% endhint %}

These techniques target stubborn operating-system and GPU-driver issues - especially when a pen display **worked before** and stopped working after an OS update, GPU driver update, or display configuration change.

---

## Resetting a corrupted display cache

Operating systems cache each monitor's identity (EDID - Extended Display Identification Data), layout, and scaling settings. If that cache gets corrupted after an OS or driver update, the computer can refuse to detect or enable a previously working pen display even when the cables and hardware are fine.

### Windows: clear the GraphicsDrivers registry cache

{% hint style="warning" %}
Back up each registry key (**File → Export**) before deleting anything, and only delete the **subkeys inside** the folders listed below - not the parent folders themselves.
{% endhint %}

1. Disconnect the pen display.
2. Open **Registry Editor** (`regedit`) as Administrator.
3. Navigate to `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\GraphicsDrivers`.
4. Back up, then delete the subkeys inside these three folders:
   * `Configuration`
   * `Connectivity`
   * `ScaleFactors`
5. **Restart** your computer (choose **Restart**, not Shut down) and reconnect the pen display. Windows will re-discover all monitors from scratch.

### macOS: reset WindowServer display preferences

After a macOS update (or toggling Mirroring off), macOS can corrupt its system display preference file so the pen display stays black even when pen input still works.

1. Open **Finder** and press **`Cmd + Shift + G`** (Go to Folder).
2. Go to `/Library/Preferences/` *(the system `/Library` folder at the root of your drive, **not** your user `~/Library` folder)*.
3. Locate `com.apple.windowserver.displays.plist` and move it to the Trash (or back it up to your Desktop first).
4. **Restart** your Mac so macOS generates a fresh display configuration file.

---

## Clean GPU driver reinstall with DDU (Display Driver Uninstaller)

Normal GPU driver updates - and Windows Update silently overwriting NVIDIA or AMD drivers - can leave behind stale display configuration files that cause persistent NO SIGNAL or detection failures.

On Windows, **DDU (Display Driver Uninstaller)** performs a full clean removal:

1. Download the latest graphics driver directly from **NVIDIA**, **AMD**, or **Intel** (or the previous known-good version if the problem started right after a GPU driver update) and save it to your computer.
2. Download **Display Driver Uninstaller (DDU)** from Wagnardsoft.
3. Boot Windows into **Safe Mode** (*Settings → System → Recovery → Advanced startup → Restart now → Troubleshoot → Advanced options → Startup Settings → Safe Mode*).
4. Run DDU, choose your GPU vendor, and select **Clean and restart**.
5. Once back in normal Windows, install the graphics driver you downloaded in Step 1 and restart again.

---

## Linux display detection diagnostics

On Linux, these quick terminal checks separate a physical/cable/EDID failure from a Wayland or X11 desktop configuration issue:

* **Check kernel-level port status:**
  ```bash
  grep . /sys/class/drm/card*-*/status
  ```
  This lists every physical video output on your GPU as `connected` or `disconnected`. If the port shows `disconnected`, the kernel never saw the display (pointing to cable, port, adapter, or hardware). If it shows `connected` while the screen is blank, the problem is in your desktop display configuration or chosen video mode.
* **Inspect kernel logs for EDID, DisplayPort, HDMI, or USB-C errors:**
  ```bash
  dmesg | grep -iE "drm|edid|dp|hdmi|ucsi"
  ```
  Look for EDID read failures, DisplayPort link-training errors, or USB-C (`ucsi`) controller errors.
* **Force a re-probe in your desktop session:**
  * **X11:** Run `xrandr --auto` (and inspect available modes with `xrandr --query`).
  * **Wayland:** Check your desktop environment's Display Settings, or inspect outputs with `wlr-randr` (wlroots compositors) or `kscreen-doctor -o` (KDE Plasma).

---

## Still not working?

See [Contacting customer support](tsg-no-signal.md#contacting-customer-support) for the checklist of details to include in your support ticket.
