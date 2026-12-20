# Matching colors across displays

{% hint style="info" %}
For more general information about tweaking the color of your pen display, see [Calibrating color](calibrating-color.md).
{% endhint %}

## Overview

People often get a new pen display and find its colors differ from their monitor, laptop screen, or phone. Users naturally want them to look exactly the same.

Let me set expectations before you get frustrated: in most cases, two displays will not look identical in color and brightness - they will usually look noticeably different. Too many hardware and environmental factors exist to make an exact visual match realistic. Aim to make your pen display close enough and consistent enough for your work.

## Why don't displays look the same?

* **Different color gamuts and OS color management:** Many modern pen displays advertise wide color gamuts (such as Display P3, or marketing figures like "140% sRGB" - which measure relative gamut area/volume rather than guaranteeing 100% sRGB coverage). Next to a standard sRGB monitor, unmanaged sRGB content sent straight to a wide-gamut display can look noticeably oversaturated. This is mainly a Windows issue because macOS color-manages the entire desktop, whereas Windows only offers system-wide Auto Color Management on supported hardware. See [Clamping wide-gamut displays to sRGB](clamping-to-srgb.md).
* **Different panel technologies and light spectra:** IPS LCD, quantum-dot LCD (QLED), and OLED panels produce light using different mixes of wavelengths. Even after calibration, two panels with different light spectra can still look slightly different to human eyes.
* **Different contrast and black levels:** An OLED screen (such as a Wacom Movink 13 or OLED laptop) produces true blacks, while an IPS LCD has a glowing backlight behind dark tones. Shadows and dark values will never look identical between OLED and IPS panels regardless of calibration.
* **Different factory white points and brightness:** Out of the box, one display may be tuned cooler (bluer, e.g., 7500 K) while another is warmer (e.g., D65, about 6500 K), and brightness levels often don't match.
* **Different surface treatments:** Anti-glare films and etched glass scatter ambient light, which slightly softens blacks and contrast compared to glossy phone or tablet screens.
* **Viewing angles and desk lighting:** Pen displays sit tilted low on a desk while desktop monitors sit upright at eye level, so they catch room light differently and are viewed from different angles (IPS panels also shift slightly in contrast when viewed off-axis).

## Getting a fair comparison first

Before tweaking settings, do a quick sanity check:

1. Open the same sRGB-tagged artwork in a **color-managed** app on both screens.
2. Turn off adaptive color features (Windows Night Light, macOS True Tone / Night Shift, or dynamic contrast modes).
3. Match the white brightness of both displays by eye under the same room lighting.

To get two displays looking genuinely close, both need to fully cover the same target gamut (for example, sRGB), both need to be calibrated to the same white point, gamma, and brightness (ideally with a colorimeter, which creates an ICC profile describing each display to color-managed apps), and you need to view your work in a color-managed app.

## Options for tweaking the color

* [Calibrating color](calibrating-color.md)
* [Clamping wide-gamut displays to sRGB](clamping-to-srgb.md)
