# Why the same pen can feel different on another tablet

The same physical pen can start drawing at a different force, or reach 100% pressure at a different force, when you use it on another tablet. This can happen even when the manufacturer lists the pen as compatible. The pen senses force at the tip, but what you draw with is the pressure reported by the pen–tablet setup.

**My recommendation: use the pen model that came with your tablet.** If you need a replacement, look for that exact model first. A different pen may work, but compatibility alone doesn't tell you how easily it will start a stroke or reach full pressure.

## What I measured

* [Initial activation force (IAF)](iaf.md) is the force at which the setup first reports nonzero pressure. A higher IAF means you have to press harder to start a light stroke.
* [Maximum physical pressure (max)](maximum-physical-pressure.md) is the force at which the setup first reports 100%. A lower max means you reach full pressure sooner. This is not the number of pressure levels, and it is not how hard it is safe to press.

Both are in gram-force (gf). I matched the **same individual pens** across tablets by inventory ID. The ranges below are across those matched units, not ranges for every unit of the pen model. The in-box column shows which pen model ships with the tablet as cataloged, not necessarily where I got the unit I tested.

## Wacom: much higher activation force with two alternate pens

The CP913 and CP923 both worked on the 2025 Intuos Pro, and [Wacom lists both as compatible](https://support.wacom.com/hc/en-us/articles/29420307349399-What-pens-are-compatible-with-the-Wacom-Intuos-Pro-2025). Neither is the Pro Pen 3 that comes in the box. The CP923 is the in-box pen for the Wacom One 13 touch; the CP913 is not.

| Pen tested | Tablet | In-box pen | IAF (gf) | Max (gf) |
| --- | --- | --- | ---: | ---: |
| Wacom One Pen (CP913) | Wacom One 13 touch (DTH-134) | CP923 | 5.08–8.68 | 607.4–700 |
| CP913 | Intuos Pro Small (PTK-470) | Pro Pen 3 (ACP-500) | 30.25–37.43 | 361.6–475 |
| CP913 | Intuos Pro Medium (PTK-670) | Pro Pen 3 (ACP-500) | 40.75–69.80 | 550–686 |
| Wacom One Standard Pen (CP923) | Wacom One 13 touch (DTH-134) | **CP923** | 7.62–10.20 | 382.7–760 |
| CP923 | Intuos Pro Small (PTK-470) | Pro Pen 3 (ACP-500) | 14.72–22.50 | 265–395 |
| CP923 | Intuos Pro Medium (PTK-670) | Pro Pen 3 (ACP-500) | 18.38–31.98 | 404.6–725 |

Four units of each pen, tested December 9–11, 2026. Compared with the Wacom One 13 touch, every CP913 needed **6.2–10.4 times** as much force to start a stroke on the Intuos Pro Medium. The CP923 needed **2.3–3.9 times** as much. The max on the Medium did not move in one consistent direction. On the Small, however, **all eight pens reached 100% at a lower force** than on the Wacom One 13 touch and the Medium. For example, CP913 unit WAP.0034 recorded IAF / max of **6.70 / 700** on the Wacom One, **34.15 / 475** on the Small, and **69.80 / 625** on the Medium. This does not mean that one Intuos Pro size generally needs more force than another; it describes the tested pairings.

The CP923 is also the in-box model on the Wacom One M (CTC-6110WL). The same four units reached 100% at 200–300 gf on the One M in May 2026, versus 382.7–760 gf on the One 13 touch in December. Each unit moved in the same direction, but those sessions used different recorded measurement methods (pressure-response endpoints in May; method unspecified in December), so I would retest them together before attributing the gap to the tablet.

## Huion: the Frego M changed where different pens reached 100%

For these examples, the in-box pens are **PW110** on the Inspiroy 2 L (H1061P), **PW517** on the original Inspiroy Dial 2 (Q630M), and **PW550S** on the [Inspiroy Frego M (L610)](https://www.huion.com/products/inspiroy-frego-m). PW550 and PW550S are different models.

| Pen tested | Matched units | Comparison |
| --- | ---: | --- |
| **PW110** | 2 | On the Inspiroy 2 L (**in-box**), max was 176.1 and 525 gf. On the Frego M (**not in-box**), the same units topped out at 69.7 and 100 gf, respectively. IAF rose from 7.09 and 8.01 gf to 9.15 and 10.01 gf. |
| **PW517** | 7 | On the Frego M and Inspiroy 2 L (**not in-box on either**), every unit needed more force to start on the Frego M, by 1.4–4.4 gf. Each needed **1.8–3.0 times** as much force to reach 100% there. On the Dial 2 (**in-box**), all six units with a matching Frego M reading also reached 100% at a lower force than on the Frego M. |
| **PW550** | 3 | On the Dial 2 and Frego M (**not in-box on either**), max was 155–320 gf on the Dial 2 and 287.5–810 gf on the Frego M. Each unit needed **1.9–2.5 times** as much force to reach 100% on the Frego M; its IAF rose by only 0.5–1.3 gf. |
| **PW550S** | 1 | The same unit went from 5.90 gf IAF / 230 gf max on the Inspiroy 2 L (**not in-box**) to 7.90 / 536.7 gf on the Frego M (**in-box**). It recorded 6.60 / 250 gf on the Dial 2 (**not in-box**). This is one pen, not a model-wide estimate. |

These readings are from December 3–7, 2026. The PW110 and PW517 are good examples of why I don't generalize across alternate pens: the Frego M made the PW110 reach 100% much **sooner**, but the PW517 reach it much **later**. I also have older results for some of these pairings that differ from the December readings, so don't treat the figures as specs.

## XPPen: a difference even with the in-box pen model

DrawTabData records the **P05** as the in-box pen for the Deco 01 V2 and [Deco 01 V3](../../catalog/drawtabs/xppen/xppen-deco01v3-notes.md). For the same three P05 units, the V2 reached 100% at **210, 225 and 235 gf**, and the V3 at **300, 300 and 290 gf**, respectively. IAF was similar: the median was **7 gf** on both. These are saved pressure-response readings from October 2024 and September 2025, so they are evidence from two test sessions, not a same-day comparison or a claim about every retail bundle.

## How to read these results

These are observations of complete setups, not a test of which component caused the difference. The tablet and driver can process the signal. Driver settings, firmware, measurement method and test conditions can also affect comparisons. The examples use Windows with the same recorded driver brand within each comparison; that doesn't establish an identical driver version or configuration. The December readings above have no specific measurement method recorded. I used saved IAF and max readings only, including endpoints already saved from pressure-response tests, and did not derive new values from curves.

See [the saved endpoint data in DrawTabData](https://github.com/TheSevenPens/DrawTabData/tree/e6fb2a7814ca3c14f97d229a7351ed8196ed458b/data/pressure-range) and the [in-box model records](https://github.com/TheSevenPens/DrawTabData/tree/e6fb2a7814ca3c14f97d229a7351ed8196ed458b/data/tablets). For an alternate pen, treat the results as specific to the tested pairing; they are not a compatibility list.
