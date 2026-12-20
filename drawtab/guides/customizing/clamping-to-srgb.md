# Clamping wide-gamut displays to sRGB

These days many monitors and pen displays support very wide color gamuts (such as Display P3 or Adobe RGB).

While these can look amazing, many people find that they look too intensely saturated — especially reds, purples, and greens. This happens because most everyday content (the web, Windows desktop, games, and non-color-managed apps) is designed for **sRGB**. Without color management, those sRGB colors get stretched across the display's full native gamut.

Often changing saturation levels or brightness won't properly fix this. Instead, there are several ways to clamp or manage the color gamut so sRGB content looks normal.

## Option 1: Use the display's sRGB emulation mode

Many monitors and pen displays have an "sRGB emulation mode" in their on-screen menu (OSD) that restricts the panel to sRGB.

This is the first option you should try.

A possible downside is that sRGB mode on some displays reduces brightness or locks out brightness and color temperature controls. If that doesn't work for you, try one of the options below.

## Option 2: Use OS-level color management

### Windows 11 (Auto Color Management)

Windows 11 (22H2 and later) includes built-in system-level color management that works across **AMD, NVIDIA, and Intel GPUs** without needing third-party tools:

* Open **Settings > System > Display**.
* Select your display, then open **Color profile** (Windows 11 24H2 and later) or **Advanced display** (earlier Windows 11 builds).
* Turn on **Automatically manage color for apps**.

This clamps unmanaged SDR apps to sRGB while still letting color-aware apps use wider gamuts.

*Note:* If you calibrate your display with a hardware colorimeter, turn **Automatically manage color for apps** off while running the calibration software, as it can interfere with some calibration tools.

### macOS

macOS manages color system-wide through ColorSync, so sRGB content is normally mapped accurately on wide-gamut displays without needing GPU clamping. Make sure an appropriate profile is selected for your display in **System Settings > Displays**.

## Option 3: Use the GPU to clamp the gamut to sRGB (Windows)

If you're on Windows 10 — or prefer not to use Windows 11's Auto Color Management — you can clamp the output at the GPU level.

Keep in mind that display-level and GPU-level clamping restrict the *entire* screen to sRGB. If you intentionally work in a wider gamut (such as Display P3 or Adobe RGB) inside a color-managed app like Photoshop or Krita, turn clamping off while doing that work (or use Windows 11 Auto Color Management instead).

### AMD GPUs

This method relies on the display reporting accurate color primaries via EDID:

* Launch **AMD Software: Adrenalin Edition**
* Click **Settings**
* Click **Display**
* Enable **Custom Color**
* Disable **Color Temperature Control**

### NVIDIA GPUs

You can use the **novideo\_srgb** tool, which clamps the display using its EDID color primaries (or an ICC profile you supply):

* Download the **release.zip** file from here: [https://github.com/ledoge/novideo\_srgb/releases](https://github.com/ledoge/novideo_srgb/releases)
* Extract the files in **release.zip**
* Launch **novideo\_srgb.exe**
* Click **Clamped**

## Related pages

* [Calibrating color](calibrating-color.md)
* [Matching colors across displays](matching-colors-across-displays.md)

## References

* **Taming the Wide Gamut using sRGB Emulation** ([https://pcmonitors.info/articles/taming-the-wide-gamut-using-srgb-emulation/](https://pcmonitors.info/articles/taming-the-wide-gamut-using-srgb-emulation/))
* [**r/Monitors - sRGB clamp - what is it and how can it affect user experience.**](https://www.reddit.com/r/Monitors/comments/qes94q/srgb_clamp_what_is_it_and_how_can_it_affect_user/) 2021-10-24
* [**r/Monitors - sRGB clamp for NVIDIA GPUs**](https://www.reddit.com/r/Monitors/comments/pakpy9/srgb_clamp_for_nvidia_gpus/) 2021-08-24
* **novideo\_srgb** tool ([https://github.com/ledoge/novideo\_srgb](https://github.com/ledoge/novideo_srgb))
* **Blog: Wide Colour Gamut & sRGB Clamp** ([DIGITAL MEAT - Blog: Wide Colour Gamut & sRGB Clamp](https://youtu.be/blcWTkv1bvQ) 2021-10-14)
* **What Is sRGB Emulation Mode And Why Is It Important?** ([https://www.displayninja.com/what-is-srgb-emulation-mode/](https://www.displayninja.com/what-is-srgb-emulation-mode/))

