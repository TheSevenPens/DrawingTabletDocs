# 2026 Wacom pens compared

## Overview

This compares the pressure handling of five current Wacom pens:&#x20;

* three professional pens - these are excellent
* two consumer pens - not great. okay at best

Wacom is the industry leader, so I use these pens as the baseline when I judge pens from other brands.

| Category     | Pens                                                                  | My rating | Notes                                                           |
| ------------ | --------------------------------------------------------------------- | --------- | --------------------------------------------------------------- |
| Professional | Pro Pen 2 (KP-504E), Pro Pen 3 (ACP-500), Art Pen 2 (ACP-700)         | EXCELLENT | Low, consistent IAF and maximum pressure solidly in the S tier. |
| Consumer     | <p>Wacom One Pen (CP-913)<br>Wacom One 2023 Standard Pen (CP-923)</p> | OK        | Higher IAF that varies a lot by unit. I prefer the CP-913.      |

Notes on each pen:

* [Wacom Pro Pen 2 (KP-504E) notes](../../catalog/pens/wacom-pens/wacom-kp504e-notes.md)
* [Wacom Pro Pen 3 (ACP-500) notes](../../catalog/pens/wacom-pens/wacom-acp500-notes.md)
* [Wacom Art Pen 2 (ACP-700) notes](../../catalog/pens/wacom-pens/wacom-acp700-notes.md)
* [Wacom One Pen (CP-913) notes](../../catalog/pens/wacom-pens/wacom-cp913-notes.md)
* [Wacom One 2023 Standard Pen (CP-923) notes](../../catalog/pens/wacom-pens/wacom-cp923-notes.md)

Comparisons that use these pens as the baseline:

* [2026 XP-Pen pens compared](2026-xppen-pens-compared.md)
* [2025 Professional pens compared](2025-pro-pens-compared.md)

## Video

These pens are the Wacom baseline in this video:

{% embed url="https://youtu.be/P3Ok253qhAs" %}

## How to read the numbers

* All numbers are in gram-force (gf), from my own measurements in [DrawTabData](https://github.com/TheSevenPens/DrawTabData).
* I have measured many of these pens multiple times over the past few years. To make the units comparable, each pen unit gets one value: the median of all its measurements. The ranges below are across units.
* A tight range across units matters. If you lose your pen and buy a replacement, you want the replacement to behave like the pen you lost.

The tiers I use:

| Tier | IAF (lower is better) | Max pressure (higher is better, up to 900 gf) |
| ---- | --------------------- | --------------------------------------------- |
| S+   | under 1 gf            | not used                                      |
| S    | 1 gf to 2 gf          | 500 gf to 900 gf                              |
| A    | 2 gf to 4 gf          | 400 gf to 500 gf                              |
| B    | 4 gf to 6 gf          | 300 gf to 400 gf                              |
| C    | 6 gf to 10 gf         | 200 gf to 300 gf                              |
| D    | 10 gf to 13 gf        | 100 gf to 200 gf                              |
| F    | 13 gf or more         | under 100 gf                                  |
| X    | not used              | 900 gf or more (takes too much force)         |

A value on a boundary belongs to the tier that starts there: an IAF of 4 gf is in the B tier. These are the same tiers the DrawTabData Explorer uses for [IAF](https://thesevenpens.github.io/DrawTabDataExplorer/reference#piaf-ranking) and [max pressure](https://thesevenpens.github.io/DrawTabDataExplorer/reference#pmax-ranking).

## Pressure

| Pen                                  | Units (IAF / max) | IAF range (gf) | IAF tiers | Max pressure range (gf) | Max tiers |
| ------------------------------------ | ----------------- | -------------- | --------- | ----------------------- | --------- |
| Wacom Pro Pen 2 (KP-504E)            | 7 / 7             | 3.1 to 4.1     | A to B    | 690 to 880              | S         |
| Wacom Pro Pen 3 (ACP-500)            | 12 / 6            | 3.0 to 5.0     | A to B    | 600 to 700              | S         |
| Wacom Art Pen 2 (ACP-700)            | 3 / 3             | 3.2 to 3.4     | A         | 550 to 600              | S         |
| Wacom One Pen (CP-913)               | 4 / 4             | 5.5 to 12.7    | B to D    | 330 to 360              | B         |
| Wacom One 2023 Standard Pen (CP-923) | 4 / 4             | 8.0 to 9.6     | C         | 200 to 310              | C to B    |

### IAF

* **Pro Pen 2, Pro Pen 3 and Art Pen 2** - Low IAF, and the units are very tightly clustered, so they are very consistent. The Pro Pen 2 and Pro Pen 3 behave very similarly.
* **Wacom One pens** - The IAF is higher and varies a lot depending on the unit you get. For example, some Wacom One Pen (CP-913) units are in the B tier, but some are all the way down in the D tier. This is one reason I tend to shy away from these pens.

**Why are the Wacom professional pens only in the A and B tiers for IAF?**&#x20;

Measuring IAF is complicated, and my scale and methods may change as they improve. For now, treat these pens as the baseline for an excellent IAF in the industry: a pen from another brand that comes close to the Pro Pen 2, Pro Pen 3 or Art Pen 2 has an excellent IAF.

### Max pressure

* **Pro Pen 2, Pro Pen 3 and Art Pen 2** - Every unit lands solidly in the S tier. This is why Wacom's professional pens are the best.
* **Wacom One Pen (CP-913)** - Not bad. Nicely clustered in the B tier.
* **Wacom One 2023 Standard Pen (CP-923)** - Very variable: it might land in the B tier, but it can go down to the bottom of the C tier. This is one reason I prefer the CP-913 over the CP-923.

## Data

Explore the measurements in the DrawTabData Explorer:

* [Pro Pen 2 (KP-504E)](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.pen.kp504e)
* [Pro Pen 3 (ACP-500)](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.pen.acp500)
* [Art Pen 2 (ACP-700)](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.pen.acp700)
* [Wacom One Pen (CP-913)](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.pen.cp913)
* [Wacom One 2023 Standard Pen (CP-923)](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.pen.cp923)
