# Fuzzy text on displays with macOS

## Overview

macOS text rendering can look thin, jagged, or fuzzy by default on certain external monitors and pen displays - especially lower pixel-density (pixels per inch, or PPI) panels below ~180 PPI, such as 1080p (1920x1080) displays (from ~166 PPI at 13.3" down to ~100 PPI at 22") or 22" to 27" 1440p (2560x1440) panels (~133 to ~109 PPI).

For general advice on choosing a pen display resolution and pixel density, see [Choosing the resolution for a pen display](../../../buying/choosing-pendisplay-resolution.md).

## Why text looks bad on macOS

Modern macOS removed traditional subpixel antialiasing (LCD font smoothing) in macOS Mojave (10.14) and is designed around high-DPI ("Retina", typically ~218 to 254 PPI) screens using 2x **HiDPI** scaling.

Two different symptoms often get lumped together as "fuzzy text":

* **Thin or jagged text at native 1x:** On lower-PPI external displays, macOS defaults to 1x (non-HiDPI) grayscale antialiasing, which makes UI text look noticeably thinner and more jagged than on Windows or a built-in MacBook display.
* **Blurry or soft text at non-native scaled resolutions:** If you pick a non-native, non-HiDPI scaled resolution, macOS renders at one size and resamples it to fit the panel, making everything look blurry.

How **HiDPI** scaling works depends on the resolution you pick:

* **Exact 2x HiDPI** (for example, a 4K 3840x2160 pen display showing a "looks like 1920x1080" workspace) maps cleanly to 2x2 physical pixels per point with **no downsampling**, so text looks crisp.
* **Fractional / virtual HiDPI** (for example, a "looks like 2560x1440" workspace on a 4K panel, or enabling HiDPI on a 1080p or 1440p panel) renders internally at 2x and downscales to the panel. This smooths out jagged edges compared to 1x, though it trades a bit of sharpness and GPU work - software cannot add physical pixels to the screen.

## How to improve it

1. **Check macOS Display Settings first:** Open **System Settings > Displays**, select your pen display, and toggle **Show all resolutions** if available. If you have a **4K pen display** (such as a Cintiq Pro 24/27 or Kamvas Pro 24 4K), macOS offers native HiDPI "looks like" options out of the box and you usually don't need third-party tools.
2. **Try macOS font smoothing:** Under **System Settings > Appearance** (or via macOS defaults on newer versions), check whether font smoothing helps slightly thicken text on 1x displays.
3. **Use BetterDisplay (for 1080p / 1440p panels):** For 1080p and 1440p external displays, macOS often hides HiDPI scaled options out of the box (and the older Terminal/plist HiDPI workaround does not work on Apple Silicon Macs). **BetterDisplay** (free for basic HiDPI/resolution switching, with paid Pro features for advanced virtual displays) can unlock HiDPI scaled modes - see the [BetterDisplay HiDPI setup guide](https://github.com/waydabber/BetterDisplay/wiki/Fully-scalable-HiDPI-desktop). Test by comparing the same text at a similar size, check your workspace size and drawing responsiveness, and revert if it looks too soft to your eyes.

## Video

Video walkthrough on fixing fuzzy text on macOS external displays:

{% embed url="https://www.youtube.com/watch?v=1z6SU-eyYQE" %}
