# The Windows Ink hover cursor with OpenTabletDriver

## Overview

When you use OpenTabletDriver (OTD) on Windows with the **Windows Pen Pointer** setup, the pointer looks different while you use the pen. Instead of the normal mouse arrow, you see a small, fuzzy diamond. This is the **Windows Ink hover cursor**.

This page explains what it is, and a change you can try if you would rather see the normal mouse pointer. It also explains how to record your current settings first, so that you can put them back exactly.

{% hint style="info" %}
**The Windows Ink hover cursor is normal.** It is Windows' standard pointer for pens. It does not mean anything is wrong, and it does not affect drawing. I do **not** recommend turning it off unless it really bothers you.
{% endhint %}

## What it looks like

<figure><img src="../.gitbook/assets/windows-ink-hover-cursor.png" alt="The normal mouse pointer, a white arrow, next to the Windows Ink hover cursor, a small diamond" width="563"><figcaption><p>The normal mouse pointer (left) and the pointer you see when you use the pen (right), both enlarged</p></figcaption></figure>

## Why you see it

The Windows Pen Pointer plugin tells Windows that your tablet is a pen. When Windows sees a pen, it hides the mouse arrow and shows its own pen cursor instead.

## Switch back to the normal mouse pointer

{% hint style="warning" %}
**These steps change the Windows Registry, and the result depends on your configuration.** They were written for one Windows 11 setup with OTD and the Windows Pen Pointer plugin. They have not been tested on other versions of Windows, and on your PC the result may differ: you may not get the normal arrow, or you may need to sign out or restart before you see a difference. Follow the steps exactly. You need to be an administrator on your computer.
{% endhint %}

The change touches two settings:

| Setting                   | Where it is                                                                    | Who it affects                                 | What `0` does                                                                               |
| ------------------------- | ------------------------------------------------------------------------------ | ---------------------------------------------- | ------------------------------------------------------------------------------------------- |
| `EnableCursorSuppression` | `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System` | **Every user on this computer** (machine-wide) | Stops Windows from hiding the mouse pointer while a pen is in use                           |
| `PenVisualization`        | `HKEY_CURRENT_USER\Control Panel\Cursors`                                      | Only you                                       | Turns off Windows' pen cursor and pen visual effects, such as the small ripple when you tap |

Microsoft documents `EnableCursorSuppression` only for a different situation: a missing mouse pointer while Windows is being installed by Configuration Manager. See [No mouse cursor during OSD task sequence](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/os-deployment/no-mouse-cursor-during-osd-task-sequence). That article explains what the setting does. It does not tell you what the normal value is on your Windows 11 PC.

### Step 1: Record your current settings (do this first)

Before you change anything, write down what you have now. You need this to put things back exactly as they were.

* Press the **Windows key**, type `cmd`, then select **Command Prompt**.
* Run these two commands, one at a time:

```
reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" /v EnableCursorSuppression
```

```
reg query "HKCU\Control Panel\Cursors" /v PenVisualization
```

* For each command, write down what it shows:
  * If the value exists, you see a line like `EnableCursorSuppression REG_DWORD 0x1`. Write down the name, the type (for example `REG_DWORD`), and the value (for example `0x1`).
  * If the value does not exist, you see `ERROR: The system was unable to find the specified registry key or value.` Write down that the value was **absent**.
* Keep these notes somewhere safe, or take a screenshot of the window.

### Step 2, option 1: Use the registry file

* Download [windows-ink-hover-cursor-off.reg](https://github.com/TheSevenPens/OpenTabletDriverDocs/tree/syncbranch/.gitbook/assets/windows-ink-hover-cursor-off.reg). It sets both settings to `0`.
* Double-click the file.
* Windows asks whether you want to allow **Registry Editor** to make changes. Click **Yes**.
* Windows asks if you are sure you want to continue. Click **Yes**.
* Windows says the keys and values were added. Click **OK**.
* If you do not see a difference, sign out and back in, or restart your computer.

### Step 2, option 2: Make the change by hand

* Press **Windows key + R**, type `regedit`, then press **Enter**. Click **Yes** if Windows asks for permission.
* Go to `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System`.
  * Find `EnableCursorSuppression`. If it is not there, right-click in the right pane, select **New** > **DWORD (32-bit) Value**, and name it `EnableCursorSuppression`.
  * Double-click it, set **Value data** to `0`, then click **OK**.
* Go to `HKEY_CURRENT_USER\Control Panel\Cursors`.
  * Find `PenVisualization`. If it is not there, create it the same way, as a **DWORD (32-bit) Value**.
  * Double-click `PenVisualization`, set **Value data** to `0`, then click **OK**.
* Close Registry Editor.
* If you do not see a difference, sign out and back in, or restart your computer.

## Restore your original settings

Restoring means putting back exactly what you recorded in Step 1. That includes **deleting** a value that was absent before you started.

* Press the **Windows key**, type `cmd`, right-click **Command Prompt**, then select **Run as administrator**. (The `HKEY_LOCAL_MACHINE` setting needs administrator rights.)
* For each setting, run the command that matches your notes:

**`EnableCursorSuppression`**

* If it was **absent**:

```
reg delete "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" /v EnableCursorSuppression /f
```

* If it **existed**, put back the type and value you recorded. For example, for `REG_DWORD` and `0x1`:

```
reg add "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" /v EnableCursorSuppression /t REG_DWORD /d 0x1 /f
```

**`PenVisualization`**

* If it was **absent**:

```
reg delete "HKCU\Control Panel\Cursors" /v PenVisualization /f
```

* If it **existed**, put back the type and value you recorded. For example, for `REG_DWORD` and `0x23`:

```
reg add "HKCU\Control Panel\Cursors" /v PenVisualization /t REG_DWORD /d 0x23 /f
```

* Run the two `reg query` commands from Step 1 again, and check that the output matches your notes.
* If you do not see a difference, sign out and back in, or restart your computer.

### If you did not record your settings

If you skipped Step 1, you cannot know exactly what you had before. As a fallback, [windows-ink-hover-cursor-on.reg](https://github.com/TheSevenPens/OpenTabletDriverDocs/tree/syncbranch/.gitbook/assets/windows-ink-hover-cursor-on.reg) sets `EnableCursorSuppression` to `1` and `PenVisualization` to `23` (hexadecimal). These are commonly reported values, **not** a confirmed Windows default, and using this file is **not** a restore of your own settings. Research on the real defaults is tracked in [GitHub issue #10](https://github.com/TheSevenPens/OpenTabletDriverDocs/issues/10).

{% hint style="info" %}
Windows' own pen settings, such as **Show visual effects** in **Settings** > **Bluetooth & devices** > **Pen & Windows Ink**, may also change `PenVisualization`. If you change those settings after recording, your notes may no longer match.
{% endhint %}

## Related topics

* [Install OpenTabletDriver on Windows](../install/windows-install.md)
* [Windows PnP support for drawing tablets](https://docs.sevenpens.com/drawtab/guides/platforms/windows/windows-pnp-support)
