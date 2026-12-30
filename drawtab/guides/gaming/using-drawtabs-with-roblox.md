# Using a drawing tablet with Roblox

## Overview

Even though it surprises me quite a bit, I find quite a number of people use drawing tablets with Roblox.

Not entirely sure what they're doing inside of Roblox, but from what I understand, they are not necessarily playing 3D action games, but using the drawing tablets with social drawing games inside Roblox.

Unfortunately, getting a drawing tablet to work with Roblox on Windows seems to be difficult.

I don't have direct experience with Roblox, so I can't offer much direct advice. But on this page, I'll try to explain what it is that might be contributing to the problems people have, and at least any information I've collected.

## Why drawing tablets struggle in Roblox

* **No native stylus support** - Applications use specialized pen APIs to communicate with the drawing tablet. There are lots of advantages of these APIs. First, you get advanced features like pressure and higher resolution coordinates. It looks like Roblox is only communicating to the drawing tablet as if it's a mouse, missing out on a lot of behaviors and features that we would expect to be able to use with a drawing tablet.&#x20;
* **Interference from Windows pen handling** - By default, Windows will perform additional processing and introduce additional behaviors when you're using a stylus. For example, Windows has gestures like "press and hold" rings. These behaviors often interfere with the normal usage of a pen. Applications can customize the behavior or work around it, but it doesn't appear Roblox does anything special, so it is subject to this extra Windows handling of pen input. This handling of pen input is often labeled in a drawing tablet driver as "Windows Ink".
* **Roblox Desktop Client slow-stroke problem**: If you disable Windows Ink in the tablet driver, it seems that the Roblox Windows desktop client has a bug which has been in existence for quite a while, and this bug affects pen coordinates. The effect seems to be that fast strokes can look okay, but if you're drawing slowly and carefully, then the strokes can become stuttery and choppy.
* **The old Microsoft Store workaround is gone**: Older YouTube videos and Reddit threads mention switching to the Microsoft Store UWP version of Roblox. This is because apparently that version doesn't have that slow stroke problem. Unfortunately, this doesn't seem to be an option anymore because Roblox retired that UWP version in late 2025.&#x20;
* **3D camera glitches and Shift Lock** - In games where you also walk around a 3D world, absolute pen positioning can conflict with Roblox's camera rotation and Shift Lock. Some users have also reported that plugging in a drawing tablet tricks PC Roblox into thinking they are on a mobile touchscreen device, which disables Shift Lock completely.

## What MIGHT help

To be honest, I don't know of any guaranteed way to fix the problems. But looking across what users have said online, some of these steps seem to have helped some of them.

1. **Disable Windows Ink for Roblox in the tablet driver** - In your tablet driver, create an application-specific profile for `RobloxPlayerBeta.exe`.  It's important you create this profile for that application. Otherwise, it'll interfere with drawing apps like Photoshop or Krita, etc. See [Configuring Windows Ink in the tablet driver](../platforms/windows/winink/winink-config-driver.md).
2. **Disable "Press and hold" in Windows**: Turn off the press-and-hold right-click gesture. See [Disable press and hold ring](../platforms/windows/disable-press-hold-ring.md).
3. **Try Mouse mode (Relative mode)**:&#x20;
   1. Switch the tablet driver to [Mouse mode](../../core/active-area/mouse-mode.md). This (SHOULD) bypass Roblox's slow-stroke lag.&#x20;
   2. Disable Windows pointer acceleration ("Enhance pointer precision") if the cursor shoots ahead of your pen.&#x20;
   3. Note that relative mode does not feel like normal 1:1 drawing, and Wacom's built-in Mouse mode can be jerky.
4. **Try OpenTabletDriver** - Switching to [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) can help, especially if you want smooth Relative mode on a Wacom tablet. Some people have also had decent luck staying out of Relative mode by using OpenTabletDriver with drawing plugins and raising the tip threshold above 1 (see the ToastyPuffs video below), though it still isn't a 100% perfect fix.
5. **Force touch/mobile mode in Device Manager (workaround)** - One user on Reddit bypassed the desktop slow-stroke bug by opening Windows Device Manager, going to Human Interface Devices, and enabling `HID-compliant touch screen`. That switches Roblox into its mobile touch UI while you draw, and you can disable it again afterward if you don't want the mobile UI.
6. **Consider a standalone tablet** - Since a lot of these problems are due to how Windows does things, you can consider playing Roblox on an iPad or an Android tablet that supports a stylus. This will bypass all the weird Windows behaviors.

## Community discussions

Since I don't use Roblox myself, here are real Reddit threads from people running into these exact problems and sharing what worked (and what didn't) for them.

### Windows Ink and the press-and-hold ring

