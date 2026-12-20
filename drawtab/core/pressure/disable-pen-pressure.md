# Disabling pen pressure

## Overview

Pen pressure information is always sent from the tablet to the tablet driver, then to the operating system, and then to pen-aware applications. This pressure information is used to draw strokes by varying the width or opacity, and it is also used to tell the operating system that a "click" or "drag" is happening.

There are several options you can pursue depending on which tablet you have and what you want to accomplish.

## The need for turning off pressure

People usually mean one of two different things when they ask how to "turn off pressure":

* **Disable tip clicking/drawing completely:** Some people want to draw or click ONLY when they press a button on the pen (for example, when using the pen as a mouse replacement or if hovering is tiring). For this, you need to disable the pen tip itself in the driver. See also [Controlling pen tip behavior](../../guides/customizing/controlling-pen-tip-behavior.md).
* **Disable pressure variation (keep drawing/clicking):** Other people still want the pen tip to click and draw normally, just with a constant stroke width and opacity instead of varying with pressure.

## Option 1 - Turn off pressure or tip input in the tablet driver

**Some** tablet drivers let you disable pressure variation or disable the pen tip entirely.

### XP-Pen (disables pressure variation)

XP-Pen drivers let you turn off pressure variation while still allowing the pen tip to click and draw:

* Launch the XP-Pen driver (called **PenTablet**).
* Click on the gear icon.
* Check the **Disable pressure** checkbox.

<div align="left"><figure><img src="../../.gitbook/assets/disable-pen-pressure-2.png" alt="XP-Pen driver settings showing the Disable pressure checkbox" width="563"><figcaption></figcaption></figure></div>

### Huion (disables tip click and drawing)

* Launch the **HuionTablet** app.
* Navigate to **Digital Pen > Pressure Sensitivity Adjustment**.
* Change the tip setting from **Valid** to **Invalid**.
* This prevents the pen tip from clicking, drawing, and registering pressure.

### Wacom (disables tip click and drawing)

* Open **Wacom Center** (or **Wacom Tablet Properties**).
* Select your pen and find the **Tip** button assignment.
* Change it from **Click** to **Disabled**. This stops the pen tip from clicking or drawing, while still letting you use a side button to click.

### OpenTabletDriver

If you use OpenTabletDriver (popular for osu! and basic pointer use), you can unbind the tip action in the pen bindings tab so touching the tip does not click or draw.

## Option 2 - Disable pressure in your drawing app

If you still want to draw with the pen tip but want uniform strokes without pressure variation:

* **Brush settings:** Most drawing apps (such as Clip Studio Paint, Krita, and Photoshop) let you turn off pressure sensitivity for width or opacity on individual brushes.
* **Global app toggles:** Some apps also have a quick toolbar toggle for pressure (for example, Krita's **Use Pen Pressure** button in the top toolbar, or Photoshop's pressure-for-size and pressure-for-opacity toggles in the brush options bar).

## Option 3 - Use a flat pressure curve

In some tablet drivers and drawing apps, you can completely flatten the pressure curve so that any touch outputs a constant pressure value. See [Pressure curves](pressure-curves/README.md).

<figure><img src="../../.gitbook/assets/disable-pen-pressure-1.png" alt="Example of a flat pressure curve outputting constant pressure"><figcaption></figcaption></figure>

This still lets you draw and click normally, while keeping the reported pressure constant.
