# Fuzzy text on displays with macOS

## Overview

I often see people complaining that text rendered on macOS can look blurry or fuzzy or just bad on external displays. Seems to happen on a particular combination of displays that have lower pixel density. So, for example, less than 200 ppi.

For general advice on choosing a pen display resolution and pixel density, see [Choosing the resolution for a pen display](../../../buying/choosing-pendisplay-resolution.md).

## Situation

Lots of people are used to the way Windows scales how it shows UI on displays and how it anti-aliases text. And macOS does both of those things very differently from the way it works on Windows.

* macOS does not use traditional subpixel anti-aliasing and hasn't since macOS Mojave 10.14.
* macOS is also optimized and designed to work with high DPI displays, often called retina displays, with a PPI of around 250 - and using 2x high DPI scaling.

## Causes

* On low PPI external displays, macOS defaults to using 1x, non-high DPI, grayscale anti-aliasing. And this by itself will tend to make the text not look as nice compared to what you see on Windows or a built-in MacBook display.
* If you selected a non-native scaled resolution in macOS, then macOS renders the screen and resamples it to fit the panel. And this resampling process itself can introduce some amount of blurriness.
* On some HDMI-connected displays, macOS mistakenly treats the monitor or pen display like a TV and outputs a `YPbPr` (YCbCr) color signal instead of `RGB`, which can make text look fuzzy even at native resolution.

## Notes on HiDPI

This is my best understanding of how high DPI scaling works. I am not an expert on this topic, so if I need to make any corrections, please let me know.

**Things look good if you are using exactly 2x high DPI** - An example here would be that your monitor has a 4K 3840 by 2160 native resolution, and then you pick the resolution option called "looks like 1920 by 1080" in macOS. The result of this choice will be that you will get no downsampling, so everything should look crisp.

**When you can't match exactly 2x high DPI, you'll see a bit of blur** - So let's suppose you have a 1440p panel (2560 by 1440 native resolution), and with HiDPI enabled you select "looks like 1920 by 1080" as the resolution choice. Then what will happen is your desktop will be rendered at 4K (3840 by 2160) and then downsampled to the 1440p native resolution. The net effect is you will get a little bit of blur. And I believe this also slightly requires more GPU processing as well.

## Things to try

1. **Check macOS Display Settings first:**&#x20;
   1. Open **System Settings > Displays**.
   2. Select your pen display, and toggle **Show all resolutions** if available. On macOS 15.4 and newer, Apple labels HiDPI options with `(HiDPI)` so you can tell which ones are actually HiDPI vs. regular 1x scaling.
   3. If you have a **4K pen display** (such as a Cintiq Pro 24/27 or Kamvas Pro 24 4K), macOS offers native HiDPI "looks like" options out of the box and you usually don't need third-party tools.
2. **Try adjusting macOS font smoothing** - Apple removed the font smoothing checkbox from System Settings back in macOS Big Sur, so you won't find it in the UI anymore. Instead, you can adjust it in Terminal with `defaults -currentHost write -g AppleFontSmoothing -int 0` (valid values are `0` to `3`, then log out and back in), or use the free **Font Smoothing Adjuster** app. Several people on Reddit (including an XP-Pen 16 user) reported that this alone made their text much crisper.
3. **Use BetterDisplay (for 1080p / 1440p panels):**&#x20;
   1. For 1080p and 1440p external displays, macOS often hides HiDPI scaled options out of the box.
   2. **BetterDisplay** (free for basic HiDPI/resolution switching, with paid Pro features for advanced virtual displays) can unlock HiDPI scaled modes - see the [BetterDisplay HiDPI setup guide](https://github.com/waydabber/BetterDisplay/wiki/Fully-scalable-HiDPI-desktop).&#x20;
   3. If standard HiDPI modes aren't available for your display, BetterDisplay also lets you create a 2x Virtual Display and stream it to your physical screen.
   4. If you do color-critical art work, look for the `"Allow color adjustments"` setting in BetterDisplay and turn it off so it doesn't interfere with color accuracy.
   5. Personally, I use BetterDisplay, and I'm really happy with how it improves the way things look on external monitors with macOS.
   6. NOTE: If you're looking around the internet, you may find some workarounds that are no longer relevant because the workarounds that are documented may only work for older Intel Macs from the past.
4. **Check for HDMI `YPbPr` vs. `RGB`** - If your display is connected over HDMI and text looks extra fuzzy or fringed, macOS may be sending `YPbPr` instead of `RGB`. Try connecting with DisplayPort or USB-C instead, or use BetterDisplay to force `RGB` output.

## Community discussions

Since I'm not a macOS display scaling expert, here are real Reddit threads from people running into fuzzy text on external displays and pen displays, along with what worked (and what didn't) for them.

### Pen displays on macOS

