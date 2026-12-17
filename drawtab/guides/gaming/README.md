# Gaming

These guides cover the technical details of setting up and using a drawing tablet to play games. For a high-level overview of which games people play with drawing tablets, see [Gaming with a drawing tablet](../../basics/scenarios/gaming.md).

## Guides

* [Using a drawing tablet with osu!](using-a-drawing-tablet-with-osu.md)
* [Analysis of drawing tablet usage with osu!](osu-tablet-usage-analysis.md)
* [Using a drawing tablet with Roblox](using-a-drawing-tablet-with-roblox.md)
* [Using a drawing tablet with FPS games](using-a-drawing-tablet-with-fps-games.md)

## General things to know before gaming with a tablet

Most games are designed for a mouse, keyboard, or controller—not a drawing tablet. Across most games, a few general principles apply:

* **No pen pressure or tilt**: Almost all games treat a drawing tablet as a standard mouse pointer (X/Y position and clicks). Pressure sensitivity and tilt are ignored.
* **Windows Ink often causes problems**: Games almost never support Windows Ink. Leaving it enabled can cause "press and hold" circles, accidental right-clicks, cursor freezes, or stutter. Disabling Windows Ink (ideally with an app-specific profile for the game) is a common first fix. More here: [Configuring Windows Ink in the tablet driver](../platforms/windows/winink/winink-config-driver.md) and [Disable press and hold ring](../platforms/windows/disable-press-hold-ring.md).
* **Absolute vs. relative positioning**: Drawing tablets normally use absolute positioning, which works well for 2D cursor-based games (like osu! or point-and-click games). Most 3D games—especially FPS games—lock the cursor and read relative mouse movement to rotate the camera, which usually requires switching to **Mouse mode (Relative mode)**. More here: [Absolute versus relative positioning](../../core/active-area/absolute-versus-relative-positioning.md) and [Mouse mode](../../core/active-area/mouse-mode.md).
* **Pen tablets vs. pen displays**: Competitive players (such as osu! and FPS players) overwhelmingly use screenless **pen tablets** rather than pen displays. A screenless tablet lets you look at a high-refresh-rate gaming monitor without your hand blocking the view, and works naturally with very small active areas.
