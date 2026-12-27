# Touch support

## Overview

Whether touch support is available on a drawing tablet is first highly dependent on the kind of tablet.

* Pen tablets (screenless) - touch support is rare and mostly limited to older Wacom models. Wacom supported touch on its Intuos Pro PTH-x51 and PTH-x60 models (as well as older discontinued Bamboo and Intuos models like CTT-460, CTH-300/301, CTH-x60/x70/x80/x90, and Intuos5 PTH-x50), though Wacom dropped touch support across the 2025 Intuos Pro line (PTK-470 / PTK-670 / PTK-870). Note that on older used Intuos Pro models, `PTH` indicates touch support while `PTK` does not.
* Pen displays - Wacom has supported touch for many years, mostly in its Cintiq Pro series, along with the Wacom One 13 touch (DTH-134), Movink 13, and Cintiq 24 touch. Huion and XP-Pen also offer several current touch pen displays (such as Huion Kamvas Pro 19/24 Gen3/27 and XP-Pen Artist Ultra 16 / Artist Pro 19 & 27 Gen 2).

How well touch works also depends strongly on the device - and on the operating system being used.

## Adoption of touch in drawing tablets

Here is a list of all the tablets I know of that support touch: [Tablets that support touch](drawtabs-with-touch.md)

## The operating system is the bottleneck, not the hardware

This is the thing to understand before anything else on this page.

The touch hardware in a modern pen display is very good, though not always identical to an iPad. What lags most is the software stack it plugs into. Windows has strong support for touch displays, far better than macOS currently - but even on Windows it will never feel exactly like an iPad, because an iPad is a device where the hardware, the operating system, and the applications were all built around touch from the start.

So if you own an iPad and you are wondering why touch on a pen display is not the same, the biggest reason is that the operating system underneath it is different.

## Overall satisfaction with touch

**Pen tablets** - the closest approximation we have to compare touch support on a pen tablet to is a laptop touchpad. In my experience using a touch-supporting pen tablet doesn't match the experience you get with a laptop touchpad. Overall I find the experience less smooth and more jerky. And I find it difficult to click.

**Pen displays** - my experience here is that touch support works much better, perhaps because you are touching what you see. However this is strongly dependent on the operating system that you use. I've been very satisfied with pen displays that support touch on Windows 11.

## How often is touch used in drawing tablets

In my experience and in the community threads below, it seems that many people end up disabling touch support while drawing on pen tablets and pen displays.

I do turn it on more often with a pen display than a pen tablet - mostly when I'm not actively drawing and am using the pen display as a touch-sensitive monitor, because sometimes it is handy to close a window or click a button with my hand rather than picking up the pen.

## Operating system support

### Windows

Microsoft has invested heavily in touch since Windows 7 (2009) introduced multitouch, and especially since Windows 8 and the first Surface device (2012) made Windows touch-first.