* [**r/XPpen - Artist pro 16 gen 2 blurry and odd looking on Mac**](https://www.reddit.com/r/XPpen/comments/1dkwm99/artist_pro_16_gen_2_blurry_and_odd_looking_on_mac/) 2024-06-21
  * A 16-inch 2560x1600 pen display user ran into blurry text and UI on macOS. Someone recommended BetterDisplay, and both the OP and another commenter came back saying it made Photoshop and Blender look significantly sharper.
* [**r/wacom - Blurry Text on Wacom Cintiq DTK-1660 with MacBook Pro M4**](https://www.reddit.com/r/wacom/comments/1l2vrk3/blurry_text_on_wacom_cintiq_dtk1660_with_macbook/) 2025-06-04
  * Good example of a Cintiq 16 looking crisp on Windows and blurry on an M4 MacBook Pro. A commenter points out that macOS 15.4+ labels resolutions with `(HiDPI)` under `Show all resolutions`.
* [**r/wacom - Wacom Pro 16 on Mac — scaling UI elements independent of resolution?**](https://www.reddit.com/r/wacom/comments/wdtd1z/wacom_pro_16_on_mac_scaling_ui_elements/) 2022-08-01
  * Shows the classic frustration on non-4K pen displays on Mac: lowering the output resolution to make tiny UI elements bigger makes both the UI and your canvas look fuzzy.

### Font smoothing

* [**r/MacOS - Blurry font on external monitors**](https://www.reddit.com/r/MacOS/comments/15hgww8/blurry_font_on_external_monitors/) 2023-08-03
  * Explains why dropping subpixel anti-aliasing in Mojave hit low-PPI external displays hard, and shares the `AppleFontSmoothing` Terminal command. Several people replied that it fixed their 1440p monitors - including someone with an XP-Pen 16 (16:10) display who said text became crisp and clear.
* [**r/MacOS - Mac Mini M2 + Samsung 34" monitor = blurry text**](https://www.reddit.com/r/MacOS/comments/17coao0/mac_mini_m2_samsung_34_monitor_blurry_text/) 2023-10-20
  * Points to the free **Font Smoothing Adjuster** app if you don't want to use Terminal commands.

### BetterDisplay, 1080p/1440p scaling, and realistic expectations

* [**r/MacOS - [GUIDE] How I Fixed Blurry Text & Black Borders on My Apple Silicon Mac's External Monitor**](https://www.reddit.com/r/MacOS/comments/1mq2if5/guide_how_i_fixed_blurry_text_black_borders_on_my/) 2025-08-14
  * Detailed walkthrough of creating a 2x Virtual Display in BetterDisplay and streaming it to a 3440x1440 monitor when normal HiDPI scaling isn't enough.
* [**r/MacOS - How to fix blurry text on external monitor? (M2)**](https://www.reddit.com/r/MacOS/comments/1mcgk7r/how_to_fix_blurry_text_on_external_monitor_m2/) 2025-07-29
  * Common story of someone upgrading from 1080p to 1440p and being surprised that text still looks soft on macOS.
* [**r/MacOS - Mac OS blurry Text, Using Better Display does not help**](https://www.reddit.com/r/MacOS/comments/1as7qdk/mac_os_blurry_text_using_better_display_does_not/) 2024-02-16
  * Good reality check for 1080p displays: software can help, but it can't turn a low-PPI 1080p panel into a MacBook Retina screen.

### HDMI `YPbPr` vs. `RGB`

* [**r/apple - M1 Mac External Display - Fuzzy Fonts & Colors - YPBPR vs RGB**](https://www.reddit.com/r/apple/comments/r6ngw8/m1_mac_external_display_fuzzy_fonts_colors_ypbpr/) 2021-12-01
  * Covers the HDMI `YPbPr` vs. `RGB` issue where macOS treats an external monitor like a TV and makes fonts look fuzzy.

## Videos and references

Video walkthrough from Teoh on Tech on fixing fuzzy text on macOS external displays:

{% embed url="https://www.youtube.com/watch?v=1z6SU-eyYQE" %}

Other helpful videos and articles:

* [How to fix scaling issues / monitor looks unsharp on Mac OS on 1440p / sub-4K](https://www.youtube.com/watch?v=eyckJiws_30) 2024-09-25
  * Walks through BetterDisplay's free HiDPI setup (confirming it keeps working after the 14-day Pro trial) and includes the tip to turn off `"Allow color adjustments"` for color-critical work.
* [Why 1440p portable monitors may be blurry on Mac and how to fix it!](https://www.youtube.com/watch?v=S3CFCmASfGk) 2026-05-05
  * Specifically covers 1440p portable displays on Mac (very similar to 1440p pen displays) and shows the before/after with HiDPI enabled.
* [How to Make Your MacOS External Monitor Look Like a Retina Display](https://www.youtube.com/watch?v=xTy9XJ4AEDg) 2026-05-18
  * Newer 2026 BetterDisplay walkthrough for 1440p and 4K external monitors.
* [Bjango - Mac external displays for designers and developers, part 2](https://bjango.com/articles/macexternaldisplays2/) 2022-04-01
  * The go-to deep dive on why macOS favors ~110 PPI (1x) or ~220 PPI (2x Retina) displays and what actually happens when macOS scales in between.
