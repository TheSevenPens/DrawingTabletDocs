# Using a drawing tablet with FPS games

Playing first-person shooters (FPS) with a drawing tablet is less common than playing rhythm games like osu!, but it is the preferred input device for some players.

* Example: [Star Rain - I switched from Mouse to Drawing Tablet for a year...](https://youtu.be/9yVK859vZRs) 2020-09-17

## Use Mouse mode (Relative mode)

Drawing tablets normally use **absolute positioning**, where each spot on the tablet maps to a fixed coordinate on your screen.

Most FPS and 3D-camera games do not work with absolute positioning - they lock the cursor to the center of the screen and read **relative mouse movement** (deltas) to turn the camera. If you try to play an FPS in standard Pen (Absolute) mode, the camera will usually spin wildly or snap straight to the floor or ceiling.

To aim properly in FPS games, switch your tablet driver to **Mouse mode** (called **Relative mode** in OpenTabletDriver).

* More here: [Absolute versus relative positioning](../../core/active-area/absolute-versus-relative-positioning.md)
* More here: [Mouse mode](../../core/active-area/mouse-mode.md)

## Drivers and smoothness

* **OpenTabletDriver**: Many FPS tablet players use [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) in Relative mode. In particular, Wacom's built-in Mouse mode can produce jerky/stepped movement on Windows, whereas OpenTabletDriver's Relative mode is smooth.
* **Pointer acceleration**: Disable Windows pointer acceleration ("Enhance pointer precision") and any in-game mouse acceleration so your aim stays consistent.
* **Pen tablets vs. pen displays**: FPS players overwhelmingly use screenless **pen tablets**. Manufacturer drivers generally do not offer Mouse mode on pen displays anyway, and you want your eyes on a high-refresh-rate gaming monitor without your hand blocking the view.

## Shooting and Windows Ink

* Players typically fire or aim down sights using keyboard keybinds, the pen's side buttons, or tapping/holding the pen tip on the tablet.
* **Disable Windows Ink** (and Windows' press-and-hold right-click ring) if you use the pen tip to click or hold, so Windows doesn't intercept long presses. See [Configuring Windows Ink in the tablet driver](../platforms/windows/winink/winink-config-driver.md) and [Disable press and hold ring](../platforms/windows/disable-press-hold-ring.md).

## Anti-cheat software

Some competitive FPS games use strict kernel-level anti-cheat systems that can occasionally block or flag virtual input drivers used by third-party tablet drivers or plugins. If a game blocks your tablet input, test with your manufacturer's driver or check the game's anti-cheat compatibility notes before troubleshooting further.

## Related

* [Gaming guides](README.md)
* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
