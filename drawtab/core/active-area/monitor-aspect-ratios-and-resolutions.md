# Analysis of monitor aspect ratios and resolutions

## Overview

As of late 2026, although there are many monitor aspect ratios in use, the two most popular are 16:9 and 16:10, with 16:9 being the most popular - with about 80% of displays using a 16:9 aspect ratio.

## About the data

2 data sets were examined to determine the popularity of resolutions and aspect ratios.

* [StatCounter Global Stats](https://gs.statcounter.com/screen-resolution-stats/desktop/worldwide)&#x20;
* [Steam Hardware & Software Survey](https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam)&#x20;

Both of these data sets are updated monthly. So if you want the latest figures, click on the links above.

We don't have a single data set that captures all the information we need. So we have to combine both these sources to get a clearer picture.

* [**StatCounter Global Stats (Desktop Screen Resolution Worldwide)**](https://gs.statcounter.com/screen-resolution-stats/desktop/worldwide) - tracks **general desktop and laptop users** across more than 3 billion monthly page views on over 1 million websites. This data set counts all web usage and is not limited to just gamers.
  * The data recorded here uses the units of CSS logical pixels and not a display panel's native hardware resolution. Despite that, these CSS pixels preserve the monitor's true aspect ratio. So we do get information about aspect ratio cleanly here, even if we can't say something stronger about the exact resolutions.
* [**Steam Hardware & Software Survey**](https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam) - Valve's monthly opt-in survey of PC gaming systems. This data does include the native displayed resolution as reported by the operating system. However, as you can imagine, because this information comes from Valve, the data is highly skewed toward gaming scenarios rather than general usage or artistic usage.

## Aspect ratio summary

Although these data sets talk about two distinct audiences and use different methods, they align very closely on The popularity of aspect ratios.

* A 16:9 aspect ratio is the most popular aspect ratio, and is used a little over 80% of the time.
* A 16:10 aspect ratio is a distant second and accounts for about 11% of the usage.
* Ultra-wide displays with aspect ratios like 21:9 and 32:9 are very niche and account for about 4.5% of PC gamers, according to Steam.
* Older aspect ratios, such as 4:3, 5:4, and 3:2, have a vanishingly small share.

<figure><img src="../../.gitbook/assets/monitor-aspect-ratios-and-resolutions-comparison.png" alt="Side-by-side comparison of desktop monitor aspect ratios from the November 2026 Steam Hardware Survey and StatCounter Global Stats Worldwide Desktop, showing 16:9 around 81% and 16:10 around 10 to 12% in both datasets"><figcaption><p>Desktop monitor aspect ratios across PC gamers (Steam Hardware Survey, native physical resolution) and general web users (StatCounter Worldwide Desktop, top 10 named sizes in CSS pixels), November 2026.</p></figcaption></figure>

## Resolution data

### StatCounter, November 2026

| Rank | Reported CSS resolution | Aspect ratio         | Share of all desktop views | Share of top 10 named | What it typically represents                                   |
| ---- | ----------------------- | -------------------- | -------------------------- | --------------------- | -------------------------------------------------------------- |
| 1    | `1920×1080`             | **16:9** (`1.78:1`)  | **32.23%**                 | 45.4%                 | Native 1080p desktops/laptops (plus 4K at 200% scaling)        |
| 2    | `1536×864`              | **16:9** (`1.78:1`)  | **8.91%**                  | 12.6%                 | `1920×1080` laptops at Windows' default 125% scaling           |
| 3    | `1366×768`              | **16:9** (`1.78:1`)  | **7.18%**                  | 10.1%                 | Budget and older 16:9 laptops                                  |
| 4    | `1280×720`              | **16:9** (`1.78:1`)  | **4.57%**                  | 6.4%                  | Native 720p displays or `1920×1080` at 150% scaling            |
| 5    | `1280×1200`             | `1.07:1`             | **4.28%**                  | 6.0%                  | Web-traffic / embedded-browser outlier (swings month to month) |
| 6    | `2560×1600`             | **16:10** (`1.60:1`) | **3.61%**                  | 5.1%                  | 16:10 laptops and monitors                                     |
| 7    | `2560×1440`             | **16:9** (`1.78:1`)  | **3.51%**                  | 4.9%                  | 1440p (QHD) monitors                                           |
| 8    | `1440×900`              | **16:10** (`1.60:1`) | **2.98%**                  | 4.2%                  | 16:10 laptops (including many scaled MacBook Air/Pro displays) |
| 9    | `1280×800`              | **16:10** (`1.60:1`) | **1.95%**                  | 2.7%                  | 16:10 laptops and scaled Retina displays                       |
| 10   | `1600×900`              | **16:9** (`1.78:1`)  | **1.73%**                  | 2.4%                  | Older 16:9 laptops and monitors                                |

### Steam Hardware Survey, November 2026

| Monitor aspect ratio               | Ratio               | Share of Steam PCs (Nov 2026)         | Native resolutions included                                                                                                                                                        |
| ---------------------------------- | ------------------- | ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **16:9**                           | `1.78:1`            | **80.7%**                             | `1920×1080` (49.92%), `2560×1440` (22.25%), `3840×2160` (5.11%), `1366×768` (2.15%), `1600×900` (0.65%), `1360×768` (0.40%), `1280×720` (0.22%)                                    |
| **16:10** (and near-16:10 laptops) | `1.60:1` (`1.54:1`) | **10.3%** (11.1% w/ notched MacBooks) | `2560×1600` (5.37%), `1920×1200` (3.05%), `1440×900` (0.68%), `2880×1800` (0.54%), `1680×1050` (0.39%), `1280×800` (0.28%); plus MacBook `1470×956` (0.48%) and `1512×982` (0.34%) |
| **21:9 ultrawide**                 | `~2.38:1`           | **3.9%**                              | `3440×1440` (3.27%), `2560×1080` (0.67%)                                                                                                                                           |
| **32:9 super-ultrawide**           | `3.56:1`            | **0.4%**                              | `5120×1440` (0.42%)                                                                                                                                                                |
| **Portrait handheld / Other**      | various             | **3.8%**                              | `800×1280` (0.52%), Other unlisted (3.29%)                                                                                                                                         |

## Related

* [Active area aspect ratio](active-area-aspect-ratio.md)
* [Matching aspect ratios with Force Proportions](../../guides/customizing/force-proportions.md)
* [Using pen tablets with ultrawide monitors](../../guides/customizing/pen-tablets-with-ultrawide-monitors.md)
* [Display resolution](../../guides/pen-displays/display-resolution.md)
* [Analysis of drawing tablet usage with osu!](../../guides/gaming/osu-drawtab-usage-analysis.md)
