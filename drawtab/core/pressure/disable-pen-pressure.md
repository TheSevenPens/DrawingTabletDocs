# Disabling pen pressure

## Overview

A pressure-aware brush can use the pressure values sent from your tablet and driver to vary stroke width or opacity, while contact/tip-switch input (usually tied to a pressure threshold) tells the operating system that a "click" or "drag" is happening.

There are several options you can pursue depending on which tablet you have and what you want to accomplish.

## The need for turning off pressure

People usually mean one of two different things when they ask how to "turn off pressure":

* **Disable pressure variation (keep drawing/clicking):** You still want the pen tip to click and draw normally, just with a constant stroke width and opacity instead of varying with pressure.
* **Disable tip clicking/drawing completely:** You want to draw or click ONLY when you press a button on the pen (for example, when using the pen as a mouse replacement or if hovering is tiring). For this, you need to disable the pen tip itself in the driver - make sure another pen button is mapped to left-click first! See [Hold a button to draw](../../guides/customizing/hold-a-button-to-draw.md) and [Controlling pen tip behavior](../../guides/customizing/controlling-pen-tip-behavior.md).

## Option 1 - Disable pressure in your drawing app (easiest for uniform strokes)

If you still want to draw with the pen tip but want uniform strokes without pressure variation, changing it in your app is the least invasive option:

* **Brush settings:** Most drawing apps let you turn off pressure sensitivity for width or opacity on individual brushes (for example, in **Photoshop**, open **Brush Settings** and set **Shape Dynamics > Size Jitter > Control** and **Transfer > Opacity/Flow Jitter > Control** to **Off**, and make sure the toolbar's pressure override buttons are turned off; Clip Studio Paint and Krita have similar per-brush settings).
* **Global app toggles:** In **Krita**, you can toggle the **Use Pen Pressure** button in the top toolbar (add it via **Settings > Configure Toolbars** if it isn't visible).

## Option 2 - Turn off pressure or tip input in the tablet driver

**Some** tablet drivers let you disable pressure variation or disable the pen tip entirely (exact menu labels can vary by driver version and OS).

### XP-Pen (disables pressure variation)

XP-Pen drivers let you turn off pressure variation while still allowing the pen tip to click and draw:

* Launch the XP-Pen driver (called **PenTablet**).
* Click on the gear icon.
* Check the **Disable pressure** checkbox.

<div align="left"><figure><img src="../../.gitbook/assets/disable-pen-pressure-2.png" alt="XP-Pen driver settings showing the Disable pressure checkbox" width="563"><figcaption></figcaption></figure></div>

### Huion (disables tip click and drawing)

* Launch the **HuionTablet** app.
* Navigate to **Digital Pen > Pressure Sensitivity Adjustment** (or **Pen Nib Activity**).
* Change the tip setting from **Valid** to **Invalid**.
* This keeps cursor hover movement working while preventing the pen tip from clicking, drawing, and registering pressure.

### Wacom (disables tip click and drawing)

* Open **Wacom Center** (or **Wacom Tablet Properties**).
* Select your pen and find the **Tip** button assignment.
* Change it from **Click** to **Disabled**. This stops the pen tip from clicking or drawing, while still letting you use a side button to click.

### OpenTabletDriver

* By default on Windows, OpenTabletDriver's **Absolute Mode** already does not send pen pressure to drawing apps (pressure only activates if you enable a Windows Ink / VMulti plugin or **Artist Mode** on Linux).
* To stop the pen tip from clicking altogether, unbind the tip action in the pen bindings tab.

## Option 3 - Use a flat pressure curve

In some tablet drivers and drawing apps, you can flatten the pressure curve so that any pen contact outputs a constant **nonzero** pressure value (while keeping pen-up at 0 so the pen still lifts properly). See [Pressure curves](pressure-curves/README.md).

<figure><img src="../../.gitbook/assets/disable-pen-pressure-1.png" alt="Example of a flat pressure curve outputting constant pressure"><figcaption></figcaption></figure>

This still lets you draw and click normally, while keeping the reported pressure constant.
