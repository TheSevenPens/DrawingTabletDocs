# Analysis of drawing tablet usage with osu!

osu! players use drawing tablets very differently from digital artists. Demand from osu! has also kept older, budget small Wacom tablets (like the `CTL-472`, `CTH-480`, and `CTL-480`) in circulation for years and heavily shapes what gamers look for in a small pen tablet.

{% hint style="info" %}
**Key findings (`2026-12-20` snapshot):**
* **One model dominates:** The One by Wacom Small (`CTL-472`) accounts for **42.7%** (285 of 667) of players with a tablet model recorded on `osuconfigs.com`; the top 6 models cover **75.7%**.
* **Tiny mapped areas:** Across 212 recorded `CTL-472` mappings, **66.0%** (140 players) use at most **25%** of the tablet's active area, **95.3%** (202 players) use at most **50%**, and only **3 players (1.4%)** use the full tablet. The median individual coverage is **21.9%** - smaller than a credit card.
* **Narrower-than-16:9 shapes:** Only **29.2%** of recorded `CTL-472` mappings sit within ±3% of `16:9`; **69.3%** are narrower (`< 1.72:1`), with visible clusters around **`16:10`** and **`4:3`** (the shape of the osu! playfield).

**Selection-bias warning:** Hardware and area numbers below come from [osuconfigs.com](https://osuconfigs.com/tablets), a small sample (~667 tablet models, ~486 areas) skewed toward top-ranked, tournament, and streaming `osu!standard` players. Treat these figures as representative of competitive and documented players rather than the entire casual playerbase. Snapshot CSVs and chart scripts are preserved in [DrawTabResearch](https://github.com/TheSevenPens/DrawTabResearch/tree/main/investigations/osu-drawtab-usage).
{% endhint %}

## Key terms

* **Full active area:** The physical sensing area of the tablet digitizer (`width × height` in mm).
* **Mapped area:** The smaller rectangle on the tablet that a player maps to their screen or playfield. Shrinking the mapped area reduces physical pen travel across the screen and magnifies small finger or wrist movements.
* **% coverage:** `100 × (mapped width × mapped height) / (full width × full height)`.

## Top 6 drawing tablets used by osu! players

In the `2026-12-20` snapshot of [osuconfigs.com/tablets](https://osuconfigs.com/tablets) (**667 players** across **52 tablet models**), six models account for **75.7%** (505 players), and the **One by Wacom Small (`CTL-472`)** alone accounts for **42.7%**:

| Rank | Tablet model | Players | % of 667 players |
| --- | --- | --- | --- |
| 1 | [**One by Wacom Small (`CTL-472`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl472) | 285 | 42.7% |
| 2 | [**Wacom Intuos Pen & Touch Small (`CTH-480`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.cth480) | 64 | 9.6% |
| 3 | [**One by Wacom Medium (`CTL-672`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl672) | 54 | 8.1% |
| 4 | [**Wacom Intuos Pen Small (`CTL-480`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl480) | 43 | 6.4% |
| 5 | **Gaomon S620** | 31 | 4.6% |
| 6 | [**Wacom Intuos Pro Small 2025 (`PTK-470`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ptk470) | 28 | 4.2% |

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-top6-tablets.png" alt="Horizontal bar chart of the top 6 drawing tablets used by osu! players plus other 46 models combined, showing One by Wacom Small (CTL-472) at 42.7% and the top 6 at 75.7% of 667 players"><figcaption><p>Share of the top 6 drawing tablets (plus the remaining 46 models combined) across 667 players with a tablet model on record on osuconfigs.com (2026-12-20).</p></figcaption></figure>

## Typical mapped areas by tablet model

The table below lists each model's full active area alongside the representative median dimensions reported on [osuconfigs.com/tablets](https://osuconfigs.com/tablets) (`2026-12-20`). Note that multiplying a model's median width by its median height gives a slightly different percentage than taking the median of each individual player's `% coverage` (shown in the `CTL-472` distribution below).

| Tablet model | Full active area (mm) | Recorded areas | Median width × height (mm) | Product % of full area |
| --- | --- | --- | --- | --- |
| [**One by Wacom Small (`CTL-472`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl472) | 152 × 95 | 213 | **67.0 × 44.4** | 20.6% |
| [**Wacom Intuos Pen & Touch Small (`CTH-480`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.cth480) | 152 × 95 | 47 | **89.8 × 56.1** | 34.9% |
| [**One by Wacom Medium (`CTL-672`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl672) | 216 × 135 | 44 | **82.4 × 50.7** | 14.3% |
| [**Wacom Intuos Pen Small (`CTL-480`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ctl480) | 152 × 95 | 27 | **70.0 × 39.4** | 19.1% |
| **Gaomon S620** | 165.1 × 101.6 | 24 | **67.0 × 41.4** | 16.5% |
| [**Wacom Intuos Pro Small 2025 (`PTK-470`)**](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.tablet.ptk470) | 187 × 105 | 22 | **66.3 × 45.4** | 15.3% |

For comparison, a standard credit card is **85.6 × 54 mm** (`4,622 mm²`). The typical `CTL-472` player uses a mapped area **smaller than a credit card**, covering barely one-fifth of a tablet that creative users already consider "Small."

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-median-area.png" alt="One by Wacom Small (CTL-472) full active area (152 x 95 mm) compared to a typical osu! mapped area (68 x 45 mm, 21.2%) drawn to scale"><figcaption><p>One by Wacom Small (CTL-472) full active area (152 × 95 mm) vs. a typical osu! mapped area (68 × 45 mm, ~21%), drawn to scale.</p></figcaption></figure>

Computing each individual player's `% coverage` across the **212 individual `CTL-472` mappings** in the `2026-12-20` snapshot gives a **median individual coverage of 21.9%** (mean **25.4%**, IQR **16.6% - 28.4%**): **66.0%** (140 players) use 25% or less of the tablet, **95.3%** (202 players) use 50% or less, and only **3 players (1.4%)** use the full 100% surface:

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-histogram.png" alt="Histogram in 2% bins showing individual mapped area as a percentage of the full One by Wacom Small (CTL-472) active area across 212 osu! players"><figcaption><p>Distribution of individual mapped area (% of full 152 × 95 mm active area) across 212 CTL-472 players (2% bins; median individual coverage 21.9%, 2026-12-20).</p></figcaption></figure>

Plotting every recorded `CTL-472` mapping as width vs. height shows both size and shape at once - the dense cluster sits below and to the left of a credit card, while distinct diagonal bands appear along `16:9` and `4:3`:

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-scatter.png" alt="Scatter plot of mapped width vs height in mm for 212 CTL-472 players with reference lines for 16:9, 16:10, 4:3, and 1:1 plus a credit card reference point"><figcaption><p>Mapped width vs. height across 212 CTL-472 players, with aspect-ratio rays (16:9, 16:10, 4:3 playfield, 1:1) and a credit card (85.6 × 54 mm) for scale (2026-12-20).</p></figcaption></figure>

## Examples from top players

These well-known top-ranked players illustrate a realistic range of competitive *area* settings (not extreme area outliers; note that `chocomint`'s record dates from August 2024 and `Mathi`'s from November 2023 on `osuconfigs.com`):

| Player | Tablet model | Full active area (mm) | Mapped area (mm) | % of full area |
| --- | --- | --- | --- | --- |
| **mrekk** | Wacom Intuos Pro Small 2025 (`PTK-470`) | 187 × 105 | **58 × 45.24** | 13.4% |
| **lifeline** | One by Wacom Small (`CTL-472`) | 152 × 95 | **67 × 50.8** | 23.6% |
| **chocomint** (Cookiezi) | Wacom Intuos Pen Small (`CTL-480`) | 152 × 95 | **74.5 × 62.5** | 32.2% |
| **WhiteCat** | Wacom Intuos Pen & Touch Small (`CTH-480`) | 152 × 95 | **89.8 × 60.75** | 37.8% |
| **Mathi** | One by Wacom Small (`CTL-472`) | 152 × 95 | **110 × 61.88** | 47.1% |

Comparing the smallest and largest mapped areas in that table side by side at the same physical scale highlights how wide the range is - even though **mrekk**'s `PTK-470` has a *larger* physical active area (`187 × 105 mm`) than **Mathi**'s `CTL-472` (`152 × 95 mm`), Mathi's mapped area (`6,807 mm²`) is **2.6× larger** than mrekk's (`2,624 mm²`):

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-top-players-comparison.png" alt="Side-by-side to-scale comparison of mrekk's Wacom PTK-470 (187 x 105 mm active area with 58 x 45.24 mm mapped area) and Mathi's One by Wacom Small CTL-472 (152 x 95 mm active area with 110 x 61.88 mm mapped area)"><figcaption><p>mrekk's setup (smallest in the table: 58 × 45.24 mm on a PTK-470) vs. Mathi's setup (largest in the table: 110 × 61.88 mm on a CTL-472), drawn to the same physical mm scale.</p></figcaption></figure>

## Most recorded `CTL-472` mappings are narrower than `16:9`

For general display context, modern desktop monitors are overwhelmingly **`16:9` (`1.78:1`)** - roughly **~81%** are `16:9` and **~10% - 12%** are `16:10` across both PC gaming surveys and general web traffic, while squarer monitors (`< 1.50:1`) have largely disappeared (see [Analysis of monitor aspect ratios and resolutions](../../core/active-area/monitor-aspect-ratios-and-resolutions.md)). Digital artists almost always enable [Force Proportions](../customizing/force-proportions.md) so the tablet's mapped area matches their monitor's aspect ratio.

Looking at the aspect ratios (`width ÷ height`) of the **212 `CTL-472` mappings** (`2026-12-20`), using a ±3% match tolerance (`abs((width / height) / target - 1) <= 0.03`):

* **29.2% (62 players)** sit within ±3% of **`16:9` (`1.78:1`)** - the sharp teal spike on the right of the chart below.
* **69.3% (147 players)** use a mapping **narrower than `16:9`** (`< 1.72:1`), with a **median of `1.52:1`**. That narrower-than-16:9 group includes two notable subsets:
  * **13.2% (28 players)** sit within ±3% of **`16:10` (`1.60:1`)**, the `CTL-472`'s own native active area ratio.
  * **11.8% (25 players)** sit within ±3% of **`4:3` (`1.33:1`)**, matching the shape of the osu! playfield itself (with a prominent cluster around `1.25:1 - 1.35:1`).
* Only **1.4% (3 players)** use a mapping wider than `16:9` (`> 1.83:1`), while a few players use `1:1` squares or portrait ratios (`< 1.0:1`).

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-aspect-ratio.png" alt="Histogram showing the distribution of mapped area aspect ratios (width divided by height) across 212 CTL-472 osu! players, highlighting 16:9, 16:10, and 4:3 playfield clusters"><figcaption><p>Distribution of mapped area aspect ratios (width ÷ height) across 212 CTL-472 players (0.05-wide bins; median 1.52:1, 2026-12-20).</p></figcaption></figure>

### Important caveat: mapping dimensions alone don't prove Force Proportions is off

Recorded tablet dimensions do not tell us *which screen region* a player maps to. Both OpenTabletDriver and `osu!lazer` allow players to map their tablet to the **`4:3` osu! playfield** or a windowed sub-region rather than the entire `16:9` monitor - in which case a `4:3` tablet area *is* proportional (`1:1`).

However, when a player maps a narrower-than-16:9 area to a **full `16:9` monitor**, horizontal movement becomes faster than vertical movement (which many osu! players say they prefer for wide horizontal jumps). For example, mapping **`68 × 45 mm`** (`1.51:1`) to a full `1920 × 1080` screen produces **`28.2 px/mm`** horizontally versus **`24.0 px/mm`** vertically - a circle traced with the pen becomes an ellipse **~18% wider than tall**:

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-distortion-example.png" alt="Worked comparison showing a proportional 80 x 45 mm mapping keeping a circle round on a 1920 x 1080 screen vs. a 68 x 45 mm mapping stretching the circle into an ellipse 18% wider than tall"><figcaption><p>Worked example: mapping 80 × 45 mm (16:9) vs. 68 × 45 mm (1.51:1) to a full 1920 × 1080 screen.</p></figcaption></figure>

## Background: community size and tablet vs. mouse share

### Size of the osu! community

osu! has four game modes, and drawing tablets are only used in **`osu!standard`** (the circle-clicking mode) - `osu!mania`, `osu!taiko`, and `osu!catch` are keyboard-based. Because `osu!stable` and `osu!lazer` are tracked separately and the exact cross-client overlap is unknown, combined unique-player counts are best read as a range from **complete overlap** (`max(lazer, stable)`) to **no overlap** (`lazer + stable`):

| Metric | Figure | As of | Scope and source |
| --- | --- | --- | --- |
| **Registered players (all-time)** | **38,694,513** | 2026-12-20 | Logged-out [osu.ppy.sh/home](https://osu.ppy.sh/home) counter (vast majority dormant). |
| **Active ranked players (`osu!standard`)** | **~2.49 million** | 2025-05-03 | Players holding an active leaderboard rank. Keyboard-only modes (with overlap): ~865k `mania`, ~335k `taiko`, ~245k `catch` ([**r/osugame - Total number of active players in all modes**](https://www.reddit.com/r/osugame/comments/1ke3454/total_number_of_active_players_in_all_modes/) 2025-05-03). |
| **Monthly unique players (MAU)** | **644k** (`lazer` MTD) & **501k** (`stable`) -> **~644k - 1.14M** combined range | 2026-12-20 | [stats.osuck.net](https://stats.osuck.net/) (`osu!lazer`, month-to-date; Oct 2026 peak: 853,119) and [stats.circleclickers.com](https://stats.circleclickers.com/) (`osu!stable`, rolling 30-day as of 2026-12-15: 500,554). |
| **Weekly unique players (WAU)** | **366k** (`lazer`) & **250k** (`stable`) -> **~366k - 616k** combined range | 2026-12-20 | [stats.osuck.net](https://stats.osuck.net/) (`osu!lazer`, 365,603; Sept 2026 peak: 422,476) and [stats.circleclickers.com](https://stats.circleclickers.com/) (`osu!stable`, 250,133 as of 2026-12-19). |
| **Daily unique players (DAU)** | **92k** (`stable`); `lazer` peaked **166k**; **125k** passed-score players (peak day) | 2026-12-20 | [stats.circleclickers.com](https://stats.circleclickers.com/) (`osu!stable` only: 92,414 on 2026-12-20); [stats.osuck.net](https://stats.osuck.net/) (`osu!lazer` peak on 2026-09-19); [osuconfigs.com/stats](https://osuconfigs.com/stats) (124,957 unique `osu!standard` players submitting 1.17M passed scores on 2026-11-28). |
| **Concurrent online peak** | **48,457** (COVID peak) / **~20k** (Sept 2026 surge) | 2021-04 / 2026-09 | Historical concurrent series archived at [arewelazeryet.chiffa.moe/history](https://arewelazeryet.chiffa.moe/history) ([**r/osugame - First ever complete history of osu! user counts**](https://www.reddit.com/r/osugame/comments/1wnfijw/first_ever_complete_history_of_osu_user_counts/) 2026-09-23) and [stats.circleclickers.com](https://stats.circleclickers.com/). |

### Drawing tablet vs. mouse share

There is **no official telemetry** reporting how many osu! players use a drawing tablet versus a mouse across the entire playerbase:

* **Documented setups ([osuconfigs.com/stats](https://osuconfigs.com/stats), `2026-12-20`):** Among **1,337 players** with a documented tablet-or-mouse setup, **83% use a tablet and 17% use a mouse**. Because this sample is heavily skewed toward top-ranked, tournament, and streaming `osu!standard` players, it reflects dedicated competitive players rather than the full playerbase.
* **Casual and overall playerbase:** The true tablet share across all active `osu!standard` players (and the share of beginners who start on a mouse) is **unknown**. The [Osu! Wiki](https://osugame.fandom.com/wiki/Play_style) notes that it is uncommon for a brand-new player to start on a tablet, while also noting that mouse players remain competitive at the very top (at times outnumbering tablet players in the top 5 to 10 in 2024 - 2025).

## Data sources and methodology

| Source | What it measures | Sample / scope | Known biases & caveats | Snapshot date |
| --- | --- | --- | --- | --- |
| [osuconfigs.com](https://osuconfigs.com/tablets) & [/stats](https://osuconfigs.com/stats) | Recorded tablet models, mapped areas, tablet/mouse split, passed-score feed | 1,337 tablet/mouse setups; 667 tablet models; 212 individual `CTL-472` areas | Very small relative to total playerbase; built from Twitch `!area` commands, Liquipedia, community submissions, and an older 2024 database (some entries stale). Skews heavily toward top/streaming players. | 2026-12-20 |
| [stats.osuck.net](https://stats.osuck.net/) | Daily, weekly, and monthly unique players | `osu!lazer` client only | Excludes `osu!stable`; current-month figure is month-to-date. | 2026-12-20 |
| [stats.circleclickers.com](https://stats.circleclickers.com/) | Daily, weekly, and monthly unique players | `osu!stable` client only | Excludes `osu!lazer`. | 2026-12-20 |
| [osu.ppy.sh/home](https://osu.ppy.sh/home) | Lifetime registered accounts | All modes, all-time | Vast majority are dormant accounts. | 2026-12-20 |
| [Analysis of monitor aspect ratios and resolutions](../../core/active-area/monitor-aspect-ratios-and-resolutions.md) | General desktop & PC gaming display aspect ratios | Steam Hardware Survey & StatCounter Worldwide | General PC context; does not directly measure osu! players' monitors. | 2026-11 |
| [DrawTabResearch: osu-drawtab-usage](https://github.com/TheSevenPens/DrawTabResearch/tree/main/investigations/osu-drawtab-usage) | Raw snapshot CSVs, formulas, and chart scripts | Reproducible archive for this page | Preserves the exact `2026-12-20` inputs so figures can be audited or refreshed. | 2026-12-20 |

## Related

* [Using a drawing tablet with osu!](using-drawtabs-with-osu.md)
* [osu! recommendations](../../recs/scenario-recs/osu-recs.md)
* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
* [Analysis of monitor aspect ratios and resolutions](../../core/active-area/monitor-aspect-ratios-and-resolutions.md)
