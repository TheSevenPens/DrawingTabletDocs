# Customize pen buttons with OpenTabletDriver

## Overview

This document explains how to change what the pen's buttons do when you use OTD on **Windows** or **macOS**.

## MacOS and Windows behave differently

Remember that the OTD instructions are for an artistic setup to enable Pressure and Tilt. This means on Windows, the setup uses either the **Windows Pen Pointer** plugin or the **Windows Ink** plugin (see [Install OpenTabletDriver on Windows](otd-windows-install.md)). Both limit what you can do with the pen buttons. On macOS, neither plugin is needed, and there are more options for configuration.

{% hint style="info" %}
For general information about pen buttons, such as how many a pen has and what people usually assign to them, see [Pen buttons](https://docs.sevenpens.com/drawtab/guides/pens/pen-buttons).

For the buttons on the tablet itself, see [Configure tablet buttons with OpenTabletDriver](otd-tablet-buttons.md).
{% endhint %}

## Notes

* This document is based on OTD `v0.6.8.1` and, on Windows, the Windows Pen Pointer plugin `v0.5.6` and the Windows Ink plugin `v0.5.5`.
* The Windows parts apply to both Windows setups from the Windows install instructions: the **Windows Pen Pointer** mode, and **Windows Ink Absolute Mode** (VMulti setup). Where they differ, this page says so.
* The macOS parts describe how OTD's macOS output works - but I have not carefully checked them on a Mac.

## Settings

### Adaptive Binding (the default)

#### Adaptive binding on Windows

What the button does is up to the app and Windows. Many apps treat it as a right-click or a context menu. Some let you change it in their own settings. For Windows' own pen settings, see [Windows Pen & Windows Ink settings](https://docs.sevenpens.com/drawtab/guides/platforms/windows/windows-pen-and-windows-ink-settings).

Every button set to Adaptive Binding will perform the same action on Windows.

#### Adaptive binding on MacOS

By default, every pen button is set to `Adaptive Binding`. On macOS, that sends a mouse click:

* **Button 1** is a right-click.
* **Button 2** is a middle-click.
* **Button 3** does nothing.

The pen tip and the eraser end each send a left-click.

### Keyboard shortcut (Key Binding, Multi-Key Binding)

* **Windows (both setups):** Works.
* **macOS:** Works. Needs the Accessibility permission from the install steps. When you type key names in the **Advanced Binding Editor**, OTD calls the Command key `Application`, the Option key `Alt`, and the Control key `Control`. Shift is `Shift`.
* For a **Multi-Key Binding**, join the keys with `+`. For example: `Control+Alt+C`.
* On macOS, OTD `v0.6.8` fixed the `Equal` and `Slash` keys. Before, they sent the keypad `=` and the backslash `\` instead. If you set up either key on an older version, check it still does what you want.

### Mouse Button Binding & Mouse Scroll Binding

* **Windows (both setups):** Does not work.
* **macOS:** Works.

`Mouse Button Binding` and `Mouse Scroll Binding` are available on macOS. Use the **Advanced Binding Editor** to choose one.

Starting with OTD `v0.6.8`, `Mouse Scroll Binding` has an **Invert** setting that reverses the scroll direction. If you assign a mouse action and notice unstable input, as the [macOS install guide](otd-macos-install.md) warns can happen, set the button back to `Adaptive Binding` or to a keyboard shortcut.

### Windows Ink binding (eraser on a button)

* **Windows (VMulti setup, Windows Ink Absolute Mode):** Available.
* **Windows (Windows Pen Pointer):** Not available. This binding only works with the Windows Ink plugin's own mode. With Windows Pen Pointer, the pen's eraser end works through `Adaptive Binding`, but you cannot turn a pen button into an eraser.
* **macOS:** Not applicable.

In the **Advanced Binding Editor**, set **Type** to `Windows Ink`, then pick a **Button**:

* `Pen Tip` - acts as the pen tip.
* `Eraser Tip` - works the same as `Pen Tip`. It is meant for the eraser end of the pen. New in the Windows Ink plugin for OTD `v0.6.8`.
* `Pen Button` - the pen's barrel button.
* `Eraser (Toggle)` - each press switches the eraser on or off.
* `Eraser (Hold)` - the eraser is on while you hold the button.

### Clear (button does nothing)

* **Windows (both setups):** Works.
* **macOS:** Works.

### Tip and eraser

* **Windows (both setups):** Leave on Adaptive Binding.
* **macOS:** Leave on Adaptive Binding.

## Settings location

1. In the OTD app, open the **Pen Settings** tab.
2. Under **Pen Buttons**, find the list of buttons: **Pen Binding 1**, **Pen Binding 2**, and so on. Your pen determines how many appear.
3. Each one shows what it is set to. Out of the box, **Pen Binding 1** shows `Adaptive Binding: (Binding: Button 1)`, **Pen Binding 2** shows `Adaptive Binding: (Binding: Button 2)`, and so on.
4. Click that text to change it in the **Binding Editor**.
5. Click the **...** button beside it to open the **Advanced Binding Editor**, which has a **Type** dropdown that lists every kind of setting OTD offers.
   * Since OTD `v0.6.8`, you can resize this window. If you change the **Type** and then change it back, your earlier settings for that type come back.

After any change, click **Apply**, then click **Save**. The install guides explain what those two buttons do.

## Notes assigning buttons to hotkeys

* The keys are pressed when you press the pen button, and released when you release it.
* That makes a key that an app uses while it is held work the way you would expect. For example, a button set to `Space` pans the canvas in many apps while you hold the button and drag.

See [Pen buttons](https://docs.sevenpens.com/drawtab/guides/pens/pen-buttons) for common choices for assigning hotkeys.

## Related topics

* [Install OpenTabletDriver on Windows](otd-windows-install.md)
* [Install OpenTabletDriver on macOS](otd-macos-install.md)
* [Pen buttons](https://docs.sevenpens.com/drawtab/guides/pens/pen-buttons)
* [Configure tablet buttons with OpenTabletDriver](otd-tablet-buttons.md)
* [Notes on OpenTabletDriver](otd-notes.md)
* [Windows Pen & Windows Ink settings](https://docs.sevenpens.com/drawtab/guides/platforms/windows/windows-pen-and-windows-ink-settings)
