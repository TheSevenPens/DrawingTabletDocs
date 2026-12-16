# Using tilt in apps

## Overview

Almost every drawing tablet sends pen tilt to the computer. Whether tilt *does* anything depends on your app and on the brush you're using.

Tilt is two angles. For the background, see [Pen tilt](../../core/tilt/).

* **Elevation** (also called altitude): how far the pen leans over.
* **Azimuth** (also called direction or bearing): which way it leans.

Typical uses:

| Use | Angle | Effect |
| --- | ----- | ------ |
| Shading like a pencil on its side | Elevation → size | Leaning the pen over makes the stroke wider |
| Calligraphy or flat-nib pens | Azimuth → angle | The direction you lean turns the brush tip |
| Soft edges | Elevation → opacity or flow | Leaning over lightens the stroke |

## Before you start

If tilt does nothing at all, check these first:

1. **Does your tablet support tilt?** Some models don't, most notably Wacom's consumer tablets. See the list in [Pen tilt](../../core/tilt/#which-tablets-support-tilt).
2. **Is the tablet driver installed?** You usually need it for tilt.
3. **Is tilt turned off in the driver?** Some drivers can switch tilt off, for example XP-Pen. See [Turning tilt off in the driver](#in-the-driver).
4. **Does the brush use tilt?** Most brushes ignore tilt until you set them up. Pencil-type brushes are the most likely to use it by default. Note-taking apps such as OneNote usually ignore tilt altogether.
5. **Use a brush tip that isn't round.** A round tip looks the same at every angle, so you can't see azimuth working.

## What each app calls tilt

| App | Elevation | Azimuth | Notes |
| --- | --------- | ------- | ----- |
| Krita | Tilt elevation | Tilt direction | Also has raw **X-Tilt** and **Y-Tilt** sensors. **Drawing angle** is stroke direction, not tilt. |
| Clip Studio Paint | Tilt | Direction of pen | In **Angle dynamics**, **Direction of pen** is tilt azimuth; **Pen tilt** is actually barrel rotation (twist). |
| Photoshop | Pen Tilt | Pen Tilt | Single **Pen Tilt** option acts as elevation for size and roundness, and as azimuth for angle. |
| Illustrator | Tilt | Bearing | Calligraphic brushes only. **Rotation** in the same menu is barrel rotation, not tilt. |
| Affinity (Photo / Designer) | Tilt | Angle | In brush **Dynamics**: **Tilt** is 0–90° (elevation), **Angle** is 0–360° (azimuth), **Rotation** is barrel rotation, and **Direction** is stroke direction. |
| Rebelle | Tip Tilt | Pen Tilt | **Tip Tilt** lives under **Stroke**; **Pen Tilt** lives under **Shape & Grain** / **Shape & Bristles → Rotation**. **Pen Rotation** is barrel rotation. |

## Krita

1. Open the **Brush Editor** (`F5`).
2. Pick the property tilt should control, for example **Size**, **Opacity**, or **Rotation**.
3. Check **Enable Pen Settings**.
4. Uncheck **Pressure** (temporarily, so you can see tilt by itself) and check **Tilt elevation** (for size or opacity) or **Tilt direction** (for rotation).
5. Adjust the curve if you want to. A curve that rises steeply near the end means tilt only kicks in when you lean the pen well over.

{% hint style="info" %}
**Drawing angle** is not tilt. It follows the direction of your stroke, not the pen.
{% endhint %}

## Clip Studio Paint

1. Pick a brush (the **Calligraphy** brush is a good one to test with) and open **Sub Tool Detail** (click the wrench icon in **Tool Property**).
2. Next to **Brush Size**, click the dynamics button (the small icon at the right end of the slider).
3. In **Brush Size Dynamics**, uncheck everything and check **Tilt**.
4. Draw a stroke while slowly leaning the pen over. The stroke should get wider.

For tilt direction (azimuth):

1. In **Sub Tool Detail**, go to **Brush tip → Angle** and click its dynamics button.
2. In **Angle dynamics**, select **Direction of pen**.

{% hint style="info" %}
In Clip Studio Paint's **Angle dynamics** menu, **Direction of pen** follows tilt azimuth. The option labeled **Pen tilt** tracks **barrel rotation** (twisting the stylus), and **Direction of line** follows the stroke direction.
{% endhint %}

## Photoshop

1. Open **Window → Brush Settings**.
2. Check **Shape Dynamics** and select it.
3. Under **Size Jitter**, set **Control** to **Pen Tilt**. Use **Tilt Scale** (which scales brush height prior to rotation) to adjust how strongly tilt affects the stroke.
4. For direction (azimuth), set **Angle Jitter → Control** to **Pen Tilt**. For a flatter tip when the pen leans over, set **Roundness Jitter → Control** to **Pen Tilt**.

If a control shows a small warning triangle, Photoshop isn't getting that input from your pen or tablet.

## Illustrator

Tilt works with **Calligraphic** brushes.

1. In the **Brushes** panel, double-click a calligraphic brush.
2. For **Angle**, **Roundness**, or **Size**, change the dropdown from **Fixed** to **Tilt** (elevation) or **Bearing** (azimuth).
3. Set the variation range next to it.

## Affinity (Photo / Designer)

1. Select the **Paint Brush Tool** and double-click a brush in the **Brushes** panel (or click **More** on the context toolbar).
2. Open the **Dynamics** tab.
3. Raise the jitter slider above `0%` for the property you want to control (such as **Size Jitter**, **Flow Jitter**, **Accumulation Jitter**, or **Rotation Jitter**).
4. Set its controller dropdown to **Tilt** (elevation, 0–90°) or **Angle** (azimuth, 0–360°).
5. Optionally click the ramp profile icon next to the dropdown to customize the response curve.

{% hint style="info" %}
In Affinity's **Dynamics** controller list, **Rotation** is barrel rotation (twisting the stylus) and **Direction** follows your stroke direction.
{% endhint %}

## Rebelle

Rebelle splits elevation and azimuth across two tabs in the **Brush Creator** panel:

* **Elevation (size/shading):** Open **Brush Creator → Stroke** and raise **Tip Tilt** (`0–100`). You can choose a curve preset (such as **Large Height** to widen the stroke like a pencil on its side). Enabling **Use Precise Tip Tilt** reduces brush stepping at a small performance cost.
* **Azimuth (brush tip direction):** Open **Brush Creator → Shape & Grain** (for Texture brushes) or **Shape & Bristles** (for Bristle brushes) and set **Rotation** to **Pen Tilt**.

If you want brushes set to **Follow Trajectory** to use your pen's tilt instead, enable **Always use "Pen Tilt / Rotation" instead of "Follow Trajectory" in Brush Creator** under **Preferences → Tools**.

## Turning tilt off

### In the brush

The simplest way. Uncheck tilt for that brush (Krita, Clip Studio Paint), set **Tip Tilt** to `0` (Rebelle), or set its controller back to **Off**, **None**, or **Fixed** (Photoshop, Affinity, Illustrator). Other brushes are unaffected.

### In the driver

Some drivers can stop sending tilt altogether, so no app sees it. XP-Pen's driver has this.

<figure><img src="../../.gitbook/assets/disabling-pen-tilt-1.png" alt="" width="563"><figcaption></figcaption></figure>

If tilt suddenly stopped working everywhere, check this setting first. It may have been turned off.
