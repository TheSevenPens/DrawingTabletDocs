# Switching brands

## Overview

If you already have a tablet and are looking to buy a new one, you might be thinking about switching brands. For example, you might have a Wacom and are considering moving to Huion or XP-Pen. This document covers some things to consider. There are valid reasons to switch brands, but there are also risks.

## Wacom tablets

Wacom tablets will come up in this discussion a lot. The key thing to keep in mind with Wacom is that their professional and consumer tablets are completely different experiences.

* Wacom professional tablets are the best on the market.
* Wacom professional pens are the best on the market.
* Wacom consumer tablets are just OK (some are pretty good).
* Wacom consumer pens are just OK (some older ones are pretty good).

## Moving from Wacom professional tablets

If you already have a Wacom professional tablet, switching to another brand is unlikely to give you a better drawing experience (though you might still switch for a newer/higher-resolution screen, lower price, or better value).

### Physical pressure range (IAF and max pressure)

In my DrawTabData measurements, Wacom's professional pens (Pro Pen 2 and Pro Pen 3) still stand out for their **overall pressure range, high maximum pressure (medians around 626 to 750 gf), and unit-to-unit consistency**. Other brands have caught up closely on Initial Activation Force (IAF) - for example, Xencelabs v2 pens and XP-Pen X3 Pro Slim/Roller measure slightly lower on IAF in my tests (~2.5 to 2.9 gf vs. ~3.6 to 3.7 gf for Pro Pen 2/3) - but their maximum physical pressure is generally lower (~250 to 505 gf).

If having a very wide, controllable pressure range is important to you, you may notice the difference when moving to another brand.

More here: [2025 Professional pens compared](../recs/comparisons/2025-pro-pens-compared.md) and [Initial Activation Force (IAF)](../core/pressure/iaf.md).

## Old Wacom vs new non-Wacom

Wacom has been in the industry for over 40 years and has released many tablets over that time.

In terms of pen performance and pen tablets, Wacom's older professional models still hold up remarkably well against the newest tablets from other brands, though the gap has shrunk significantly and many people would not be able to tell the difference. (For pen displays, however, newer non-Wacom models often have much better screens - laminated, higher resolution, and thinner - than older non-laminated 1080p Cintiqs.)

## Some Wacom consumer tablets are not great

There are some Wacom consumer pen tablets I really do NOT recommend (due to [pressure banding](../core/pressure/pressure-banding.md) and high IAF):

* Wacom One S (CTC-4110WL)
* Wacom One M (CTC-6110WL)

If you have these tablets, you might get a better experience with a newer non-Wacom pen tablet.

## Age of tablets on the market

At any given moment, Wacom produces only a small number of tablets and doesn't release new products very often. This makes their lineup relatively simple to understand.

Wacom tablets often remain supported in official drivers for roughly a decade (though exact cutoffs vary by model), and the hardware can often be used even longer. Some people are still using Wacom tablets from two decades ago - for example, the Intuos 3, a professional series released in 2004 (though very old models require legacy drivers or OpenTabletDriver).

Non-Wacom brands release a lot of products, and you can find a confusing mix of older and newer models available for sale at the same time. This creates a risk of purchasing an older tablet that will not be as good as a newer one.

The easiest way to know you're getting a newer non-Wacom tablet is to check its release year and included pen in the [DrawTabData Explorer](https://thesevenpens.github.io/DrawTabDataExplorer/) (and check recent YouTube reviews).

For non-Wacom brands, here are recent pen families to look for (see also [Picking tablets with more recent tech](./#picking-tablets-with-more-recent-tech)):

* **Huion:** PW600 series (PenTech 4.0 - best), PW550S / PW550 (PenTech 3.0+)
* **XP-Pen:** X3 Pro series (very good), X4 and X3 Elite (good)
* **Xencelabs:** v2 pens (3-Button Pen v2, Thin Pen v2 - note that v2 pens are not interchangeable with first-generation Xencelabs tablets)

For how the XP-Pen pens compare, see [2026 XP-Pen pens compared](../recs/comparisons/2026-xppen-pens-compared.md).

## Drivers

Tablet drivers are critical for successfully using a drawing tablet.

There has never been a clear pattern showing that a specific brand has better drivers than the others - experiences vary widely from person to person.

For some people, Wacom tablet drivers are very reliable and cause no problems at all. That has been my experience. However, for others, Wacom drivers have been very unreliable.

The same can be said for any other brand.

So if you're hoping for better drivers by switching brands, it's certainly possible - but don't assume it.

When switching brands, screenshot or back up your curves and shortcuts first, then cleanly uninstall the old brand's driver (using the vendor's uninstaller first before reaching for a cleanup utility) so leftover files don't cause conflicts. See [Uninstalling tablet drivers](../guides/drivers/uninstalling-tablet-drivers.md) and [Tablet Driver Cleanup Tool](../guides/drivers/tablet-driver-cleanup-tool.md).

## Mixing tablets and drivers on the same machine

Say you have a Wacom pen tablet like an Intuos Pro and you're also interested in getting a pen display from a non-Wacom brand like a Huion Kamvas.

Many people hope to use both tablets with the same computer - not literally drawing with two hands at once, but being able to switch between them depending on what they're doing. That makes total sense.

However, having drivers from different brands installed on the same computer may not work. See [Using multiple tablet drivers](../guides/drivers/multiple-tablet-drivers.md).

On Windows, mixing drivers from different brands frequently causes conflicts (manufacturers themselves recommend uninstalling other tablet drivers first). It's best to have only one tablet driver running at a time on Windows; some people work around this by installing both drivers and manually disabling one when they want to use the other tablet.

On macOS, my own experience with the combinations I tested has been much smoother - tablet drivers have tended to coexist more reliably, though some people still run into conflicts on macOS too.

## Workflow adjustments when switching

Even when the hardware is great, expect some minor friction after switching brands:

* **Settings do not transfer:** Your saved pressure curves, per-app shortcuts, and button mappings will need to be recreated in the new brand's driver.
* **Pen ergonomics:** Pen weight, grip diameter, and button placement differ between brands, so it may take a few days to build muscle memory.

## Moving to Wacom

If you have a non-Wacom tablet and want to switch to Wacom, and you are considering a Wacom professional tablet, there are a couple of practical things to keep in mind:

* **Replacement pen cost:** Wacom professional pens tend to be much more expensive than non-Wacom pens - some cost more than entire non-Wacom tablets. Be aware of replacement pen prices in case you ever lose or damage yours.
* **Total cost and bundled accessories:** Wacom tablets typically cost more up front and often include fewer bundled extras (such as stands, drawing gloves, or shortcut remotes) than comparable Huion or XP-Pen models. See [Total cost of ownership (TCO)](../guides/general/total-cost-of-ownership-tco.md).

## Specific recommendations

Go here for my recommendations that include non-Wacom tablets: [Recommendations](../recs/)
