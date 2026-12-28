# Firmware hacking

## Overview

{% hint style="danger" %}
<mark style="color:orange;">**WARNING: I DO NOT RECOMMEND TRYING TO MODIFY THE FIRMWARE OF YOUR TABLET.**</mark>

<mark style="color:orange;">Don't do it.</mark>
{% endhint %}

## Timeline

For a very long time, some people have wanted to modify the firmware of tablets to modify their behavior. And for a long time attempts to modify the firmware have ended up in bricked tablets.

In <mark style="color:orange;">September</mark> 2026 we saw significant developments in this area that have made firmware modifications possible and vastly reduced the chances of bricking the device.

## <mark style="color:orange;">Firmware hacking for osu! players</mark>

<mark style="color:orange;">Primarily, the audience for custom firmware is the osu! community, where players have long wanted much higher tablet report rates. Several thousand people have successfully modified their firmware to achieve higher report rates, and this is where custom firmware has been most practical so far.</mark>

<mark style="color:orange;">In addition to higher report rates (up to 700–1000 Hz depending on the tablet and project), custom firmware can also disable built-in hardware smoothing to lower latency. Because osu! does not rely on pressure sensitivity or tilt—at most, some players only need basic pen-tip click detection—the trade-offs of current custom firmware are often acceptable for osu! players willing to accept the risks.</mark>

<mark style="color:orange;">More here: [Ultra-high report rates](../advanced/ultra-high-report-rates.md) and [osu! recommendations](../../recs/scenario-recs/osu-recs.md).</mark>

## <mark style="color:orange;">Firmware hacking for artists</mark>

<mark style="color:orange;">For artists, current custom firmware is not yet helpful. While the modifications can raise the position report rate, pressure does not work as well—pressure reporting is often degraded, reduced, or disabled—and features such as tilt or wireless connectivity may also be lost.</mark>

<mark style="color:orange;">For now, artists will have to be content with the stock firmware in their tablets.</mark>

## <mark style="color:orange;">Firmware hacking projects</mark>

<mark style="color:orange;">Currently there are several groups working on modifying existing tablet firmware—and in some cases writing entirely new custom firmware.</mark>

<mark style="color:orange;">Two of the most prominent projects focus on Wacom pen tablets and provide browser-based (Chromium / WebUSB) flashing tools:</mark>

* <mark style="color:orange;">**Shavit (`tabletvit`)** — [files.shav.it/osu/tablet/](https://files.shav.it/osu/tablet/) ([beta](https://files.shav.it/osu/tablet_beta/))</mark>
  * <mark style="color:orange;">Provides **1000 Hz custom firmware**, hardware smoothing removal, motion sync, and live controls for report rate, pressure, and smoothing.</mark>
  * <mark style="color:orange;">Supports custom firmware for select Wacom models including the Intuos Pro 2025 (`PTK-x70`, with both temporary and persistent modes), One by Wacom (`CTL-x72`), Intuos (`CTL/CTH-x80`, `CTL/CTH-x90`, `CTL-x100/WL`), and Wacom One (`CTC-x110WL` on beta, disabling Bluetooth).</mark>
  * <mark style="color:orange;">Also offers non-flashing toggles to disable built-in hardware smoothing on stock firmware for those models plus the Intuos Pro 2017 (`PTH-x60`).</mark>
* <mark style="color:orange;">**Starry (`xstarry`)** — [xstarry.dev/firmware](https://xstarry.dev/firmware)</mark>
  * <mark style="color:orange;">One of the earliest projects to spark the September 2026 wave of Wacom custom firmware, offering broad Wacom model support.</mark>
  * <mark style="color:orange;">Provides stepped polling-rate tiers up to **700 Hz** (such as 200 / 300 / 600 / 700 Hz) with options to revert to stock firmware. Higher tiers involve trade-offs on some models (for example, 700 Hz can drop pen-tip click support while 600 Hz retains it).</mark>

<mark style="color:orange;">Community members have also created custom firmware projects for a few non-Wacom budget tablets (such as the Gaomon S620, Huion H420X, and XP-Pen Deco 01 V3), though support and stability vary widely by model.</mark>

## Resources

* [https://tablets.tokken.pl/](https://tablets.tokken.pl/)

## <mark style="color:orange;">Related</mark>

* <mark style="color:orange;">[Firmware](../advanced/firmware.md)</mark>
* <mark style="color:orange;">[Ultra-high report rates](../advanced/ultra-high-report-rates.md)</mark>
* <mark style="color:orange;">[Using a drawing tablet with osu!](../gaming/using-drawtabs-with-osu.md)</mark>
* <mark style="color:orange;">[osu! recommendations](../../recs/scenario-recs/osu-recs.md)</mark>
