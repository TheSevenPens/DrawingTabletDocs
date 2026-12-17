# Using a drawing tablet with osu!

**osu!** is a popular rhythm game where players click circles in time to music, and many of its players use a drawing tablet instead of a mouse. ([Wikipedia](https://en.wikipedia.org/wiki/Osu!))

[**Example of someone playing osu! with a tablet**](https://youtu.be/j3wIf_kWmPM) - this video is relatively well known in the osu! community.

While creatives tend to use their drawing tablets in standard ways, osu! players do a number of quite surprising things.

## Pen tablets vs. pen displays

osu! players overwhelmingly use screenless **pen tablets** rather than pen displays. A screenless tablet lets you look at a high-refresh-rate gaming monitor without your hand blocking the view, and works naturally with very small active areas.

## Active area size

* Players use tablets of various sizes: Small, Medium, and Large. Small is the most popular based on the videos I've seen.
* Players often customize the active area to be surprisingly small - **much smaller** than even the default active area. In the video above, notice how the player moved the pen only in a tiny region of that tablet.
* For actual median dimensions by tablet model and examples from top players, see [Examples of real osu! active areas](#examples-of-real-osu-active-areas) below.

## Drivers

* Players often do not use manufacturer **drivers**. Instead, they use [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) because:
  * OTD avoids the extra software smoothing and pipeline overhead that many manufacturer drivers add (note: OTD cannot remove hardware/firmware smoothing built into the tablet itself, which is why players are picky about specific tablet models)
  * OTD is highly customizable through its plug-in system
  * OTD works across many tablet models
  * OTD works on Windows, macOS, and Linux
* **osu!lazer note**: Modern `osu!lazer` includes OpenTabletDriver built directly into the game. If you use `osu!lazer`, either use its built-in tablet driver *or* an external driver (standalone OTD or a manufacturer driver)—running both at the same time causes conflicts.

## Drag vs hover

* **Drag** players play with the pen touching the surface of the tablet. Dragging wears down nibs and tablet surfaces quickly, so many drag players use protective tablet covers.
* **Hover** players don't let the pen touch the tablet surface.

## Clicking

There are various **clicking** styles used by osu! players:

* click by using the keyboard (the most common style—typically two keys, such as Z and X, while aiming with the pen)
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

## Examples of real osu! active areas

To give a concrete sense of how small osu! active areas really are, the data below comes from [osuconfigs.com](https://osuconfigs.com/tablets), which tracks sourced tablet setups across hundreds of osu! players.

{% hint style="info" %}
**Data collected: December 2026.** osu! players frequently tweak their tablet areas or switch models, so individual player settings and community medians may change over time. Check [osuconfigs.com](https://osuconfigs.com/tablets) for the latest figures.
{% endhint %}

### Typical (median) active areas by tablet model

| Tablet model | Full active area | Recorded areas | Median osu! area | % of full active area |
| --- | --- | --- | --- | --- |
| **Wacom One by Wacom Small (`CTL-472`)** | 152 × 95 mm (6.0 × 3.7 in) | 204 players | **69 × 45.6 mm** (2.7 × 1.8 in) | ~22% |
| **Wacom One by Wacom Medium (`CTL-672`)** | 216 × 135 mm (8.5 × 5.3 in) | 43 players | **83 × 51.1 mm** (3.3 × 2.0 in) | ~15% |
| **Wacom Intuos Pro Small 2025 (`PTK-470`)** | 187 × 105 mm (7.4 × 4.1 in) | 22 players | **66.3 × 45.4 mm** (2.6 × 1.8 in) | ~15% |
| **Wacom Intuos Pen & Touch Small (`CTH-480`)** | 152 × 95 mm (6.0 × 3.7 in) | — | **85 × 53.1 mm** (3.3 × 2.1 in) | ~31% |

For comparison, a standard credit card is **85.6 × 54 mm**. The median `CTL-472` player uses an active area **smaller than a credit card**, covering barely one-fifth of a tablet that creative users already consider "Small."

### Examples from top players

These well-known players illustrate a realistic range of competitive setups (not extreme outliers):

| Player | Tablet model | Full active area | Player's osu! area | % of full active area |
| --- | --- | --- | --- | --- |
| **mrekk** | Wacom Intuos Pro Small 2025 (`PTK-470`) | 187 × 105 mm | **58 × 45.24 mm** | ~13% |
| **lifeline** | Wacom One by Wacom Small (`CTL-472`) | 152 × 95 mm | **67 × 50.8 mm** | ~24% |
| **chocomint** (Cookiezi) | Wacom Intuos Pen Small (`CTL-480`) | 152 × 95 mm | **74.5 × 62.5 mm** | ~32% |
| **WhiteCat** | Wacom Intuos Pen & Touch Small (`CTH-480`) | 152 × 95 mm | **89.8 × 60.75 mm** | ~38% |
| **Mathi** | Wacom One by Wacom Small (`CTL-472`) | 152 × 95 mm | **110 × 61.88 mm** | ~47% |

Another detail that surprises creative users: artists almost always enable [Force Proportions](../customizing/force-proportions.md) so the tablet's aspect ratio matches a 16:9 (`1.78:1`) monitor and circles don't stretch into ovals. Many osu! players intentionally ignore aspect ratio and use squarer areas (for example, `1.28:1` for mrekk or `1.51:1` for the `CTL-472` median) so vertical movements require less wrist or finger extension.

## Picking a drawing tablet for osu!

More here: [osu! recommendations](../../recs/scenario-recs/osu-recs.md)

## Related

* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
