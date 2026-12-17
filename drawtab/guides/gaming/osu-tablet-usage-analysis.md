# Analysis of drawing tablet usage with osu!

To give a concrete sense of what drawing tablets osu! players use, how small their active areas really are, and how they configure aspect ratios, the data below comes from [osuconfigs.com](https://osuconfigs.com/tablets). At the time of collection, that dataset covered **646 players** using **52 tablet models**, with **468 active areas** on record.

{% hint style="info" %}
**Data collected: December 2026.** osu! players frequently tweak their tablet areas or switch models, so individual player settings and community medians may change over time. Check [osuconfigs.com](https://osuconfigs.com/tablets) for the latest figures.
{% endhint %}

## Top 6 drawing tablets used by osu! players

Out of the **646 players** with a tablet on record, just six models account for **76.0%** (491 players)—and the Wacom One by Wacom Small (`CTL-472`) alone accounts for **43.0%**:

| Rank | Tablet model | Players | % of 646 players |
| --- | --- | --- | --- |
| 1 | **Wacom One by Wacom Small (`CTL-472`)** | 278 | 43.0% |
| 2 | **Wacom Intuos Pen & Touch Small (`CTH-480`)** | 62 | 9.6% |
| 3 | **Wacom One by Wacom Medium (`CTL-672`)** | 53 | 8.2% |
| 4 | **Wacom Intuos Pen Small (`CTL-480`)** | 41 | 6.3% |
| 5 | **Gaomon S620** | 29 | 4.5% |
| 6 | **Wacom Intuos Pro Small 2025 (`PTK-470`)** | 28 | 4.3% |

## Typical (median) active areas by tablet model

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

## Examples from top players

These well-known players illustrate a realistic range of competitive setups (not extreme outliers):

| Player | Tablet model | Full active area | Player's osu! area | % of full active area |
| --- | --- | --- | --- | --- |
| **mrekk** | Wacom Intuos Pro Small 2025 (`PTK-470`) | 187 × 105 mm | **58 × 45.24 mm** | ~13% |
| **lifeline** | Wacom One by Wacom Small (`CTL-472`) | 152 × 95 mm | **67 × 50.8 mm** | ~24% |
| **chocomint** (Cookiezi) | Wacom Intuos Pen Small (`CTL-480`) | 152 × 95 mm | **74.5 × 62.5 mm** | ~32% |
| **WhiteCat** | Wacom Intuos Pen & Touch Small (`CTH-480`) | 152 × 95 mm | **89.8 × 60.75 mm** | ~38% |
| **Mathi** | Wacom One by Wacom Small (`CTL-472`) | 152 × 95 mm | **110 × 61.88 mm** | ~47% |

## Aspect ratios (most players don't use Force Proportions)

Another detail that surprises creative users: artists almost always enable [Force Proportions](../customizing/force-proportions.md) so the tablet's aspect ratio matches a standard 16:9 (`1.78:1`) monitor and circles don't stretch into ovals.

Looking at the aspect ratios (`width ÷ height`) of the **206 Wacom CTL-472 players** with recorded areas, most osu! players do the opposite:

* **Only 28.6% (59 players)** sit within ±3% of **16:9 (`1.78:1`)**—the sharp spike on the right of the chart below.
* **69.9% (144 players)** use an area **squarer than 16:9** (`< 1.72:1`), with a **median of `1.52:1`** and a broad cluster between `1.25:1` and `1.65:1`. (A squarer area makes horizontal movement faster relative to vertical movement, which many players prefer for wide jumps.)
* **13.6% (28 players)** sit near **16:10 (`1.60:1`, ±3%)**, which is the `CTL-472`'s own native active area ratio.
* Only **1.5% (3 players)** use an area wider than 16:9 (`> 1.83:1`), while a few players even use exact `1:1` squares or portrait ratios (`< 1.0:1`).

<figure><img src="../../.gitbook/assets/using-a-drawing-tablet-with-osu-ctl472-aspect-ratio.png" alt="Histogram showing the distribution of active area aspect ratios (width divided by height) across 206 Wacom CTL-472 osu! players"><figcaption><p>Distribution of active area aspect ratios (width ÷ height) across 206 Wacom CTL-472 players (0.05-wide bins; median 1.52:1 vs. 16:9 at 1.78:1).</p></figcaption></figure>

## Related

* [Using a drawing tablet with osu!](using-a-drawing-tablet-with-osu.md)
* [osu! recommendations](../../recs/scenario-recs/osu-recs.md)
* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
