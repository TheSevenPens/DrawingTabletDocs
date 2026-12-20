# Maximum physical pressure

## Overview

Maximum physical pressure is the force (measured in gram-force, `gf`, with the driver's default linear pressure curve) at which a pen and tablet setup first reports 100% pressure. Note that this is a sensor saturation point, **not** a safe-load rating for the pen.

## Video

If you would prefer to watch, see this video:

{% embed url="https://www.youtube.com/watch?v=H87GUsU6Hh0" %}

## Ranking

<figure><img src="../../.gitbook/assets/image (54).png" alt="Ranking chart of maximum physical pressure in gram-force across drawing tablet pens"><figcaption></figcaption></figure>

## Relationship to pressure range

Maximum physical pressure is the upper end of the pen's pressure range, at the opposite end from [IAF](iaf.md). See also: [Pen pressure](./) and [Pen pressure response](pen-pressure-response.md).

## What happens when physical pressure is more than the maximum

Suppose a physical force of 499 gf makes the pen report just below 100% pressure.

And then at 500 gf, the pen reports 100% pressure. This means 500 gf is the maximum physical pressure.

If the physical force is 501 gf, the pen continues to report 100% pressure. In other words, when the pen reports 100% pressure, you do not know whether it is exactly at its maximum physical pressure. It could be at that value or at any value above it.

## What is a good maximum physical pressure?

In my own benchmarks, you generally want a pen with a comfortably high maximum physical pressure (without needing to chase a specific number - what matters is that a comfortable heavy stroke feels controllable):

* Roughly 350 gf to 500 gf is good.
* Roughly 500 gf to 750 gf is excellent for most people (for reference, in DrawTabData, the Wacom Pro Pen 3 has a median around 626 gf and the Pro Pen 2 around 750 gf).
* Approaching 900 gf makes it hard to reach 100% pressure without pressing very firmly.

## Can maximum physical pressure be too high?

Yes. A pen with a maximum physical pressure around 900 gf is very hard to press down to 100% pressure.

* Some people simply cannot press down that hard.
* Some people can press down that hard, but it is difficult or painful.
* Some people find it very tiring, and pressing heavily can also accelerate nib wear and surface wear.

The good news is that if you have to press uncomfortably hard, you can set your pressure curve to reach 100% output sooner (this slightly compresses the usable pressure resolution, though usually not noticeably). See: [Lowering maximum physical pressure](../../guides/customizing/lowering-max-physical-pressure.md).

## Can maximum physical pressure be too low?

Yes.

When a pen has a maximum physical pressure of 200 gf or less, it is easy to accidentally hit 100% pressure. This can make strokes look blotchy. People might describe the pressure as very hard to control.

Unlike a too-high maximum, you **cannot raise** a pen's maximum physical pressure above its hardware saturation ceiling with a pressure curve - once the sensor itself saturates at 100%, software cannot distinguish harder presses.

## Variability in pens

The maximum physical pressure varies between pen models. The same physical pen can also reach 100% at different forces on different tablets, and pen tilt can shift the effective force as well. See [Why the same pen can feel different on another tablet](pressure-varies-by-tablet.md) and [Tilt affects pressure](tilt-affects-pressure.md).

However, be aware that even units of the same pen model can vary substantially in their maximum physical pressure.

For example, in my tests, some pen models vary by around +/- 50 gf across units (very consistent), while other models vary by +/- 200 gf or more.

Low variation is desirable. It means that, if you replace a pen with another of the same model, you can expect the new pen to behave like the old pen in terms of maximum physical pressure.
