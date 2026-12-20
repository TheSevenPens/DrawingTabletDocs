# Maximum physical pressure

## Overview

Maximum physical pressure is the force at which a pen and tablet setup first reports 100% pressure.

## Video

If you would prefer to watch, see this video:

{% embed url="https://www.youtube.com/watch?v=H87GUsU6Hh0" %}

## Ranking

<figure><img src="../../.gitbook/assets/image (54).png" alt="Ranking chart of maximum physical pressure in gram-force across drawing tablet pens"><figcaption></figcaption></figure>

## Relationship to pressure range

Maximum physical pressure is the upper bound of the pen's pressure range. It is the logical opposite of the [IAF](iaf.md). See also: [Pen pressure](./) and [Pen pressure response](pen-pressure-response.md).

## What happens when physical pressure is more than the maximum

Suppose a physical force of 499gf makes the pen report a pressure level of 99.9%.

And then at 500gf, the pen will report 100% pressure. This means 500gf is the maximum physical pressure.

If the physical force is 501gf, the pen continues to report 100% pressure. In other words, when the pen reports 100% pressure, you do not know whether it is exactly at its maximum physical pressure. It could be at that value or at any value above it.

## What is a good maximum physical pressure?

Generally, you want a pen with a comfortably high maximum physical pressure.

* Anything at 350gf and above is good.
* Roughly 500gf to 700gf is excellent for most people.
* Approaching 900gf makes it hard to reach 100% pressure without pressing very firmly.

## Can maximum physical pressure be too high?

Yes. A pen with a maximum physical pressure around 900gf is very hard to press down to 100% pressure.

* Some people simply cannot press down that hard.
* Some people can press down that hard, but it is difficult or painful.
* Some people find it very tiring, and pressing heavily can also accelerate nib wear and surface wear.

The good news is, you can artificially reduce maximum physical pressure with a pressure curve. See: [Lowering maximum physical pressure](../../guides/customizing/lowering-max-physical-pressure.md).

## Can maximum physical pressure be too low?

Yes.

When a pen has a maximum physical pressure of 200gf or less, it is easy to accidentally hit 100% pressure. This can make strokes look blotchy. People might describe the pressure as very hard to control.

Unlike a too-high maximum, you **cannot raise** a pen's maximum physical pressure above its hardware ceiling with a pressure curve - once the sensor saturates at 100%, software cannot distinguish harder presses.

## Variability in pens

The maximum physical pressure varies between pen models. The same physical pen can also reach 100% at different forces on different tablets, and pen tilt can shift the effective force as well. See [Why the same pen can feel different on another tablet](pressure-varies-by-tablet.md) and [Tilt affects pressure](tilt-affects-pressure.md).

However, be aware that even units of the same pen model can vary substantially in their maximum physical pressure.

For example, some pens might vary by +/- 50gf. This is considered very good because it is a low amount of variation.

Other pens might vary by +/- 200gf. This is considered a large amount of variation.

Low variation is desirable. It means that, if you replace a pen with another of the same model, you can expect the new pen to behave like the old pen in terms of maximum physical pressure.
