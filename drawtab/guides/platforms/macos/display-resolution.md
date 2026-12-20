# Fuzzy text on displays with macOS

## Overview

macOS text rendering can look thin, jagged, or fuzzy by default on certain external monitors and pen displays - especially lower-PPI displays such as 1080p (1920x1080) or 22" to 27" 2.5K (2560x1440) panels.

For general advice on choosing a pen display resolution and pixel density (PPI), see [Choosing the resolution for a pen display](../../../buying/choosing-pendisplay-resolution.md).

## Why text looks fuzzy on macOS

Modern macOS removed traditional subpixel antialiasing (LCD font smoothing) and is designed around high-DPI ("Retina", roughly ~220 PPI) screens using 2x **HiDPI** scaling.

On many non-Retina external pen displays:

* macOS defaults to 1x (non-HiDPI) rendering, which makes UI text look noticeably thinner or blurrier than on Windows or a built-in MacBook display.
* For 1080p and 2.5K (1440p) external displays, macOS often does not expose HiDPI scaled resolution options out of the box.

## How to improve it

1. **Check macOS Display Settings first:** Open **System Settings > Displays**, select your pen display, and check whether a HiDPI scaled resolution is already offered natively.
2. **Use BetterDisplay:** If macOS doesn't offer a HiDPI scaled mode for your pen display, an app called **BetterDisplay** can enable HiDPI scaling (for example, on Apple Silicon Macs). Keep in mind that HiDPI scaling renders at a higher internal resolution and downscales to the panel, so it adds a small amount of GPU overhead and won't look quite as sharp as a native 5K Retina screen - but text is usually dramatically cleaner than 1x non-HiDPI.

## Video

{% embed url="https://www.youtube.com/watch?v=1z6SU-eyYQE" %}