* [**r/wacom - hello, my tablet is playing up on roblox**](https://www.reddit.com/r/wacom/comments/1lth2vo/hello_my_tablet_is_playing_up_on_roblox/) 2025-07-07
  * This person ran into lag and the white Windows press-and-hold ring only in Roblox. Turning off Windows Ink in the Wacom driver is the main fix brought up here. Another commenter also mentions that the old Microsoft Store workaround stopped working for them after Roblox changed the store app.
* [**r/wacom - Roblox Speed draw pen freezing?**](https://www.reddit.com/r/wacom/comments/1iqgoup/roblox_speed_draw_pen_freezing/) 2025-02-16
  * Another case of the pen freezing in Speed Draw where the person figured out that unchecking Windows Ink under Mapping in Wacom Tablet Properties fixed it.

### No native stylus support and slow-stroke lag

* [**r/wacom - Roblox bug?**](https://www.reddit.com/r/wacom/comments/1onzmfb/roblox_bug/) 2025-11-04
  * This person describes the exact slow-stroke problem where continuous strokes don't register or snap into straight lines, and turning off Windows Ink only helped a little. Wacom's official support account replied and confirmed that Roblox doesn't support pen input the way creative apps do.
* [**r/huion - Drawing Tablet Not Working on Roblox**](https://www.reddit.com/r/huion/comments/1mrxnk2/drawing_tablet_not_working_on_roblox/) 2025-08-16
  * Good description of fast strokes working fine while slow strokes lag and snap into sharp straight lines. One commenter fixed it by turning off Windows Ink, and another shared the Device Manager `HID-compliant touch screen` workaround.
* [**r/wacom - CTL-4100 Wacom Tablet freezes on Roblox when drawing slowly**](https://www.reddit.com/r/wacom/comments/1mhrmm5/ctl4100_wacom_tablet_freezes_on_roblox_when/) 2025-08-04
  * Good example of why there's no guaranteed fix. Disabling Windows Ink fixed fast-stroke freezing for this person, but Mouse mode made things worse and switching to OpenTabletDriver didn't solve the slow-stroke issue either.
* [**r/XPpen - My pen is choppy and slow after (and before) I calibrated it idk what to do**](https://www.reddit.com/r/XPpen/comments/1pdqz81/my_pen_is_choppy_and_slow_after_and_before_i/) 2025-12-04
  * Another choppy-stroke thread where someone said turning off pen pressure in the driver for Roblox helped, while a Wacom user chimed in that they see the same bug only in Roblox canvas games.
* [**r/XPpen - Tablet lagging on Roblox drawing games when making slow strokes**](https://www.reddit.com/r/XPpen/comments/1yh04uv/tablet_lagging_on_roblox_drawing_games_when/) 2026-12-09
  * Recent thread where OpenTabletDriver fixed lag in Krita, but slow strokes in Roblox drawing games still stuttered.

### Microsoft Store workaround, Relative mode, and OpenTabletDriver

* [**r/RobloxHelp - Drawing tablet lags on any Roblox Drawing game.**](https://www.reddit.com/r/RobloxHelp/comments/1p1yzh9/drawing_tablet_lags_on_any_roblox_drawing_game/) 2025-11-20
  * XP-Pen Artist 22R Pro user showing that both Windows Ink on and off still lag, with commenters frustrated that Roblox removed the Microsoft Store version. One commenter links the Relative-mode YouTube fix below and says it finally worked for them after trying BlueStacks didn't go well.
* [**r/RobloxHelp - Weird thing with drawing tablet?**](https://www.reddit.com/r/RobloxHelp/comments/1j730ww/weird_thing_with_drawing_tablet/) 2025-03-09
  * Earlier 2025 thread showing how people used to recommend the Microsoft Store version of Roblox when turning off Windows Ink didn't fix it.
* [**r/huion - I found a fix (kinda) for drawing tablets on Roblox!**](https://www.reddit.com/r/huion/comments/1vsevgq/i_found_a_fix_kinda_for_drawing_tablets_on_roblox/) 2026-08-19
  * Huion Kamvas 13 user who set up OpenTabletDriver with drawing plugins so they wouldn't have to use Relative mode. They are upfront that it isn't perfect (some slight inaccuracy), but say it's much more consistent than the regular driver.
* [**r/RobloxHelp - how can i get my drawing tablet to work on roblox?**](https://www.reddit.com/r/RobloxHelp/comments/1nz7mk9/how_can_i_get_my_drawing_tablet_to_work_on_roblox/) 2025-10-06
  * Another post asking what to do after the Microsoft Store version disappeared, with replies pointing to OpenTabletDriver.
* [**r/touhou - For some reason the tablet goes laggy in this roblox game so i had...**](https://www.reddit.com/r/touhou/comments/rz31qq/for_some_reason_the_tablet_goes_laggy_in_this/) 2022-01-08
  * Older thread where someone shared a detailed OpenTabletDriver + Relative mode + hover distance limiter setup for a Wacom CTL-472, and another user replied that it worked for them.

### Shift Lock and mobile UI detection

* [**r/RobloxHelp - shift lock not working on pc after plugging in a drawing tablet**](https://www.reddit.com/r/RobloxHelp/comments/1fmfehc/shift_lock_not_working_on_pc_after_plugging_in_a/) 2024-09-21
  * Example of plugging in a drawing tablet on PC making Roblox think you're on a mobile touchscreen device, which disables Shift Lock.

## Videos

* [ToastyPuffs - Tablet Stutter/Lag Fix | Roblox Drawing Games](https://www.youtube.com/watch?v=hBRGOEikluk) 2026-08-19
  * Companion video to the `r/huion` post above. Walks through using OpenTabletDriver and raising the tip threshold above 1 so you don't have to use Relative mode, and honestly notes the small click and accuracy quirks that remain.
* [Fix Tablet Lag | Roblox Free Draw & Speed Draw!](https://www.youtube.com/watch?v=YchXV7t9ZT8) 2025-08-02
  * Walks through switching from Absolute mode to Relative mode in OpenTabletDriver to get rid of slow-stroke lag in Free Draw and Speed Draw. Linked on Reddit by users who said it worked for them.

## Related

* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
