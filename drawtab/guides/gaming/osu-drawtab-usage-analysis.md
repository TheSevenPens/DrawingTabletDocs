# Analysis of drawing tablet usage with osu!

Before looking at which drawing tablets osu! players buy and how they configure them, it helps to establish two baseline questions: **how large is the osu! community**, and **what share of it actually uses a drawing tablet instead of a mouse?** After that, the sections below dig into specific tablet models, active area sizes, and aspect ratios.

{% hint style="info" %}
**Data collected: December 2026.** Player counts fluctuate with streamer spikes and seasonal activity, and osu! players frequently tweak their tablet areas or switch models. Check the linked live trackers and [osuconfigs.com](https://osuconfigs.com/tablets) for the latest figures.
{% endhint %}

## Data sources and limitations

There is no single official osu! telemetry source covering player counts, input devices, and tablet configurations. The numbers on this page combine several public sources, each measuring a different slice of the community:

* **[osuconfigs.com](https://osuconfigs.com/tablets)** (and [osuconfigs.com/stats](https://osuconfigs.com/stats)) - our primary source for **tablet models, active area dimensions, aspect ratios, and tablet-vs-mouse split**, plus live `osu!standard` score volume from the osu! API.
  * **Important caveat on sample size:** Compared to the overall osu! playerbase (roughly a million monthly active players), the `osuconfigs.com` setup dataset is **very small** - at the time of collection it covered **1,294 players** with a tablet-or-mouse setup on record, **646 players** with a specific tablet model, and **468 players** with recorded active area dimensions. It is also heavily skewed toward top-ranked, tournament, and streaming `osu!standard` players rather than casual players. We should be careful not to overgeneralize these figures to the entire osu! playerbase; nonetheless, it is currently the only structured public dataset available for real-world osu! tablet hardware and active areas.
* **[stats.osuck.net](https://stats.osuck.net/)** - real-time unique player tracking (daily, weekly, and monthly) for the **`osu!lazer` client only**. Because `osu!stable` players are not included, total cross-client figures have to be estimated using the `osu!lazer` share of overall play.
* **[arewelazeryet.chiffa.moe/history](https://arewelazeryet.chiffa.moe/history)** - historical concurrent player counts dating back to 2008, built from data provided by osu! creator Dean "peppy" Herbert.
* **[Steam Hardware & Software Survey (November 2026)](https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam)** - Valve's monthly opt-in survey of PC gaming hardware, used here as a baseline for what monitor aspect ratios PC gamers actually use.
* **Community API analyses and reference pages** - including an April 2026 osu! API `playstyle` profile analysis of the top 10,000 `osu!standard` players ([mbalsdon/random-osu-scripts](https://github.com/mbalsdon/random-osu-scripts/tree/main/osu-playstyle-dist)), leaderboard and account-counter analyses on `r/osugame`, [Wikipedia](https://en.wikipedia.org/wiki/Osu!), and the [Osu! Wiki](https://osugame.fandom.com/wiki/Play_style).

## Size of the osu! community

Because osu! has been running since 2007 and forbids multi-accounting, lifetime account numbers are much larger than the active playerbase. It also helps to remember that osu! has **four game modes**, and drawing tablets are only used for **`osu!standard`** (the circle-clicking mode) - `osu!mania`, `osu!taiko`, and `osu!catch` are keyboard-based.

No single official dashboard publishes every metric across both game clients (`osu!stable` and `osu!lazer`), so the table below combines multiple public trackers to bracket the community's size:

| Metric | Late 2026 figure | Scope and sources |
| --- | --- | --- |
| **Lifetime accounts created** | **~40.5 million** (by user ID) | Vast majority are dormant. The logged-out `osu.ppy.sh` homepage counter still shows a lower figure (~20M+) because it was frozen from late 2019 to late 2021 ([ppy/osu-web#8380](https://github.com/ppy/osu-web/issues/8380); [**r/osugame - PSA: The "registered players" counter on the home page is inaccurate**](https://www.reddit.com/r/osugame/comments/1wqnft7/psa_the_registered_players_counter_on_the_home/) 2026-09-26). |
| **Active ranked players (`osu!standard`)** | **~2.49 million** | Players holding an active leaderboard rank as of May 2025. Other modes (keyboard-only, with overlap): ~865k `mania`, ~335k `taiko`, ~245k `catch` ([**r/osugame - Total number of active players in all modes**](https://www.reddit.com/r/osugame/comments/1ke3454/total_number_of_active_players_in_all_modes/) 2025-05-03). |
| **Monthly unique players (MAU)** | **~624k** (`osu!lazer` only) -> **~900k - 1.1M** combined (est.) | [stats.osuck.net](https://stats.osuck.net/) tracks **624,456** monthly unique players on `osu!lazer` (peaking at 853,119 in Oct 2026). Because `osu!lazer` represents roughly 60% - 72% of active play in late 2026 ([osuconfigs.com/stats](https://osuconfigs.com/stats)), adding `osu!stable` (accounting for cross-client overlap) puts total MAU around 900k - 1.1M. |
| **Weekly unique players (WAU)** | **~330k** (`osu!lazer` only) -> **~450k - 550k** combined (est.) | [stats.osuck.net](https://stats.osuck.net/) tracks **330,119** weekly unique players on `osu!lazer` (peaking at 422,476 in Sept 2026); scaled for `osu!stable` as above. |
| **Daily active players (DAU)** | **~90k - 130k / day** (higher on spikes) | [Wikipedia](https://en.wikipedia.org/wiki/Osu!) estimates ~90,000 DAU (Dec 2026). [osuconfigs.com/stats](https://osuconfigs.com/stats) logged **124,957 unique `osu!standard` players** submitting 1.17M passed scores on its busiest day (Nov 28, 2026). During a Sept 2026 Twitch streamer surge, [stats.osuck.net](https://stats.osuck.net/) peaked at 166,422 daily unique players on `osu!lazer` alone. |
| **Concurrent online players** | **~11k - 17k** typical (peaks ~20k) | Down from the COVID-era peak of nearly **50k** concurrent in 2020 - 2021; historical concurrent data back to 2008 is archived at [arewelazeryet.chiffa.moe/history](https://arewelazeryet.chiffa.moe/history) ([**r/osugame - First ever complete history of osu! user counts**](https://www.reddit.com/r/osugame/comments/1wnfijw/first_ever_complete_history_of_osu_user_counts/) 2026-09-23). |

## Drawing tablet vs. mouse share

There is **no official telemetry** reporting how many osu! players use a drawing tablet versus a mouse across the entire playerbase. Available numbers depend heavily on which slice of the community is sampled, so it is best to think in terms of **upper and lower bounds** by player tier:

* **Upper bound - competitive and documented players (~80% - 83% tablet):**
  * On [osuconfigs.com/stats](https://osuconfigs.com/stats) (**1,294 players** with setups on record, skewed toward top-ranked, tournament, and streaming `osu!standard` players), the split is **83% tablet / 17% mouse**.
  * An April 2026 analysis of osu! API profile `playstyle` tags across the **top 10,000 `osu!standard` players** found roughly **~60% listing tablet** versus **~15% listing mouse**, with the remaining ~25% leaving their profile tag unset or listing multiple devices ([**r/osugame - Mouse vs. Tablet - a statistical analysis**](https://www.reddit.com/r/osugame/comments/1sezkly/mouse_vs_tablet_a_statistical_analysis/) 2026-04-08; dataset and scripts at [mbalsdon/random-osu-scripts](https://github.com/mbalsdon/random-osu-scripts/tree/main/osu-playstyle-dist)). Among top-10k players who declare a single aiming device, that is also roughly an **80/20 tablet-to-mouse split**.
  * *Nuance at the very top:* High tablet adoption reflects community preference rather than a hard skill ceiling - mouse players have had a strong resurgence at the top of the leaderboard, at times outnumbering tablet players in the top 5 to 10 in 2024 - 2025 ([Osu! Wiki: Play style](https://osugame.fandom.com/wiki/Play_style)).
* **Lower bound - casual and overall playerbase (unmeasured, likely majority mouse):**
  * Almost every new `osu!standard` player starts on a mouse, since few people buy a drawing tablet before trying a free game ([Osu! Wiki: Play style](https://osugame.fandom.com/wiki/Play_style)).
  * Because the ~1M monthly active / ~2.5M ranked `osu!standard` population is heavily weighted toward casual 6- and 7-digit players, the overall tablet share across *all* active players is almost certainly much lower than the ~80% seen in the top 10,000.

**Takeaway:** Among invested, competitive `osu!standard` players, roughly **4 out of 5 (~80%)** use a drawing tablet. Across the broader active community (casual through competitive), the exact percentage is unknown, but combining ~900k - 1.1M monthly active players (most of them in `osu!standard`) with a lower overall tablet adoption rate suggests an active osu! drawing-tablet user base plausibly in the **hundreds of thousands** globally - a large enough niche to meaningfully influence demand for specific budget pen tablets.

## Top 6 drawing tablets used by osu! players

To see which specific drawing tablets osu! players use, how small their active areas really are, and how they configure aspect ratios, the sections below use data from [osuconfigs.com](https://osuconfigs.com/tablets). At the time of collection, that dataset covered **646 players** using **52 tablet models**, with **468 active areas** on record.

Out of those **646 players**, just six models account for **76.0%** (491 players) - and the Wacom One by Wacom Small (`CTL-472`) alone accounts for **43.0%**:

| Rank | Tablet model | Players | % of 646 players |
| --- | --- | --- | --- |
| 1 | **Wacom One by Wacom Small (`CTL-472`)** | 278 | 43.0% |
| 2 | **Wacom Intuos Pen & Touch Small (`CTH-480`)** | 62 | 9.6% |
| 3 | **Wacom One by Wacom Medium (`CTL-672`)** | 53 | 8.2% |
| 4 | **Wacom Intuos Pen Small (`CTL-480`)** | 41 | 6.3% |
| 5 | **Gaomon S620** | 29 | 4.5% |
| 6 | **Wacom Intuos Pro Small 2025 (`PTK-470`)** | 28 | 4.3% |

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-top6-tablets.png" alt="Horizontal bar chart of the top 6 drawing tablets used by osu! players plus other 46 models combined, showing Wacom CTL-472 at 43.0% and the top 6 at 76.0% of 646 players"><figcaption><p>Share of the top 6 drawing tablets (plus the remaining 46 models combined) across 646 players with a tablet model on record on osuconfigs.com.</p></figcaption></figure>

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

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-median-area.png" alt="Wacom CTL-472 full active area (152 x 95 mm) compared to the median osu! active area (68 x 45 mm, 21.2%) drawn to scale"><figcaption><p>Wacom CTL-472 full active area (152 × 95 mm) vs. the median osu! active area (68 × 45 mm, 21.2%), drawn to scale.</p></figcaption></figure>

Looking at the distribution across all **206 `CTL-472` players** with a recorded active area, **65.0%** (134 players) use 25% or less of the tablet, **95.6%** (197 players) use 50% or less, and only **3 players (1.5%)** use the full 100% area:

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-histogram.png" alt="Histogram in 1% bins showing active area as a percentage of the full Wacom CTL-472 active area across 206 osu! players"><figcaption><p>Distribution of active area (% of full 152 × 95 mm tablet) across 206 Wacom CTL-472 players (1% bins; median 22.1%).</p></figcaption></figure>

## Examples from top players

These well-known players illustrate a realistic range of competitive setups (not extreme outliers):

| Player | Tablet model | Full active area | Player's osu! area | % of full active area |
| --- | --- | --- | --- | --- |
| **mrekk** | Wacom Intuos Pro Small 2025 (`PTK-470`) | 187 × 105 mm | **58 × 45.24 mm** | ~13% |
| **lifeline** | Wacom One by Wacom Small (`CTL-472`) | 152 × 95 mm | **67 × 50.8 mm** | ~24% |
| **chocomint** (Cookiezi) | Wacom Intuos Pen Small (`CTL-480`) | 152 × 95 mm | **74.5 × 62.5 mm** | ~32% |
| **WhiteCat** | Wacom Intuos Pen & Touch Small (`CTH-480`) | 152 × 95 mm | **89.8 × 60.75 mm** | ~38% |
| **Mathi** | Wacom One by Wacom Small (`CTL-472`) | 152 × 95 mm | **110 × 61.88 mm** | ~47% |

Comparing the smallest and largest mapped areas in that table side by side at the same physical scale highlights how wide the range is - even though **mrekk**'s `PTK-470` has a *larger* physical active area (`187 × 105 mm`) than **Mathi**'s `CTL-472` (`152 × 95 mm`), Mathi's mapped osu! area (`6,807 mm²`) is **2.6× larger** than mrekk's (`2,624 mm²`):

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-top-players-comparison.png" alt="Side-by-side to-scale comparison of mrekk's Wacom PTK-470 (187 x 105 mm active area with 58 x 45.24 mm mapped area) and Mathi's Wacom CTL-472 (152 x 95 mm active area with 110 x 61.88 mm mapped area)"><figcaption><p>mrekk's setup (smallest in the table: 58 × 45.24 mm on a PTK-470) vs. Mathi's setup (largest in the table: 110 × 61.88 mm on a CTL-472), drawn to the same physical mm scale.</p></figcaption></figure>

## Aspect ratios (most players don't use Force Proportions)

Another detail that surprises creative users: artists almost always enable [Force Proportions](../customizing/force-proportions.md) so the tablet's active area matches their monitor's aspect ratio and circles don't stretch into ovals.

### Baseline: what monitor aspect ratios do PC gamers actually use?

To see how unusual osu! tablet aspect ratios are, it helps to first look at the displays PC gamers actually play on. Grouping every primary display resolution in Valve's [Steam Hardware & Software Survey (November 2026)](https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam) by aspect ratio shows how overwhelmingly **16:9** desktop gaming displays are:

| Monitor aspect ratio | Ratio | Share of Steam PCs (Nov 2026) | Main resolutions included |
| --- | --- | --- | --- |
| **16:9** | `1.78:1` | **80.7%** | `1920×1080` (49.9%), `2560×1440` (22.3%), `3840×2160` (5.1%), `1366×768` (2.2%), `1600×900` (0.7%), `1360×768` (0.4%), `1280×720` (0.2%) |
| **16:10** (and near-16:10 laptops) | `1.60:1` (`1.54:1`) | **10.3%** (11.1% w/ notched MacBooks) | `2560×1600` (5.4%), `1920×1200` (3.1%), `1440×900` (0.7%), `2880×1800` (0.5%), `1680×1050` (0.4%), `1280×800` (0.3%); plus MacBook `1470×956` / `1512×982` (0.8%) |
| **21:9 ultrawide** | `~2.38:1` | **3.9%** | `3440×1440` (3.3%), `2560×1080` (0.7%) |
| **32:9 super-ultrawide** | `3.56:1` | **0.4%** | `5120×1440` (0.4%) |
| **Portrait handheld / Other** | various | **3.8%** | `800×1280` (0.5%), Other unlisted (3.3%) |

Direct measurements from osu! replays point to the same 16:9-heavy reality: across **60,343 measured replays** on [osuconfigs.com/stats](https://osuconfigs.com/stats), `1080 px` tall (63.5%) and `1440 px` tall (11.4%) account for three-quarters of all plays.

### What osu! players actually configure on the `CTL-472`

If osu! players matched their tablet areas to their monitors the way creative users do, we would expect a massive spike at **16:9 (`1.78:1`, ~81%)**, a smaller bump at **16:10 (`1.60:1`, ~10%)**, and almost nothing squarer than `1.50:1`.

Looking at the actual aspect ratios (`width ÷ height`) of the **206 Wacom CTL-472 players** with recorded areas, the distribution looks completely different:

* **Only 28.6% (59 players)** sit within ±3% of **16:9 (`1.78:1`)** - a clear spike on the right of the chart below, but nowhere near the ~81% share of 16:9 monitors.
* **69.9% (144 players)** use an area **squarer than 16:9** (`< 1.72:1`), with a **median of `1.52:1`** and a broad plateau between `1.25:1` and `1.65:1` - a shape range that barely exists among modern desktop monitors. (A squarer area makes horizontal movement faster relative to vertical movement, which many players prefer for wide jumps.)
* **13.6% (28 players)** sit near **16:10 (`1.60:1`, ±3%)**, which is both a common laptop display ratio and the `CTL-472`'s own native active area ratio.
* Only **1.5% (3 players)** use an area wider than 16:9 (`> 1.83:1`) - even though ~4.4% of gaming monitors are ultrawide - while a few players even use exact `1:1` squares or portrait ratios (`< 1.0:1`).

<figure><img src="../../.gitbook/assets/osu-drawtab-usage-analysis-ctl472-aspect-ratio.png" alt="Histogram showing the distribution of active area aspect ratios (width divided by height) across 206 Wacom CTL-472 osu! players"><figcaption><p>Distribution of active area aspect ratios (width ÷ height) across 206 Wacom CTL-472 players (0.05-wide bins; median 1.52:1 vs. 16:9 at 1.78:1).</p></figcaption></figure>

## Related

* [Using a drawing tablet with osu!](using-drawtabs-with-osu.md)
* [osu! recommendations](../../recs/scenario-recs/osu-recs.md)
* [Gaming with a drawing tablet](../../basics/scenarios/gaming.md)
