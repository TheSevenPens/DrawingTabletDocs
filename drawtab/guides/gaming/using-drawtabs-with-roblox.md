# Using a drawing tablet with Roblox

A surprisingly large number of people try to use drawing tablets with **Roblox** - not for typical 3D action games, but for popular social drawing games inside Roblox such as **Free Draw**, **Spray Paint**, **Speed Draw**, **Draw Me**, **Drawspace**, and **Starving Artists**.

Unfortunately, Roblox on Windows is notorious for not getting along with drawing tablets, and it is often not very easy to get working smoothly.

## Why drawing tablets struggle in Roblox

* **No native stylus support**: Roblox does not support Windows Ink, Wintab, or pen pressure. Your tablet is only emulating a mouse.
* **Windows Ink interference**: When Windows Ink is enabled, Windows intercepts slow pen movements for gestures like "press and hold to right-click" (the white/grey ring), causing strokes to freeze, lag, or snap into straight segments.
* **Roblox Desktop Client slow-stroke lag**: Even *after* disabling Windows Ink, the Windows Roblox desktop client has a long-standing bug with absolute pen coordinates. Fast strokes often look fine, while slow, careful strokes stutter or turn into choppy straight lines because Roblox stops updating the cursor position smoothly.
* **The old Microsoft Store workaround is gone**: Older YouTube videos and Reddit threads often recommend switching to the Microsoft Store (UWP) version of Roblox, which didn't have the slow-stroke bug. Roblox retired that UWP version in late 2025 and replaced it with a packaged desktop client, so that workaround no longer applies.
* **3D camera glitches**: In games where you also walk around a 3D world (like *Spray Paint*), absolute pen positioning can conflict with Roblox's camera rotation and Shift Lock.

## What you can try

There is no guaranteed fix because the underlying issue is in Roblox's Windows client, but these steps help many users:

1. **Disable Windows Ink for Roblox**: Create an app-specific profile for `RobloxPlayerBeta.exe` in your tablet driver and turn off Windows Ink (so you don't break pen pressure in art apps like Photoshop, Clip Studio Paint, or Krita). See [Configuring Windows Ink in the tablet driver](../../guides/platforms/windows/winink/winink-config-driver.md).
2. **Disable "Press and hold" in Windows**: Turn off Windows' press-and-hold right-click gesture. See [Disable press and hold ring](../../guides/platforms/windows/disable-press-hold-ring.md).
3. **Try Mouse mode (Relative mode)**: On a pen tablet (not a pen display), switching the driver to [Mouse mode](../../core/active-area/mouse-mode.md) sends standard relative mouse movement, which often bypasses Roblox's slow-stroke lag. Disable Windows pointer acceleration ("Enhance pointer precision") if the cursor shoots ahead of your pen. Note that relative mode does not feel like normal 1:1 drawing, and Wacom's built-in Mouse mode can be jerky.
4. **Try OpenTabletDriver**: Switching to [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) can help - especially if you want smooth Relative mode on a Wacom tablet - though it does not always eliminate Roblox's slow-stroke bug in Absolute mode.
5. **Consider a standalone tablet**: If you have an iPad or Android tablet with a stylus, the mobile Roblox app uses native touch/stylus input and generally avoids the Windows desktop client's slow-stroke lag.

## Related

* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
