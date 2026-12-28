# Firmware hacking

## Overview

WARNING: I DO NOT RECOMMEND TRYING TO MODIFY THE FIRMWARE OF YOUR TABLET.

Don't do it.

## Timeline

For a very long time, some people have wanted to modify the firmware of tablets to modify their behavior. And for a long time attempts to modify the firmware have ended up in bricked tablets.

In September 2026 we saw significant developments in this area that have made firmware modifications possible and vastly reduced the chances of bricking the device.

## Why are people interested in modifying the firmware?

Primarily the audience is from the osu community. To play osu they have wanted much higher tablet report rates. More here: [Ultra-high report rates](../advanced/ultra-high-report-rates.md).

## Current status

Currently there are several groups working on:

* modifying tablet firmware
* potentially even writing entirely new custom firmware

Several thousand people have successfully modified their firmware to achieve higher report rates.&#x20;

For artists, currently the changes may improve the report rate but pressure does not work as well. So for now, we will have to be content with the stock firmware in our tablets.

## Firmware hacking projects

Two of the most prominent projects focus on Wacom pen tablets and provide browser-based (Chromium / WebUSB) flashing tools:

* **Shavit (`tabletvit`)** — [files.shav.it/osu/tablet/](https://files.shav.it/osu/tablet/) ([beta](https://files.shav.it/osu/tablet_beta/))
  * Provides **1000 Hz custom firmware**, hardware smoothing removal, motion sync, and live controls for report rate, pressure, and smoothing.
  * Supports custom firmware for select Wacom models including the Intuos Pro 2025 (`PTK-x70`, with both temporary and persistent modes), One by Wacom (`CTL-x72`), Intuos (`CTL/CTH-x80`, `CTL/CTH-x90`, `CTL-x100/WL`), and Wacom One (`CTC-x110WL` on beta, disabling Bluetooth).
  * Also offers non-flashing toggles to disable built-in hardware smoothing on stock firmware for those models plus the Intuos Pro 2017 (`PTH-x60`).
* **Starry (`xstarry`)** — [xstarry.dev/firmware](https://xstarry.dev/firmware)
  * One of the earliest projects to spark the September 2026 wave of Wacom custom firmware, offering broad Wacom model support.
  * Provides stepped polling-rate tiers up to **700 Hz** (such as 200 / 300 / 600 / 700 Hz) with options to revert to stock firmware. Higher tiers involve trade-offs on some models (for example, 700 Hz can drop pen-tip click support while 600 Hz retains it).

Community members have also created custom firmware projects for a few non-Wacom budget tablets (such as the Gaomon S620, Huion H420X, and XP-Pen Deco 01 V3), though support and stability vary widely by model.

## Resources

* [https://tablets.tokken.pl/](https://tablets.tokken.pl/)

## Related

* [Firmware](../advanced/firmware.md)
* [Ultra-high report rates](../advanced/ultra-high-report-rates.md)
* [Using a drawing tablet with osu!](../gaming/using-drawtabs-with-osu.md)
* [osu! recommendations](../../recs/scenario-recs/osu-recs.md)
