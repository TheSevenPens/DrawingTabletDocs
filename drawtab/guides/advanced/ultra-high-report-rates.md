# Ultra-high report rates

## Current state-of-the-art

A typical modern tablet has a report rate of 200Hz to 250Hz for pen reports. More here: [Tablet reports](tablet-reports.md)

As of November 2026, the highest pen report rate seen in drawing tablets is 300 Hz. This specific report rate is achieved with a Wacom Intuos Pro 2025 pen tablet (PTK-x70 series).

<figure><img src="../../.gitbook/assets/image (73).png" alt=""><figcaption></figcaption></figure>

The diagram below will help you visualize and compare these rates.

<figure><img src="../../.gitbook/assets/image (75).png" alt=""><figcaption></figcaption></figure>

### The motivation for higher report rates

For artists the motivation is simple: much higher report rates are expected to:

* make strokes look less segmented especially as you draw a very fast stroke
* smooth out quick pressure transitions - especially at the beginning and ending of a stroke

For example "shoelacing" appears as a stroke ends and the pen is moving fast and moves through a wide pressure range. This should be improved with a much higher refresh rate.

<figure><img src="../../.gitbook/assets/image (74).png" alt="" width="188"><figcaption></figcaption></figure>

Gamers who use mice have been used to mice that have a report rate on the order of 500, 1000, 4000, or 8000 Hertz. So for those players that like to use a drawing tablet to play a game like **osu!**, you can understand there's a natural motivation to have their drawing tablets perform as well as a mouse.

A higher report rate should also provide an improvement to pointer lag and make drawing feel a little more responsive. For example moving from a 200Hz report which delivers a report every 5 ms to a 1000Hz report rate means the tablet delivers a report every 1 ms. More here: [Pointer lag](../../core/pointer-lag.md).

### Are higher report rates possible?

Yes.

People have wanted higher report rates for a very long time but no one's ever been able to achieve these higher report rates beyond what a manufacturer provides.

In late 2026, tablet experts and enthusiasts began modifying drawing-tablet firmware <mark style="color:orange;">(see [Firmware hacking](../customizing/firmware-hacking.md))</mark>. They produced patches with report rates of 500 Hz, 700 Hz, and slightly above 1,000 Hz.

I've tested this firmware out and can confirm that they have indeed achieved these ultra high report rates.

### Are higher report rates useful?

It depends on what you want to do.

* For gamers - especially osu! players: YES.
* For artists - not yet.

## Benefits for osu! players

The firmware-hacking community initially explored high report rates to play a game called osu!. Players often use drawing tablets for osu! and an ultra-high report rate can benefit serious players. <mark style="color:orange;">More here: [Using a drawing tablet with osu!](../gaming/using-drawtabs-with-osu.md) and [osu! recommendations](../../recs/scenario-recs/osu-recs.md).</mark>

However, you must keep in mind that playing this game has different priorities than drawing. For example, an osu! player does not need pressure or tilt sensitivity. The game does not use those pen capabilities.

{% hint style="info" %}
Some osu! players do use the pen tip - but they are not interested in pressure sensitivity - just detection that ANY pressure is used - i.e. that they "clicked"
{% endhint %}

## Limiting factors for artists

There is a practical limit to the data a pen can send to the tablet. I think of this limit as a "budget" that depends on the energy the tablet can deliver to the pen and the data the pen can reliably transmit.

So far, it seems that getting pressure to reported at these higher refresh rates is still difficult. While the report rate can be 1000Hz, the pressure is not being updated with every report.

In fact in my initial testing, LESS pressure data was being reported at 1000Hz and the strokes actually looked WORSE than before. Strokes looked "blobby" and not smooth.

Based on current testing, these higher report rates are not yet helpful for artists. This needs further investigation.

## Upper limit to artistic improvement

Even if the pen supplies all desired data at very high report rates, strokes may not improve based on what an artist sees.

**Any improvements may not be obvious**

Modern creative applications perform substantial work to render good-looking smooth strokes. Increasing the report rate might not make strokes look better in practice. This area needs further investigation.

**Inherent limitations to pen data**

Drawing tablets are incredibly precise. They are capable of sensing very very tiny changes in pen position. See: [Digitizer vs screen coordinates](../../core/digitizer-vs-screen-coordinates.md)

Drawing tablet EMR pens are capable of distinguishing between many pressure levels. Modern EMR pens support at least 8000 levels of pressure - which is well above what I think artists need or are capable of noticing.

However, tilt is NOT as sensitive as pressure. Drawing tablets can (as far as I have seen) only sense tilt in whole degrees. So instead of thousands of levels of tilt altitude - we have about 128 (roughly +/- 60 whole degrees). And for tilt azimuth only 360 whole degrees.

Ultra-high report rates will not make tilt work better.

## Dangers

Achieving these high report rates involves patching a drawing tablet's firmware.

No drawing-tablet brand explicitly supports third party patches to their firmware. The only firmware changes they support are ones they themselves provide with their official firmware update software.

Doing so has several potential problems and risks:

* No drawing-tablet manufacturer will support you if you use modified firmware.
* It likely violates the end-user license agreement you accepted.
* Creating or using modified firmware may infringe the manufacturer's intellectual property rights.
* Installing modified firmware may temporarily or permanently brick your drawing tablet.

For these reasons, I do not recommend that a non-technical user modify their drawing tablet's firmware.

Perhaps, in the future, enough experience will make modified firmware safer to try. For now, I do not recommend using modified firmware on your drawing tablet.
