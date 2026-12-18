# Using a drawing tablet with osu!

**osu!** is a popular rhythm game where players click circles in time to music, and many of its players use a drawing tablet instead of a mouse. ([Wikipedia](https://en.wikipedia.org/wiki/Osu!))

[**Example of someone playing osu! with a tablet**](https://youtu.be/j3wIf_kWmPM) 2022-12-11 - this video is relatively well known in the osu! community.

While creatives tend to use their drawing tablets in standard ways, osu! players do a number of quite surprising things.

## Pen tablets vs. pen displays

osu! players overwhelmingly use screenless **pen tablets** rather than pen displays. A screenless tablet lets you look at a high-refresh-rate gaming monitor without your hand blocking the view, and works naturally with very small active areas.

## Active area size

* Players use tablets of various sizes: Small, Medium, and Large. Small is the most popular based on the videos I've seen.
* Players often customize the active area to be surprisingly small - **much smaller** than even the default active area. In the video above, notice how the player moved the pen only in a tiny region of that tablet.
* For real-world data on the most popular tablets, active area sizes, top-player examples, and aspect ratios, see [Analysis of drawing tablet usage with osu!](osu-drawtab-usage-analysis.md).

## Drivers

* Players often do not use manufacturer **drivers**. Instead, they use [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) because:
  * OTD avoids the extra software smoothing and pipeline overhead that many manufacturer drivers add (note: OTD cannot remove hardware/firmware smoothing built into the tablet itself, which is why players are picky about specific tablet models)
  * OTD is highly customizable through its plug-in system
  * OTD works across many tablet models
  * OTD works on Windows, macOS, and Linux
* **osu!lazer note**: Modern `osu!lazer` includes OpenTabletDriver built directly into the game. If you use `osu!lazer`, either use its built-in tablet driver *or* an external driver (standalone OTD or a manufacturer driver) - running both at the same time causes conflicts.

## Drag vs hover

* **Drag** players play with the pen touching the surface of the tablet. Dragging wears down nibs and tablet surfaces quickly, so many drag players use protective tablet covers.
* **Hover** players don't let the pen touch the tablet surface.

## Clicking

There are various **clicking** styles used by osu! players:

* click by using the keyboard (the most common style - typically two keys, such as Z and X, while aiming with the pen)
* click by tapping the pen on the tablet
* click by alternating between pen tapping and keyboard presses

Most players who click with the keyboard disable mouse/pen-tip buttons inside osu! (for example, pressing `F10` in osu! stable) so dragging the pen on the tablet doesn't trigger accidental clicks.

## Tablet expertise

Some osu! players - at least the ones I communicate with regularly - are **remarkably knowledgeable** about drawing tablets.

They know a tremendous amount about the hardware, drivers, etc. Some conduct original research and testing of tablets. Some write code for OpenTabletDriver.

I would consider them **absolute experts** - far beyond any drawing tablet reviewer, including me.

They are also **incredibly sensitive** to microscopic behaviors, latencies, etc. in drawing tablets - far more than someone who has typically used tablets only for creative tasks.

## Advanced customization

Players do **advanced customization** through OpenTabletDriver plug-ins. Common and experimental examples include:

* Anti-chatter and smoothing filters
* Hover-distance and aspect-ratio tweaks
* Rotated tablet areas
* Circular/elliptical tablet areas
* Live active area randomization

## Picking a drawing tablet for osu!

More here: [osu! recommendations](../../recs/scenario-recs/osu-recs.md)

## Related

* [Analysis of drawing tablet usage with osu!](osu-drawtab-usage-analysis.md)
* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
