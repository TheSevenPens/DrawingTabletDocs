# Clamping wide-gamut displays to sRGB

These days many monitors and pen displays support very wide color gamuts (such as Display P3 or Adobe RGB).

While these can look amazing, many people find that they look too intensely saturated - especially reds, purples, and greens. This happens because most everyday content (the web, Windows desktop, games, and non-color-managed apps) is designed for **sRGB**. Without color management, those sRGB colors get stretched across the display's full native gamut.

Often changing saturation levels or brightness won't properly fix this. Instead, there are several ways to clamp or manage the color gamut so sRGB content looks normal.

*Important before you clamp:* Avoid **stacking clamps** or leaving a native wide-gamut ICC profile active after turning on a hardware/GPU sRGB clamp - doing so can double-clamp color-managed artwork and make it look washed out. Match your OS display profile to the active mode (and keep your document's color profile separate from your monitor profile).

## Option 1: Use the display's sRGB emulation mode

Many monitors and pen displays have an "sRGB emulation mode" in their on-screen menu (OSD) that restricts the panel to sRGB.

This is the first option you should try.

A possible downside is that sRGB mode on some displays reduces brightness or locks out brightness and color temperature controls. If you use a color-managed app, make sure Windows or macOS isn't still applying a wide-gamut ICC profile on top of sRGB mode. If sRGB mode doesn't work for you, try one of the options below.

## Option 2: Use OS-level color management

### Windows 11 (Auto Color Management)

Windows 11 includes built-in system-level color management (**Auto Color Management / ACM**) for SDR displays (when **HDR is turned off**):

* Open **Settings > System > Display**.
* Select your display, then open **Color profile** (Windows 11 24H2 and later) or **Advanced display** (earlier Windows 11 builds).
* If supported on your setup, turn on **Automatically manage color for apps**.

This treats unmanaged SDR apps as sRGB while still letting color-aware apps use wider gamuts. (Note: some traditional ICC-based creative apps may need **Use legacy display ICC color management** enabled under the app's *Properties > Compatibility* tab to access the full gamut.)

**Hardware and driver requirements:** Simply running Windows 11 does not guarantee the toggle will appear. Microsoft requires a WDDM 3.0+ graphics driver and supported GPUs: AMD RX 400 series or newer / Ryzen with Radeon graphics, **Intel 12th-gen (Alder Lake) or newer** / DG1, or NVIDIA GTX 10-series or newer. Older Intel laptops won't see the toggle.

*Note on calibration:* Follow your calibration software's Windows 11 instructions - many colorimeter tools require turning **Automatically manage color for apps** off while calibrating.

### macOS

macOS manages color system-wide through ColorSync, so color-managed apps normally map sRGB content accurately on wide-gamut displays without needing GPU clamping (though some games and untagged apps may still look oversaturated). Make sure an appropriate display profile or reference mode is selected in **System Settings > Displays**.

## Option 3: Use the GPU to clamp the gamut to sRGB (Windows)

If you're on Windows 10, on hardware that doesn't support Windows 11 ACM, or prefer not to use ACM, you can clamp SDR output at the GPU level.

Keep in mind that display-level and GPU-level clamping restrict the *entire* screen to sRGB. If you intentionally work in a wider gamut (such as Display P3 or Adobe RGB) inside a color-managed app like Photoshop or Krita, turn clamping off (and restore your native display profile) while doing that work.

*Note on EDID:* Windows ACM, the AMD workaround, and `novideo_srgb` all rely on **EDID** (the display's built-in description of its capabilities and color primaries). Some budget pen displays ship with inaccurate or generic EDID data, which can leave colors slightly off - if that happens, use an ICC profile measured with a colorimeter instead.

### AMD GPUs

This is a driver-dependent workaround (menu locations can vary between Adrenalin versions, and it may shift white point slightly on some displays):

* Launch **AMD Software: Adrenalin Edition**
* Click **Settings**
* Click **Display**
* Enable **Custom Color**
* Disable **Color Temperature Control**

### NVIDIA GPUs

You can use the third-party **novideo\_srgb** utility (for SDR use), which clamps the selected display using its EDID primaries or an ICC profile you supply:

* Download **release.zip** from here: [https://github.com/ledoge/novideo\_srgb/releases](https://github.com/ledoge/novideo_srgb/releases)
* Extract the files in **release.zip**
* Launch **novideo\_srgb.exe**
* Select the intended display and check **Clamped** (recheck after GPU driver updates)

### Intel GPUs

There is no equivalent Intel driver toggle for sRGB clamping - Intel users should use **Windows 11 Auto Color Management** (on 12th-gen or newer) or the display's built-in **sRGB emulation mode**.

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

