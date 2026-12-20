# Pen display refresh rate

## Overview

The vast majority of pen displays top out at 60Hz. A growing minority of drawing tablets support higher refresh rates such as 90Hz, 120Hz, 144Hz, or 165Hz. (Pen displays generally do not support variable refresh rate technologies like G-Sync or FreeSync.)

## Notes on high refresh rates

Just because a pen display supports a high refresh rate does not necessarily mean you'll be able to get that refresh rate in practice:

* The port on the tablet must support the high refresh rate.
* The cable transmitting the video signal must have enough bandwidth for that resolution, color depth, and refresh rate.
* The port and GPU on the computer must support it (including Display Stream Compression / DSC if required at 4K 120Hz+).
* You may also need to manually select the higher refresh rate in **Windows Settings > System > Display > Advanced display > Choose a refresh rate** or **macOS System Settings > Displays** (operating systems often default to 60Hz).

High resolution combined with a high refresh rate (such as 4K at 120Hz) requires significant video bandwidth. On conventional USB-C DisplayPort Alt Mode connections, if the cable also carries USB 3 data (for example, to a built-in USB hub or card reader on the tablet), DP Alt Mode drops from 4 video lanes to 2, cutting available video bandwidth in half (USB 2.0 pen data alone does not require this tradeoff, and Thunderbolt/USB4 tunneling works differently). A dedicated DisplayPort or HDMI 2.1 cable dedicates its full bandwidth to video - though HDMI 2.1 only helps if **both** the computer port and the tablet port support HDMI 2.1 (HDMI 2.0 typically tops out at 4K 60Hz without compression). See [USB-C DisplayPort Alt Mode](usbc-dp-alt-mode.md).

Here is a real-world observation from someone using a 120Hz pen display with an M3 MacBook Pro:

* Over a Thunderbolt / USB-C cable, they could not select 120Hz.
* Over an HDMI cable connected to the same M3 MacBook Pro, 120Hz worked.

## Drawing tablets that support high refresh rates

Below are modern (90Hz and higher) pen displays and dedicated drawing-tablet-brand Android standalones tracked in DrawTabData as of December 2026. For the latest live list (including Apple iPad Pro models at 120Hz and Samsung Galaxy Tab S models at 90Hz to 120Hz), check the [DrawTabData Explorer](https://thesevenpens.github.io/DrawTabDataExplorer/).

| Brand  | Name and Model ID                  | Type                   | Year | Maximum panel refresh rate (Hz) |
| ------ | ---------------------------------- | ---------------------- | ---- | ------------------------------- |
| XP-Pen | Artist Pro 24 GEN2 165Hz (MD240QH) | Pen display            | 2024 | 165                             |
| Huion  | Kamvas Pro 27 144Hz (GT2702)       | Pen display            | 2025 | 144                             |
| XP-Pen | Artist Pro 27 (Gen 2) (MD270UH)    | Pen display            | 2026 | 120                             |
| Wacom  | Cintiq Pro 17 (DTH-172)            | Pen display            | 2023 | 120                             |
| Wacom  | Cintiq Pro 22 (DTH-227)            | Pen display            | 2023 | 120                             |
| Wacom  | Cintiq Pro 27 (DTH-271)            | Pen display            | 2022 | 120                             |
| Huion  | Kamvas 22 GEN3 (GS2203)            | Pen display            | 2026 | 90                              |
| XP-Pen | Artist Ultra 14 (MD140QH)          | Pen display            | 2026 | 90                              |
| XP-Pen | Magic Pro 13 (MDP1311)             | Standalone Android tab | 2026 | 120                             |
| Wacom  | MovinkPad Pro 14 (DTH-A140)        | Standalone Android tab | 2025 | 120                             |
| Huion  | Kamvas Pad 12 (KP1202)             | Standalone Android tab | 2026 | 90                              |
| Huion  | Kamvas Slate 11 (KT1101)           | Standalone Android tab | 2025 | 90                              |
| Wacom  | MovinkPad 11 (DTH-A116)            | Standalone Android tab | 2025 | 90                              |
| XP-Pen | Magic Note Pad (MNP1095)           | Standalone Android tab | 2025 | 90                              |

Note: For standalone tablets, the panel's internal refresh rate does not guarantee that high refresh rates are supported if you use the tablet as an external pen display.

## Effects of higher refresh rates

### Pointer lag improvements

Higher refresh rates slightly improve [pointer lag](../../core/pointer-lag.md) and make canvas motion feel smoother.

Going from 60Hz (16.7 ms between frames) to 120Hz (8.3 ms between frames) saves roughly 4 to 8 ms of display latency depending on when the input arrives relative to the next screen refresh. In my own testing of several high-refresh-rate pen displays, 120Hz feels noticeably smoother than 60Hz, though it is only a modest reduction in total pointer lag - because most of the remaining lag comes from other parts of the pipeline (digitizer polling, driver processing, and drawing app rendering/smoothing).

### Increased heat and power usage

With the high-refresh-rate pen displays I have tested, I've noticed a clear pattern of warmer screens when higher refresh rates are used (the display's scaler and timing controller have to work harder). None of the units I tested got "hot," but they can feel noticeably warmer than at 60Hz, which some people might not enjoy.



