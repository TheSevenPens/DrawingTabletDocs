# Pen display refresh rate

## Overview

The vast majority of pen displays top out at 60Hz. Only a handful of drawing tablets support higher refresh rates such as 90Hz, 120Hz, or 144Hz.

## Notes on high refresh rates

Just because a pen display supports a high refresh rate does not necessarily mean you'll be able to get that refresh rate in practice:

* The port on the tablet must support the high refresh rate.
* The cable transmitting the video signal must have enough bandwidth for that resolution and refresh rate.
* The port and GPU on the computer must support it.
* You may also need to manually select the higher refresh rate in **Windows Display Settings** or **macOS System Settings > Displays** (operating systems often default to 60Hz).

High resolution combined with a high refresh rate (such as 4K at 120Hz) requires significant video bandwidth. On some USB-C connections, USB 3 data lanes share the cable with DisplayPort Alt Mode, cutting available video bandwidth in half - whereas a dedicated HDMI 2.1 or DisplayPort cable dedicates its full bandwidth to video.

Here's a real-world example of someone who had a 120Hz pen display:

* He COULD NOT get 120Hz over a Thunderbolt / USB-C cable attached to his M3 MacBook Pro.
* He COULD get 120Hz using an HDMI cable attached to his M3 MacBook Pro.

## Drawing tablets that support high refresh rates

As of Feb 2026, only a few drawing tablets support high refresh rates:

| Brand | Name and Model ID            | Type                    | Year | Refresh Rate (Hz) |
| ----- | ---------------------------- | ----------------------- | ---- | ----------------- |
| WACOM | Cintiq Pro 17 (DTH-172)      | Pen display             | 2023 | 120               |
| WACOM | Cintiq Pro 22 (DTH-227)      | Pen display             | 2023 | 120               |
| WACOM | Cintiq Pro 27 (DTH-271)      | Pen display             | 2022 | 120               |
| HUION | Kamvas Pro 27 144Hz (GT2702) | Pen display             | 2025 | 144               |
| HUION | Kamvas 22 GEN3 (GS2203)      | Pen display             | 2026 | 90                |
| WACOM | MovinkPad 11 (DTH-A116)      | Standalone Android tab  | 2025 | 90                |
| WACOM | MovinkPad Pro 14 (DTH-A140)  | Standalone Android tab  | 2025 | 120               |

## Effects of higher refresh rates

### Pointer lag improvements

Higher refresh rates slightly improve [pointer lag](../../core/pointer-lag.md) and make canvas motion feel smoother.

Going from 60Hz (16.7 ms per frame) to 120Hz (8.3 ms per frame) cuts about 8 ms of display frame time. In my own testing of several high-refresh-rate pen displays, compared to a 60Hz pen display, a 120Hz refresh rate visually seems to reduce pointer lag by maybe 10% to 20% to my eyes. That's because total pointer lag is still driven by other latencies in the pipeline (digitizer polling, driver processing, and drawing app rendering/smoothing).

### Increased heat and power usage

With pen displays, I've noticed a clear pattern of warmer screens when higher refresh rates are used. They are never "hot," but they can feel noticeably warmer than usual, which some people might not enjoy.



