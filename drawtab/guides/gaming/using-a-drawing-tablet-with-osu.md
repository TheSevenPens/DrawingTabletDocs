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

To give a concrete sense of what tablets osu! players use and how small their active areas really are, the data below comes from [osuconfigs.com](https://osuconfigs.com/tablets). At the time of collection, that dataset covered **646 players** using **52 tablet models**, with **468 active areas** on record.

{% hint style="info" %}
**Data collected: December 2026.** osu! players frequently tweak their tablet areas or switch models, so individual player settings and community medians may change over time. Check [osuconfigs.com](https://osuconfigs.com/tablets) for the latest figures.
{% endhint %}

### Top 6 drawing tablets used by osu! players

Out of the **646 players** with a tablet on record, just six models account for **76.0%** (491 players)—and the Wacom One by Wacom Small (`CTL-472`) alone accounts for **43.0%**:

| Rank | Tablet model | Players | % of 646 players |
| --- | --- | --- | --- |
| 1 | **Wacom One by Wacom Small (`CTL-472`)** | 278 | 43.0% |
| 2 | **Wacom Intuos Pen & Touch Small (`CTH-480`)** | 62 | 9.6% |
| 3 | **Wacom One by Wacom Medium (`CTL-672`)** | 53 | 8.2% |
| 4 | **Wacom Intuos Pen Small (`CTL-480`)** | 41 | 6.3% |
| 5 | **Gaomon S620** | 29 | 4.5% |
| 6 | **Wacom Intuos Pro Small 2025 (`PTK-470`)** | 28 | 4.3% |

### Typical (median) active areas by tablet model

| Tablet model | Full active area | Recorded areas | Median osu! area | % of full active area |
| --- | --- | --- | --- | --- |
| **Wacom One by Wacom Small (`CTL-472`)** | 152 × 95 mm (6.0 × 3.7 in) | 206 | **68 × 45 mm** (2.7 × 1.8 in) | ~21% |
| **Wacom Intuos Pen & Touch Small (`CTH-480`)** | 152 × 95 mm (6.0 × 3.7 in) | 45 | **85 × 53.1 mm** (3.3 × 2.1 in) | ~31% |
| **Wacom One by Wacom Medium (`CTL-672`)** | 216 × 135 mm (8.5 × 5.3 in) | 43 | **83 × 51.1 mm** (3.3 × 2.0 in) | ~15% |
| **Wacom Intuos Pen Small (`CTL-480`)** | 152 × 95 mm (6.0 × 3.7 in) | 24 | **73.6 × 41.4 mm** (2.9 × 1.6 in) | ~21% |
| **Gaomon S620** | 165.1 × 101.6 mm (6.5 × 4.0 in) | 22 | **65.5 × 42.6 mm** (2.6 × 1.7 in) | ~17% |
| **Wacom Intuos Pro Small 2025 (`PTK-470`)** | 187 × 105 mm (7.4 × 4.1 in) | 22 | **66.3 × 45.4 mm** (2.6 × 1.8 in) | ~15% |

For comparison, a standard credit card is **85.6 × 54 mm**. The median `CTL-472` player uses an active area **smaller than a credit card**, covering barely one-fifth of a tablet that creative users already consider "Small."

<figure><img src="../../.gitbook/assets/using-a-drawing-tablet-with-osu-ctl472-median-area.png" alt="Wacom CTL-472 full active area (152 x 95 mm) compared to the median osu! active area (68 x 45 mm, 21.2%) drawn to scale"><figcaption><p>Wacom CTL-472 full active area (152 × 95 mm) vs. the median osu! active area (68 × 45 mm, 21.2%), drawn to scale.</p></figcaption></figure>

Looking at the distribution across all **206 `CTL-472` players** with a recorded active area, **65.0%** (134 players) use 25% or less of the tablet, **95.6%** (197 players) use 50% or less, and only **3 players (1.5%)** use the full 100% area:

<figure><img src="../../.gitbook/assets/using-a-drawing-tablet-with-osu-ctl472-histogram.png" alt="Histogram in 1% bins showing active area as a percentage of the full Wacom CTL-472 active area across 206 osu! players"><figcaption><p>Distribution of active area (% of full 152 × 95 mm tablet) across 206 Wacom CTL-472 players (1% bins; median 22.1%).</p></figcaption></figure>

### Examples from top players

These well-known players illustrate a realistic range of competitive setups (not extreme outliers):

| Player | Tablet model | Full active area | Player's osu! area | % of full active area |
| --- | --- | --- | --- | --- |
| **mrekk** | Wacom Intuos Pro Small 2025 (`PTK-470`) | 187 × 105 mm | **58 × 45.24 mm** | ~13% |
| **lifeline** | Wacom One by Wacom Small (`CTL-472`) | 152 × 95 mm | **67 × 50.8 mm** | ~24% |
| **chocomint** (Cookiezi) | Wacom Intuos Pen Small (`CTL-480`) | 152 × 95 mm | **74.5 × 62.5 mm** | ~32% |
| **WhiteCat** | Wacom Intuos Pen & Touch Small (`CTH-480`) | 152 × 95 mm | **89.8 × 60.75 mm** | ~38% |
| **Mathi** | Wacom One by Wacom Small (`CTL-472`) | 152 × 95 mm | **110 × 61.88 mm** | ~47% |

### Aspect ratios (most players don't use Force Proportions)

Another detail that surprises creative users: artists almost always enable [Force Proportions](../customizing/force-proportions.md) so the tablet's aspect ratio matches a standard 16:9 (`1.78:1`) monitor and circles don't stretch into ovals.

Looking at the aspect ratios (`width ÷ height`) of the **206 Wacom CTL-472 players** with recorded areas, most osu! players do the opposite:

* **Only 28.6% (59 players)** sit within ±3% of **16:9 (`1.78:1`)**—the sharp spike on the right of the chart below.
* **69.9% (144 players)** use an area **squarer than 16:9** (`< 1.72:1`), with a **median of `1.52:1`** and a broad cluster between `1.25:1` and `1.65:1`. (A squarer area makes horizontal movement faster relative to vertical movement, which many players prefer for wide jumps.)
* **13.6% (28 players)** sit near **16:10 (`1.60:1`, ±3%)**, which is the `CTL-472`'s own native active area ratio.
* Only **1.5% (3 players)** use an area wider than 16:9 (`> 1.83:1`), while a few players even use exact `1:1` squares or portrait ratios (`< 1.0:1`).

<figure><img src="../../.gitbook/assets/using-a-drawing-tablet-with-osu-ctl472-aspect-ratio.png" alt="Histogram showing the distribution of active area aspect ratios (width divided by height) across 206 Wacom CTL-472 osu! players"><figcaption><p>Distribution of active area aspect ratios (width ÷ height) across 206 Wacom CTL-472 players (0.05-wide bins; median 1.52:1 vs. 16:9 at 1.78:1).</p></figcaption></figure>

## Picking a drawing tablet for osu!

More here: [osu! recommendations](../../recs/scenario-recs/osu-recs.md)

## Related

* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
