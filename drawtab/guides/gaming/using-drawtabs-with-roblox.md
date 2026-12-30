# Using a drawing tablet with Roblox

## Overview

Even though it surprises me quite a bit, I find quite a number of people use drawing tablets with Roblox.

Not entirely sure what they're doing inside of Roblox, but from what I understand, they are not necessarily playing 3D action games, but using the drawing tablets with social drawing games inside Roblox.

Unfortunately, getting a drawing tablet to work with Roblox on Windows seems to be difficult.

have direct experience with Roblox, so I can't offer much direct advice. But on this page, I'll try to explain what it is that might be contributing to the problems people have, and at least any information I've collected.

## Why drawing tablets struggle in Roblox

* **No native stylus support -** Applications use specialized pen APIs to communicate with the drawing tablet. There are lots of advantages of these APIs. First, you get advanced features like pressure, higher resolution coordinates. It looks like Roblox is only communicating to the drawing tablet as if it's a mouse. Missing out on a lot of behaviors and features that we would expect to be able to use with a drawing tablet.&#x20;
* **Interference from Windows pen handling** - By default, Windows will perform additional processing and introduce additional behaviors when you're using a stylus. For example, Windows has gestures like "press and hold" rings. These behaviors often interfere when you're with the normal usage of a pen. Applications can customize the behavior or work around it, but it doesn't appear Roblox does anything special, so it is subject to this extra Windows handling of pen input. This handling of pen input is often labeled in a drawing tablet driver as "Windows Ink".
* **Roblox Desktop Client slow-stroke problem**: If you disable Windows Ink in the tablet driver, it seems that the Roblox Windows desktop client has a bug which has been in existence for quite a while, and this bug affects pen coordinates. The effect seems to be that fast strokes can look okay, but if you're drawing slowly and carefully, then the strokes can become stuttery and choppy.
* **The old Microsoft Store workaround is gone**: Older YouTube videos and Reddit threads mention switching to the Microsoft Store UWP version of Roblox. This is because apparently that version doesn't have that slow stroke problem. Unfortunately, this doesn't seem to be an option anymore because Roblox retired that UWP version in late 2025.&#x20;
* **3D camera glitches**: In games where you also walk around a 3D world, absolute pen positioning can conflict with Roblox's camera rotation and Shift Lock.

## What MIGHT help

To be honest, I don't know of any guaranteed way to fix the problems. But looking across what users have said online, some of these steps seem to have helped. Some of them.

1. **Disable Windows Ink for Roblox in the tablet driver** - In your tablet driver, create an application-specific profile for `RobloxPlayerBeta.exe`.  It's important you create this profile for that application. Otherwise, it'll interfere with drawing apps like Photoshop or Krita, etc. See [Configuring Windows Ink in the tablet driver](../platforms/windows/winink/winink-config-driver.md).
2. **Disable "Press and hold" in Windows**: Turn off the press-and-hold right-click gesture. See [Disable press and hold ring](../platforms/windows/disable-press-hold-ring.md).
3. **Try Mouse mode (Relative mode)**:&#x20;
   1. Switch the tablet driver to [Mouse mode](../../core/active-area/mouse-mode.md). This (SHOULD) bypasse Roblox's slow-stroke lag.&#x20;
   2. Disable Windows pointer acceleration ("Enhance pointer precision") if the cursor shoots ahead of your pen.&#x20;
   3. Note that relative mode does not feel like normal 1:1 drawing, and Wacom's built-in Mouse mode can be jerky.
4. **Try OpenTabletDriver -** Switching to [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) can help - especially if you want smooth Relative mode on a Wacom tablet - though it does not always eliminate Roblox's slow-stroke bug in Absolute mode.
5. **Consider a standalone tablet** - Since a lot of these problems are due to how Windows does things, you can consider playing Roblox on an iPad or an Android tablet that supports a stylus. This will bypass all the Windows weird behaviors.

## Related

* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
