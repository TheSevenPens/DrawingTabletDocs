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

## Notes on HiDPI

This is my best understanding of how high DPI scaling works. I am not an expert on this topic, so if I need to make any corrections, please let me know.

**Things look good if you are using exactly 2x high DPI** - An example here would be that your monitor has a 4K 3840 by 2160 native resolution, and then you pick the resolution option called "looks like 1920 by 1080" in macOS. The result of this choice will be that you will get no downsampling, so everything should look crisp.

**When you can't match exactly 2x high DPI, you'll see a bit of blur** - So let's suppose you have a 1440p panel (2560 by 1440 native resolution), and with HiDPI enabled you select "looks like 1920 by 1080" as the resolution choice. Then what will happen is your desktop will be rendered at 4K (3840 by 2160) and then downsampled to the 1440p native resolution. The net effect is you will get a little bit of blur. And I believe this also slightly requires more GPU processing as well.

## Things to try

1. **Check macOS Display Settings first:**&#x20;
   1. Open **System Settings > Displays**
   2. Select your pen display, and toggle **Show all resolutions** if available.&#x20;
   3. If you have a **4K pen display** (such as a Cintiq Pro 24/27 or Kamvas Pro 24 4K), macOS offers native HiDPI "looks like" options out of the box and you usually don't need third-party tools.
2. **Try macOS font smoothing** - Under **System Settings > Appearance**, check whether font smoothing helps slightly thicken text on 1x displays.
3. **Use BetterDisplay (for 1080p / 1440p panels):**&#x20;
   1. For 1080p and 1440p external displays, macOS often hides HiDPI scaled options out of the box.
   2. **BetterDisplay** (free for basic HiDPI/resolution switching, with paid Pro features for advanced virtual displays) can unlock HiDPI scaled modes - see the [BetterDisplay HiDPI setup guide](https://github.com/waydabber/BetterDisplay/wiki/Fully-scalable-HiDPI-desktop).&#x20;
   3. Personally, I use BetterDisplay, and I'm really happy with how it improves the way things look on external monitors with macOS.
   4. NOTE: If you're looking around the internet, you may find some workarounds that are no longer relevant because the workarounds that are documented may only work for older Intel Macs from the past.

## Video

Video walkthrough on fixing fuzzy text on macOS external displays:

{% embed url="https://www.youtube.com/watch?v=1z6SU-eyYQE" %}
