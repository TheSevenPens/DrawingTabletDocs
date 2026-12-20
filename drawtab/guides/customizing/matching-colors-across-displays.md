# Matching colors across displays

{% hint style="info" %}
For more general information about tweaking the color of your pen display, see [Calibrating color](calibrating-color.md).
{% endhint %}

## Overview

People often get a new pen display and find its colors differ from their monitor, laptop screen, or phone. Users naturally want them to look exactly the same.

Let me set expectations before you get frustrated: in most cases, two displays will not look identical in color and brightness - they will usually look noticeably different. Too many hardware and environmental factors exist to make an exact visual match realistic. Aim to make your pen display close enough and consistent enough for your work.

## Why don't displays look the same?

* **Different color gamuts and color management:** Many modern pen displays have wide color gamuts (such as 140% sRGB or Display P3). Next to a standard sRGB monitor - especially on unmanaged Windows - a wide-gamut pen display will look dramatically more saturated unless you clamp or color-manage it. See [Clamping wide-gamut displays to sRGB](clamping-to-srgb.md).
* **Different panel technologies and light spectra:** IPS LCD, QLED, and OLED panels emit light differently. Even after calibration, two panels with different backlight spectra can still look slightly different to human eyes.
* **Different factory white points and brightness:** Out of the box, one display may be tuned cooler (bluer, e.g., 7500K) while another is warmer (e.g., 6500K / D65), and brightness levels often don't match.
* **Different surface treatments:** Anti-glare films and etched glass scatter ambient light, which slightly softens blacks and contrast compared to glossy phone or tablet screens.
* **Viewing angles and desk lighting:** Pen displays sit tilted low on a desk while desktop monitors sit upright at eye level, so they catch room light differently and are viewed from different angles.

In limited cases, two displays can look very close - both need to cover the same target color gamut (such as sRGB or Display P3) and be calibrated to the same target (white point, gamma, and brightness) using a colorimeter.

## Options for tweaking the color

* [Calibrating color](calibrating-color.md)
* [Clamping wide-gamut displays to sRGB](clamping-to-srgb.md)
