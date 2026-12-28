# Analysis of drawing tablet usage with osu!

## Overview



Here are some key findings:

* The One by Wacom Small (`CTL-472`) seems to be the most popular drawing tablet used.
* Only 6 drawing tablet models account for about 75% of the tablets used.
* In general, osu! players prefer smaller tablets, and more interestingly, they tend to use smaller active areas than you would expect - because they only use a portion of the full active area available to them.

## Data

**An important caveat:** Some of the data I have is based on limited user data, so there may be some selection bias.

**osuconfigs data source** - Note that this data is based on the `2026-12-20` snapshot of [osuconfigs.com/tablets](https://osuconfigs.com/tablets), which includes data across 667 players.

## Drivers

* Players often do not use manufacturer **drivers**. Instead, they use [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) because:
  * OTD avoids the extra software smoothing and pipeline overhead that many manufacturer drivers add (note: OTD cannot remove hardware/firmware smoothing built into the tablet itself, which is why players are picky about specific tablet models<mark style="color:orange;">; see also [Firmware hacking](../customizing/firmware-hacking.md)</mark>)
  * OTD is highly customizable through its plug-in system
  * OTD works across many tablet models
  * OTD works on Windows, macOS, and Linux
* **osu!lazer note**: Modern `osu!lazer` includes OpenTabletDriver built directly into the game. If you use `osu!lazer`, either use its built-in tablet driver _or_ an external driver (standalone OTD or a manufacturer driver) - running both at the same time causes conflicts.

## Drag vs hover

* **Drag** players play with the pen touching the surface of the tablet. Dragging wears down nibs and tablet surfaces quickly, so many drag players use protective tablet covers.
* **Hover** players don't let the pen touch the tablet surface.

## Clicking

There are various **clicking** styles used by osu! players:

* click by using the keyboard (the most common style - typically two keys, such as Z and X, while aiming with the pen)
* click by tapping the pen on the tablet
* click by alternating between pen tapping and keyboard presses

Most players who click with the keyboard disable mouse/pen-tip buttons inside osu! (for example, pressing `F10` in osu! stable) so dragging the pen on the tablet doesn't trigger accidental clicks.

## Tablets used

NOTE: based on `osuconfigs.com` data

| Rank | Tablet model                                                                                                                    | Players | % of 667 players |
| ---- | ------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------------- |
| 1    | [**One by Wacom Small (`CTL-472`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl472)             | 285     | 42.7%            |
| 2    | [**Wacom Intuos Pen & Touch Small (`CTH-480`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.cth480) | 64      | 9.6%             |
| 3    | [**One by Wacom Medium (`CTL-672`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl672)            | 54      | 8.1%             |
| 4    | [**Wacom Intuos Pen Small (`CTL-480`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl480)         | 43      | 6.4%             |
| 5    | **Gaomon S620**                                                                                                                 | 31      | 4.6%             |
| 6    | [**Wacom Intuos Pro Small 2025 (`PTK-470`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ptk470)    | 28      | 4.2%             |

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-top6-tablets.png" alt="Horizontal bar chart of the top 6 drawing tablets used by osu! players plus other 46 models combined, showing One by Wacom Small (CTL-472) at 42.7% and the top 6 at 75.7% of 667 players"><figcaption><p>Share of the top 6 drawing tablets (plus the remaining 46 models combined) across 667 players with a tablet model on record on osuconfigs.com (2026-12-20).</p></figcaption></figure>

## Typically osu! players only use a small active area

osu! players rarely use 100% of the active area. In fact, it's quite common for them to use less than 30%, or sometimes even less than 20% of the active area. And this is with tablets that are small in the first place.

| Tablet model                                                                                                                    | Full active area (mm) | Recorded areas | Median width × height (mm) | Product % of full area |
| ------------------------------------------------------------------------------------------------------------------------------- | --------------------- | -------------- | -------------------------- | ---------------------- |
| [**One by Wacom Small (`CTL-472`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl472)             | 152 × 95              | 213            | **67.0 × 44.4**            | 20.6%                  |
| [**Wacom Intuos Pen & Touch Small (`CTH-480`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.cth480) | 152 × 95              | 47             | **89.8 × 56.1**            | 34.9%                  |
| [**One by Wacom Medium (`CTL-672`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl672)            | 216 × 135             | 44             | **82.4 × 50.7**            | 14.3%                  |
| [**Wacom Intuos Pen Small (`CTL-480`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl480)         | 152 × 95              | 27             | **70.0 × 39.4**            | 19.1%                  |
| **Gaomon S620**                                                                                                                 | 165.1 × 101.6         | 24             | **67.0 × 41.4**            | 16.5%                  |
| [**Wacom Intuos Pro Small 2025 (`PTK-470`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ptk470)    | 187 × 105             | 22             | **66.3 × 45.4**            | 15.3%                  |

To better understand these numbers and put them into human scale, consider that a standard credit card is about 85.6 × 54 mm. So many osu! players are using an active area that's smaller than a credit card.

To help visualize this, the diagram below shows a tablet, including its bezel, and you can see the full active area of the tablet. In the middle, you'll see a rectangle representing the median active area used, which in this case is about 21% of the tablet's full active area. And this is smaller than a credit card.

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-median-area.png" alt="One by Wacom Small (CTL-472) full active area (152 x 95 mm) compared to a typical osu! mapped area (68 x 45 mm, 21.2%) drawn to scale"><figcaption><p>One by Wacom Small (CTL-472) full active area (152 × 95 mm) vs. a typical osu! mapped area (68 × 45 mm, ~21%), drawn to scale.</p></figcaption></figure>

Looking across the distribution of active areas for the most popular osu! tablet - the One by Wacom Small (`CTL-472`, 212 recorded areas) - two-thirds of players (**66%**) use a quarter or less of the tablet, **95%** use half or less, and only **3 players (1.4%)** use the full active area. You can see how rare it is for someone to use the full active area, or even more than 70% - and again, this is on a tablet that is already small to begin with.

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-histogram.png" alt="Histogram in 2% bins showing individual mapped area as a percentage of the full One by Wacom Small (CTL-472) active area across 212 osu! players"><figcaption><p>Distribution of individual mapped area (% of full 152 × 95 mm active area) across 212 CTL-472 players (2% bins; median individual coverage 21.9%, 2026-12-20).</p></figcaption></figure>

## Examples from top players

Here are some examples from well-known top-ranked osu! players. These numbers give you a realistic range of the kind of active areas that are actually being used.

| Player                   | Tablet model                               | Full active area (mm) | Mapped area (mm) | % of full area |
| ------------------------ | ------------------------------------------ | --------------------- | ---------------- | -------------- |
| **mrekk**                | Wacom Intuos Pro Small 2025 (`PTK-470`)    | 187 × 105             | **58 × 45.24**   | 13.4%          |
| **lifeline**             | One by Wacom Small (`CTL-472`)             | 152 × 95              | **67 × 50.8**    | 23.6%          |
| **chocomint** (Cookiezi) | Wacom Intuos Pen Small (`CTL-480`)         | 152 × 95              | **74.5 × 62.5**  | 32.2%          |
| **WhiteCat**             | Wacom Intuos Pen & Touch Small (`CTH-480`) | 152 × 95              | **89.8 × 60.75** | 37.8%          |
| **Mathi**                | One by Wacom Small (`CTL-472`)             | 152 × 95              | **110 × 61.88**  | 47.1%          |

Below, we compare the smallest active area in this table to the largest. Even among elite players, there's quite a difference in size.

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-top-players-comparison.png" alt="Side-by-side to-scale comparison of mrekk&#x27;s Wacom PTK-470 (187 x 105 mm active area with 58 x 45.24 mm mapped area) and Mathi&#x27;s One by Wacom Small CTL-472 (152 x 95 mm active area with 110 x 61.88 mm mapped area)"><figcaption><p>mrekk's setup (smallest in the table: 58 × 45.24 mm on a PTK-470) vs. Mathi's setup (largest in the table: 110 × 61.88 mm on a CTL-472), drawn to the same physical mm scale.</p></figcaption></figure>

## Active area aspect ratio

For drawing tablets, we typically expect users to use [Force Proportions](../customizing/force-proportions.md) to ensure that the active area of their tablet is proportionally matched to their monitor. For an artist, this prevents their strokes from being distorted.

Because 16:9 aspect ratio monitors are the most popular, and 16:10 is also a somewhat popular aspect ratio, we would naturally expect to see a similar pattern for osu! players when they use a portion of their active area. We would assume they try to match that proportionally to their monitor.

However, what we observe is that while they do often map their active area proportionally to 16:9, it's far less common than we'd imagine. And we see lots of players mapping to 4:3 or even sometimes 1:1, which is most likely not proportional to their monitors because only very old monitors have such proportions.

Below is an example for the One by Wacom Small (`CTL-472`). Each diagonal line plotted represents an aspect ratio. You can clearly see how some of the aspect ratios cluster around 4:3 or sometimes 1:1, and you'll also notice that many of the data points don't cleanly align with any of the popular aspect ratios.

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-scatter.png" alt="Scatter plot of mapped width vs height in mm for 212 CTL-472 players with reference lines for 16:9, 16:10, 4:3, and 1:1 plus a credit card reference point"><figcaption><p>Mapped width vs. height across 212 CTL-472 players, with aspect-ratio rays (16:9, 16:10, 4:3 playfield, 1:1) and a credit card (85.6 × 54 mm) for scale (2026-12-20).</p></figcaption></figure>

## Most recorded `CTL-472` mappings are narrower than `16:9`

Focusing on the One by Wacom Small (`CTL-472`), below you can see the distribution of aspect ratios. While we do see some players use an aspect ratio that matches 16:9 or 16:10, about half of the data is from active areas that are not as wide as those two - they are more square, and they don't correspond to the aspect ratios of popular monitors.

What we would normally have expected to see for, let's say, an artist would be a strong peak at 16:9 and 16:10, because based on our [monitor aspect ratio data](../../core/active-area/monitor-aspect-ratios-and-resolutions.md), about 80% of monitors are 16:9 and about 11% are 16:10.

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-aspect-ratio.png" alt="Histogram showing the distribution of mapped area aspect ratios (width divided by height) across 212 CTL-472 osu! players, highlighting 16:9, 16:10, and 4:3 playfield clusters"><figcaption><p>Distribution of mapped area aspect ratios (width ÷ height) across 212 CTL-472 players (0.05-wide bins; median 1.52:1, 2026-12-20).</p></figcaption></figure>

### Important caveat: Is distortion actually happening?

One complicating factor is that both OpenTabletDriver and `osu!lazer` allow players to map their tablet to a windowed region instead of the entire monitor. So it is possible in theory for an osu! player to use a 4:3 aspect ratio and have it be proportional, because the subregion they're using is also 4:3. I don't know of any way to get data about this, however.

### Motivations for these unusual aspect ratios

It does seem to be the case, at least, that some users deliberately do this because the distortion it gives is useful or beneficial for them - they might prefer that moving horizontally on the tablet produces a wider jump on the monitor.

## Background

### Size of the osu! community

Over time, there have been almost 40 million registered players of osu!, and it seems that about 2.5 million are active ranked players, with monthly active users (MAU) falling between about 600,000 and 1 million active players.

### Drawing tablet vs. mouse share

It is very hard to know exactly how many players are using tablets versus a mouse because there is no official telemetry from the game. Looking at `osuconfigs.com`, 83% of recorded setups use a tablet and 17% use a mouse - though keep in mind that the `osuconfigs.com` data is skewed toward top-ranked competitive players.

It is widely believed, as stated on the [osu! Wiki](https://osugame.fandom.com/wiki/Play_style), that new players to osu! do not start with a tablet, but instead with a mouse. And in fact, some mouse players stay competitive, even in recent times. So it is not as if having a tablet is a prerequisite to be competitive at a high level.

## Data sources and methodology

| Source                                                                                                                           | What it measures                                                            | Sample / scope                                                               | Known biases & caveats                                                                                                                                                                                       | Snapshot date |
| -------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------- |
| [osuconfigs.com](https://osuconfigs.com/tablets) & [/stats](https://osuconfigs.com/stats)                                        | Recorded tablet models, mapped areas, tablet/mouse split, passed-score feed | 1,337 tablet/mouse setups; 667 tablet models; 212 individual `CTL-472` areas | Very small relative to total playerbase; built from Twitch `!area` commands, Liquipedia, community submissions, and an older 2024 database (some entries stale). Skews heavily toward top/streaming players. | 2026-12-20    |
| [stats.osuck.net](https://stats.osuck.net/)                                                                                      | Daily, weekly, and monthly unique players                                   | `osu!lazer` client only                                                      | Excludes `osu!stable`; current-month figure is month-to-date.                                                                                                                                                | 2026-12-20    |
| [stats.circleclickers.com](https://stats.circleclickers.com/)                                                                    | Daily, weekly, and monthly unique players                                   | `osu!stable` client only                                                     | Excludes `osu!lazer`.                                                                                                                                                                                        | 2026-12-20    |
| [osu.ppy.sh/home](https://osu.ppy.sh/home)                                                                                       | Lifetime registered accounts                                                | All modes, all-time                                                          | Vast majority are dormant accounts.                                                                                                                                                                          | 2026-12-20    |
| [Analysis of monitor aspect ratios and resolutions](../../core/active-area/monitor-aspect-ratios-and-resolutions.md)             | General desktop & PC gaming display aspect ratios                           | Steam Hardware Survey & StatCounter Worldwide                                | General PC context; does not directly measure osu! players' monitors.                                                                                                                                        | 2026-11       |
| [DrawTabResearch: osu-drawtab-usage](https://github.com/TheSevenPens/DrawTabResearch/tree/main/investigations/osu-drawtab-usage) | Raw snapshot CSVs, formulas, and chart scripts                              | Reproducible archive for this page                                           | Preserves the exact `2026-12-20` inputs so figures can be audited or refreshed.                                                                                                                              | 2026-12-20    |

## Related

* [Using a drawing tablet with osu!](using-drawtabs-with-osu.md)
* [osu! recommendations](../../recs/scenario-recs/osu-recs.md)
* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
* [Analysis of monitor aspect ratios and resolutions](../../core/active-area/monitor-aspect-ratios-and-resolutions.md)
