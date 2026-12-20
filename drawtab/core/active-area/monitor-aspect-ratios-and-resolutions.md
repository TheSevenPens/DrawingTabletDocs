# Analysis of monitor aspect ratios and resolutions

Understanding what monitor aspect ratios and resolutions people actually use is useful across many drawing tablet topics - from why [Force Proportions](../../guides/customizing/force-proportions.md) matters when mapping a `16:10` pen tablet to a `16:9` display, to how common [ultrawide monitors](../../guides/customizing/pen-tablets-with-ultrawide-monitors.md) really are, to contrasting real-world displays with [osu! tablet active area ratios](../../guides/gaming/osu-drawtab-usage-analysis.md).

{% hint style="info" %}
**Data collected: November 2026.** Both datasets are updated monthly; check [StatCounter Global Stats](https://gs.statcounter.com/screen-resolution-stats/desktop/worldwide) and Valve's [Steam Hardware & Software Survey](https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam) for the latest figures.
{% endhint %}

## Data sources and how they differ

No single dataset captures every computer monitor in use, so combining **general web traffic** with **hardware-level telemetry** gives a much clearer picture:

* **[StatCounter Global Stats (Desktop Screen Resolution Worldwide)](https://gs.statcounter.com/screen-resolution-stats/desktop/worldwide)** - tracks **general desktop and laptop users** across more than 3 billion monthly page views on over 1 million websites (not limited to gamers).
  * **Important caveat (CSS pixels vs. physical pixels):** Web analytics record the screen size reported by the browser in **CSS logical pixels** (after OS display scaling), not the panel's native hardware resolution. For example, a `1920×1080` laptop running at Windows' default 125% scaling reports `1536×864`, and a 4K monitor at 200% scaling reports `1920×1080`. Because uniform scaling divides width and height by the same factor, **CSS pixels still preserve the monitor's true aspect ratio**, even though they obscure native pixel resolution.
* **[Steam Hardware & Software Survey](https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam)** - Valve's monthly opt-in survey of PC gaming systems. Unlike web analytics, Steam reads the **native physical display resolution** directly from the OS, making it much cleaner for comparing true `1080p`, `1440p`, `4K`, and ultrawide monitor adoption - though its sample skews toward gaming desktops and gaming laptops rather than office computers.

## Aspect ratio summary: general web users vs. PC gamers

Despite measuring very different audiences with different methods, **both datasets converge on nearly the same aspect ratio distribution**:

* **`16:9` (`1.78:1`) overwhelmingly dominates** at **~81%** of displays (**80.7%** on Steam; **81.9%** of the top 10 named desktop sizes on StatCounter).
* **`16:10` (`1.60:1`) is a clear #2** at **~10% - 12%** (**10.3%** exact `16:10` on Steam, or **11.1%** including notched MacBooks at `1.54:1`; **12.0%** of the top 10 named desktop sizes on StatCounter), driven heavily by laptops and MacBooks.
* **Ultrawides (`21:9` and `32:9`) remain a small niche** at **~4.4%** among PC gamers on Steam (and even smaller among general office/web users, where they fall below StatCounter's top 10 named sizes).
* **Squarer desktop monitors (`4:3`, `5:4`, `3:2`) have nearly disappeared** from mainstream lists, sitting in the small long-tail "Other" bucket.

<figure><img src="../../.gitbook/assets/monitor-aspect-ratios-and-resolutions-comparison.png" alt="Side-by-side comparison of desktop monitor aspect ratios from the November 2026 Steam Hardware Survey and StatCounter Global Stats Worldwide Desktop, showing 16:9 around 81% and 16:10 around 10 to 12% in both datasets"><figcaption><p>Desktop monitor aspect ratios across PC gamers (Steam Hardware Survey, native physical resolution) and general web users (StatCounter Worldwide Desktop, top 10 named sizes in CSS pixels), November 2026.</p></figcaption></figure>

## General desktop web users (StatCounter, November 2026)

In [StatCounter Global Stats](https://gs.statcounter.com/screen-resolution-stats/desktop/worldwide) (November 2026), desktop traffic accounted for 37.5% of worldwide web page views (with mobile at 60.9% and tablets at 1.6%; in the United States, desktop is higher at ~52%).

Across desktop page views worldwide, the **top 10 named resolutions cover 70.95%** of traffic (the remaining 29.05% is "Unknown" at ~9% plus a long tail of smaller/uncommon sizes):

| Rank | Reported CSS resolution | Aspect ratio | Share of all desktop views | Share of top 10 named | What it typically represents |
| --- | --- | --- | --- | --- | --- |
| 1 | `1920×1080` | **16:9** (`1.78:1`) | **32.23%** | 45.4% | Native 1080p desktops/laptops (plus 4K at 200% scaling) |
| 2 | `1536×864` | **16:9** (`1.78:1`) | **8.91%** | 12.6% | `1920×1080` laptops at Windows' default 125% scaling |
| 3 | `1366×768` | **16:9** (`1.78:1`) | **7.18%** | 10.1% | Budget and older 16:9 laptops |
| 4 | `1280×720` | **16:9** (`1.78:1`) | **4.57%** | 6.4% | Native 720p displays or `1920×1080` at 150% scaling |
| 5 | `1280×1200` | `1.07:1` | **4.28%** | 6.0% | Web-traffic / embedded-browser outlier (swings month to month) |
| 6 | `2560×1600` | **16:10** (`1.60:1`) | **3.61%** | 5.1% | 16:10 laptops and monitors |
| 7 | `2560×1440` | **16:9** (`1.78:1`) | **3.51%** | 4.9% | 1440p (QHD) monitors |
| 8 | `1440×900` | **16:10** (`1.60:1`) | **2.98%** | 4.2% | 16:10 laptops (including many scaled MacBook Air/Pro displays) |
| 9 | `1280×800` | **16:10** (`1.60:1`) | **1.95%** | 2.7% | 16:10 laptops and scaled Retina displays |
| 10 | `1600×900` | **16:9** (`1.78:1`) | **1.73%** | 2.4% | Older 16:9 laptops and monitors |

Grouping those top 10 named sizes by aspect ratio:

* **`16:9` (6 of the top 10):** **58.13%** of all desktop views (**81.9%** of the top-10 named share)
* **`16:10` (3 of the top 10):** **8.54%** of all desktop views (**12.0%** of the top-10 named share)
* **Other (`1280×1200` outlier):** **4.28%** of all desktop views (**6.0%** of the top-10 named share)

Regional patterns follow the same `16:9` / `16:10` dominance, with higher-resolution screens slightly more common in North America and Europe. In the **United States** (November 2026), `1920×1080` led at **35.75%**, followed by `1536×864` (5.77%), `1366×768` (5.28%), `1440×900` (4.33%), and `2560×1440` (3.57%) ([StatCounter US](https://gs.statcounter.com/screen-resolution-stats/desktop/united-states-of-america); [Growth Centr summary](https://www.growthcentr.com/most-common-screen-resolutions/)).

## PC gaming displays (Steam Hardware Survey, November 2026)

Valve's [Steam Hardware & Software Survey (November 2026)](https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam) reports native physical resolutions for primary displays across all surveyed PCs (Windows, macOS, and Linux):

| Monitor aspect ratio | Ratio | Share of Steam PCs (Nov 2026) | Native resolutions included |
| --- | --- | --- | --- |
| **16:9** | `1.78:1` | **80.7%** | `1920×1080` (49.92%), `2560×1440` (22.25%), `3840×2160` (5.11%), `1366×768` (2.15%), `1600×900` (0.65%), `1360×768` (0.40%), `1280×720` (0.22%) |
| **16:10** (and near-16:10 laptops) | `1.60:1` (`1.54:1`) | **10.3%** (11.1% w/ notched MacBooks) | `2560×1600` (5.37%), `1920×1200` (3.05%), `1440×900` (0.68%), `2880×1800` (0.54%), `1680×1050` (0.39%), `1280×800` (0.28%); plus MacBook `1470×956` (0.48%) and `1512×982` (0.34%) |
| **21:9 ultrawide** | `~2.38:1` | **3.9%** | `3440×1440` (3.27%), `2560×1080` (0.67%) |
| **32:9 super-ultrawide** | `3.56:1` | **0.4%** | `5120×1440` (0.42%) |
| **Portrait handheld / Other** | various | **3.8%** | `800×1280` (0.52%), Other unlisted (3.29%) |

Looking at **native physical resolution** rather than aspect ratio, `1080p` (`1920×1080`) still sits on half of gaming PCs (**49.9%**), while `1440p` (`2560×1440`) has grown to **22.3%**, `2560×1600` (mostly 16-inch gaming laptops) is **5.4%**, and `4K` (`3840×2160`) sits at **5.1%**.

## Key differences between general web users and PC gamers

* **Aspect ratios are nearly identical:** Whether you look at general desktop web users (StatCounter) or PC gamers (Steam), roughly **4 out of 5 displays are `16:9`** and roughly **1 in 9 are `16:10`**.
* **Physical resolutions skew higher among gamers:** General desktop traffic includes far more everyday and budget laptops (`1366×768` is 7.2% on StatCounter vs. 2.2% on Steam) and far fewer external `1440p` monitors (`2560×1440` is 3.5% on StatCounter vs. 22.3% on Steam) or ultrawide displays (`3440×1440` is 3.3% on Steam and doesn't crack StatCounter's top 10).
* **OS scaling hides high-DPI panels in web stats:** On Windows and macOS, high-resolution laptops and 4K monitors routinely scale down their CSS pixel dimensions (`1536×864`, `1440×900`, `1920×1080`), so StatCounter undercounts native `1440p`/`4K` hardware while still accurately capturing the `16:9` vs. `16:10` split.

## Related

* [Active area aspect ratio](active-area-aspect-ratio.md)
* [Matching aspect ratios with Force Proportions](../../guides/customizing/force-proportions.md)
* [Using pen tablets with ultrawide monitors](../../guides/customizing/pen-tablets-with-ultrawide-monitors.md)
* [Display resolution](../../guides/pen-displays/display-resolution.md)
* [Analysis of drawing tablet usage with osu!](../../guides/gaming/osu-drawtab-usage-analysis.md)