For this reason, using a pen display that supports touch with a Windows device gives you an experience similar to a Microsoft Surface, and most standard Windows touch gestures work well. Keep in mind that on multi-monitor setups, Windows may map touch input to the wrong screen until you run **Tablet PC Settings > Setup** to identify the touch display, and tablet drivers (such as Wacom's) can also override or customize certain gestures.

### macOS

For macOS, many of you will have used an iPad, and so your expectations will be driven by how well touch support works with an Apple iPad.

Historically, macOS did not have native touchscreen support built in, unlike iPadOS, and tablet drivers (such as Wacom's) had to emulate touch gestures like pan, zoom, and rotate.&#x20;

First time macOS began to support touch was in late 2026 - when Apple introduced its first touchscreen Macs - the 14-inch and 16-inch **MacBook Pro with PROLED XDR Display** (November 2026). This brought native touch support to macOS 27.

However, if you're interested in using a pen display that supports touch with macOS, you are going to be still disappointed. Things don't work very well or as expected.

See this video: [Teoh on Tech - MacOS 27 touch support still lousy with drawing apps](https://www.youtube.com/watch?v=xE0xEi17xqM) (2026-12-26).&#x20;

Teoh tests touch on macOS 27 with an **XP-Pen Artist Ultra 16** pen display and runs into a number of issues:

* **Inconsistent hardware support:** Touch on the pen display did not work at all when connected to his non-touchscreen MacBook Pro, requiring him to test on a Mac Studio desktop instead.
* **macOS desktop / Finder:** Buttons, icons, and text are small and hard to hit reliably; single taps, double-tapping to open folders, and tapping to close windows often took multiple tries.
* **Photoshop:** There is no palm rejection, panning moves the canvas faster than your fingers rather than tracking 1:1, and both zoom and rotation pivot around the center of the canvas instead of between your fingers.
* **Clip Studio Paint:** Two-finger panning did not work even with the preference enabled, swiping left/right did nothing while swiping up/down zoomed, and pinch-to-zoom only pivoted reliably between the fingers if both fingers landed at the exact same time.
* **Across drawing apps:** Many macOS drawing apps were not designed with touch in mind - some (like MediBang Paint) do not support touch at all, common gestures like two-finger tap to undo are widely missing, and even supported gestures behave inconsistently from app to app.

This is not surprising. Windows has had well over a decade to mature its touch support across the OS and apps, whereas touchscreen support on macOS is still very new.

Keep in mind that this video is a point-in-time snapshot from December 2026, so things could change with future macOS, driver, or app updates. That said, we do not know whether touch on third-party pen displays will meaningfully improve on macOS. I am personally not counting on it, because I do not think Apple will prioritize optimizing the touch experience for touchscreen displays that are not built by Apple themselves. Tablet drivers themselves might also be able to improve the situation, though again it is unclear whether they can make a meaningful difference.

So for now, keep your expectations in check: you may be disappointed if you buy a touch-enabled pen display for macOS expecting a smooth, seamless experience like an iPad.

## Compared to the iPad and similar devices

Devices like an Apple iPad and Samsung Galaxy Tab S have excellent touch support. Their operating systems have deeply integrated touch, and because they were designed as touch-based devices in the first place, all applications on these devices natively support touch and usually very well.

These devices are typically better at palm rejection than a typical pen display or pen tablet.

## Should touch be a requirement?

It is worth questioning. Making touch a hard requirement eliminates many great pen displays at any price, and many people end up turning it off while drawing anyway.

If you do want touch and the budget supports it, Wacom is the safest pick among the touch displays I have tested (I haven't tested touch on all of the newer Huion and XP-Pen touch displays). All four of these are very high quality for touch:

* [Wacom Cintiq Pro 17 (DTH-172) notes](../../catalog/drawtabs/wacom/wacom-cintiq-pro/wacom-dth172-notes.md) (2023)
* [Wacom Cintiq Pro 22 (DTH-227) notes](../../catalog/drawtabs/wacom/wacom-cintiq-pro/wacom-dth227-notes.md) (2023)
* [Wacom Cintiq Pro 16 (DTH-167) notes](../../catalog/drawtabs/wacom/wacom-cintiq-pro/wacom-dth167-notes.md) (2021 - older, but still very good for touch)
* [Wacom Cintiq 24 touch 2025 (DTH-246) notes](../../catalog/drawtabs/wacom/wacom-cintiq/wacom-dth246-notes.md) (2025)

## Disabling touch support

Tablets that support touch generally give you a way to disable it:

* Some tablets have a physical switch to enable and disable touch.
* Drivers (such as Wacom's) also usually let you toggle touch off.
* On Windows, if a display lacks a hardware switch or driver toggle, you can also disable the **HID-compliant touch screen** device in Device Manager.

## Palm rejection

On many touch-enabled drawing tablets (including several Wacom models), palm rejection relies on pen proximity - touch input is suppressed while the pen tip is within hover range. Because this varies by model and driver, lifting the pen or touching the screen before the pen enters hover range can still trigger unintended touch input.

**Pen tablets** - my experience with palm rejection on pen tablets has been poor. Because I place the pen tablet between me and the keyboard, my wrists and forearms tend to rest on the tablet. If touch is enabled, even though I'm only touching with my wrists and forearms, that is enough to trigger the tablet.

**Pen displays** - palm rejection is decent with a pen display. I think for me part of the reason is I don't rest my arms on the pen display as often, which might confuse the touch system. But it is not as good as what you would see with an Apple iPad.

### Drawing gloves to help with palm rejection

Because a drawing tablet with touch may not reject the palm as well as an iPad, consider using a drawing glove. They can help substantially with palm rejection, though thin low-friction gloves can still occasionally register as a finger - thicker palm-rejection gloves work better. More here: [Drawing gloves](../../catalog/accessories/drawing-gloves.md).

## My own use of touch

I disable touch right away on pen tablets. On pen displays, I leave touch off while drawing and only occasionally turn it on when using the display as a secondary monitor.

## Notes on Wacom models

Wacom's newer touch pen displays - including the Cintiq Pro 16 (2021), Cintiq Pro 27 (2022), Cintiq Pro 17 and 22 (2023), Wacom One 13 touch (DTH-134, 2023), [Wacom Movink 13 (DTH-135)](../../catalog/drawtabs/wacom/wacom-movink/wacom-dth135-notes.md) (2024), and Cintiq 24 touch (2025) - have much better touch than older Wacom models, though it is still not quite as seamless as an iPad.

Likewise, users generally report that touch support improved on the Wacom Intuos Pro PTH-x60 compared to the older Wacom Intuos Pro PTH-x51 series.

## Resources

* [**r/wacom - Touch or No Touch?**](https://www.reddit.com/r/wacom/comments/rdhjud/touch_or_no_touch/) 2021-12-10
* [**r/wacom - Is wacom one display 13 touch any good?**](https://www.reddit.com/r/wacom/comments/18c6551/is_wacom_one_display_13_touch_any_good/) 2023-12-06
* [**r/wacom - Thinking about getting the Wacom Cintiq 27 Touch. Is the touch screen feature worth it?**](https://www.reddit.com/r/wacom/comments/11wu7p5/thinking_about_getting_the_wacom_cintiq_27_touch/) 2023-03-20
* [**r/wacom - How do the touch-capable Wacom Cintiqs compare to the iPad Pro?**](https://www.reddit.com/r/wacom/comments/u9lk71/how_do_the_touchcapable_wacom_cintiqs_compare_to/) 2022-04-22
