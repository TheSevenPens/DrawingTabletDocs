# Gaming with a drawing tablet

My hobby around drawing tablets centers largely on creatives - people who draw, sketch, and paint. Despite using tablets for well over a decade, I only discovered in 2022 that people also use drawing tablets for games. Some of these games are very popular.

{% hint style="info" %}
This page is about PLAYING games with drawing tablets as input devices and NOT about designing games or game assets using drawing tablets.
{% endhint %}

## General things to know before gaming with a tablet

Most games are designed for a mouse, keyboard, or controller—not a drawing tablet. Before diving into specific games, a few general principles apply almost everywhere:

* **No pen pressure or tilt**: Almost all games treat a drawing tablet as a standard mouse pointer (X/Y position and clicks). Pressure sensitivity and tilt are ignored.
* **Windows Ink often causes problems**: Games almost never support Windows Ink. Leaving it enabled can cause "press and hold" circles, accidental right-clicks, cursor freezes, or stutter. Disabling Windows Ink (ideally with an app-specific profile for the game) is a common first fix. More here: [Configuring Windows Ink in the tablet driver](../../guides/platforms/windows/winink/winink-config-driver.md) and [Disable press and hold ring](../../guides/platforms/windows/disable-press-hold-ring.md).
* **Absolute vs. relative positioning**: Drawing tablets normally use absolute positioning, which works well for 2D cursor-based games (like osu! or point-and-click games). Most 3D games—especially FPS games—lock the cursor and read relative mouse movement to rotate the camera, which usually requires switching to **Mouse mode (Relative mode)**. More here: [Absolute versus relative positioning](../../core/active-area/absolute-versus-relative-positioning.md) and [Mouse mode](../../core/active-area/mouse-mode.md).
* **Pen tablets vs. pen displays**: Competitive players (such as osu! and FPS players) overwhelmingly use screenless **pen tablets** rather than pen displays. A screenless tablet lets you look at a high-refresh-rate gaming monitor without your hand blocking the view, and works naturally with very small active areas.

## osu!

**osu!** is a popular rhythm game with millions of players where you click circles in time to music, and many of its players use a drawing tablet instead of a mouse. ([Wikipedia](https://en.wikipedia.org/wiki/Osu!))

[**Example of someone playing osu! with a tablet**](https://youtu.be/j3wIf_kWmPM) - this video is relatively well known in the osu! community.

For details on how osu! players set up and use drawing tablets (active area size, drivers, drag vs. hover, clicking styles, and hardware recommendations), see [Using a drawing tablet with osu!](../../guides/general/using-a-drawing-tablet-with-osu.md).

## Roblox (drawing games)

A surprisingly large number of people try to use drawing tablets with **Roblox**—not for typical 3D action games, but for popular social drawing games inside Roblox such as **Free Draw**, **Spray Paint**, **Speed Draw**, **Draw Me**, **Drawspace**, and **Starving Artists**.

Unfortunately, Roblox on Windows is notorious for not getting along with drawing tablets.

### Why drawing tablets struggle in Roblox

* **No native stylus support**: Roblox does not support Windows Ink, Wintab, or pen pressure. Your tablet is only emulating a mouse.
* **Windows Ink interference**: When Windows Ink is enabled, Windows intercepts slow pen movements for gestures like "press and hold to right-click" (the white/grey ring), causing strokes to freeze, lag, or snap into straight segments.
* **Roblox Desktop Client slow-stroke lag**: Even *after* disabling Windows Ink, the Windows Roblox desktop client has a long-standing bug with absolute pen coordinates. Fast strokes often look fine, while slow, careful strokes stutter or turn into choppy straight lines because Roblox stops updating the cursor position smoothly.
* **The old Microsoft Store workaround is gone**: Older YouTube videos and Reddit threads often recommend switching to the Microsoft Store (UWP) version of Roblox, which didn't have the slow-stroke bug. Roblox retired that UWP version in late 2025 and replaced it with a packaged desktop client, so that workaround no longer applies.
* **3D camera glitches**: In games where you also walk around a 3D world (like *Spray Paint*), absolute pen positioning can conflict with Roblox's camera rotation and Shift Lock.

### What you can try for Roblox

There is no guaranteed fix because the underlying issue is in Roblox's Windows client, but these steps help many users:

1. **Disable Windows Ink for Roblox**: Create an app-specific profile for `RobloxPlayerBeta.exe` in your tablet driver and turn off Windows Ink (so you don't break pen pressure in art apps like Photoshop, Clip Studio Paint, or Krita). See [Configuring Windows Ink in the tablet driver](../../guides/platforms/windows/winink/winink-config-driver.md).
2. **Disable "Press and hold" in Windows**: Turn off Windows' press-and-hold right-click gesture. See [Disable press and hold ring](../../guides/platforms/windows/disable-press-hold-ring.md).
3. **Try Mouse mode (Relative mode)**: On a pen tablet (not a pen display), switching the driver to [Mouse mode](../../core/active-area/mouse-mode.md) sends standard relative mouse movement, which often bypasses Roblox's slow-stroke lag. Disable Windows pointer acceleration ("Enhance pointer precision") if the cursor shoots ahead of your pen. Note that relative mode does not feel like normal 1:1 drawing, and Wacom's built-in Mouse mode can be jerky.
4. **Try OpenTabletDriver**: Switching to [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) can help—especially if you want smooth Relative mode on a Wacom tablet—though it does not always eliminate Roblox's slow-stroke bug in Absolute mode.
5. **Consider a standalone tablet**: If you have an iPad or Android tablet with a stylus, the mobile Roblox app uses native touch/stylus input and generally avoids the Windows desktop client's slow-stroke lag.

## FPS games

Players using drawing tablets for FPS games is less common than for rhythm games, but this is the preferred input device for some people.

* Example: [video](https://youtu.be/9yVK859vZRs)

A couple of important caveats for FPS and other 3D-camera games:

* **Use Mouse / Relative mode**: Standard absolute positioning usually breaks 3D camera aiming (causing the camera to spin wildly or snap straight up/down). Switch your driver to [Mouse mode](../../core/active-area/mouse-mode.md) (Relative mode in OpenTabletDriver).
* **Anti-cheat software**: Some competitive FPS games use strict anti-cheat systems that can occasionally block or flag virtual input drivers used by third-party tablet plugins.

## Other games

Drawing tablets also get used in a few other genres:

* **Other drawing games**: Browser games like *Gartic Phone* and *Skribbl.io*, and standalone art games like *Passpartout* / *Passpartout 2* and *SuchArt*. (Disabling Windows Ink is often helpful here too.)
* **Aim trainers**: Some players use tablets in *Aimlabs* or *Kovaak's* (usually in Relative mode).
* **Point-and-click, card, and strategy games**: Games like *Hearthstone*, *Slay the Spire*, *Balatro*, or *Old School RuneScape* work naturally with a pen—especially if you already use a tablet to avoid mouse-related wrist strain. More here: [Replacing mouse with a drawing tablet](replacing-mouse.md).
