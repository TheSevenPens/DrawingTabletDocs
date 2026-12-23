# Wacom Art Pen 2 (ACP-700) notes

## Overview

Released in May 2025, the Art Pen 2 (ACP-700) is the successor to the much-beloved Art Pen (KP-701E).

This is an EXCELLENT pen. I love how it feels and how it draws. It's even less expensive than the Pro Pen 3. I feel this is the true successor to the Pro Pen 2 (KP-504E). Be aware that only a few tablets support this pen. Some that do support it require a firmware update.

For a comparison to the old pen, see: [Wacom Art Pen 2 (ACP-700) vs Art Pen 1 (KP-701E)](wacom-acp700-vs-kp701e.md)

## Specs

* Pressure levels: 8192
* IAF - Wacom does not specify
* MAX physical pressure - Wacom does not specify
* Buttons - 3
* Pressure Sensitive - YES
* Tilt - YES
* Barrel Rotation - YES
* Eraser - NO

## Driver version

Older versions of the driver do not recognize the pen.

The exact driver I used for testing was: 6.4.13-4

## Tablet firmware

For some of the compatible tablets, a firmware update will be needed. See: [Wacom firmware updates](../../drawtabs/wacom/wacom-firmware-updates.md)

The exact firmware installed at the time of testing is shown below:

<div align="left"><figure><img src="../../../.gitbook/assets/wacom-acp700-notes-1.png" alt="" width="188"><figcaption></figcaption></figure></div>

## Compatible tablets

See the [Wacom Art Pen 2 (ACP-700) page in DrawTabData Explorer](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.pen.acp700) for the full list of compatible tablets.

* Compatibility notes:
  * Compatible Intuos Pro tablets needed a firmware update at the time of launch. I don't recall the Cintiq 16 2025 needing a firmware update.
  * I could not successfully get barrel rotation working with the MovinkPad Pro 14.

## Pressure range

Units owned: 3 (3 measured). Values are from DrawTabData (across measured units):

| Metric | Min (gf) | Median (gf) | Max (gf) | Units | Measurements |
| --- | ---: | ---: | ---: | ---: | ---: |
| IAF | 3.2 | **3.3** | 3.4 | 3 | 9 |
| Max pressure | 585.0 | **588.0** | 595.9 | 3 | 6 |

Behavior was consistent across the two tablets tested:

### IAF by tablet

| Tablet | Min (gf) | Median (gf) | Max (gf) | Units | Measurements |
| --- | ---: | ---: | ---: | ---: | ---: |
| Intuos Pro 2025 Medium (PTK-670) | 3.3 | **3.3** | 3.4 | 3 | 6 |
| Intuos Pro 2025 Large (PTK-870) | 3.2 | **3.5** | 3.5 | 3 | 3 |

### Max pressure by tablet

| Tablet | Min (gf) | Median (gf) | Max (gf) | Units | Measurements |
| --- | ---: | ---: | ---: | ---: | ---: |
| Intuos Pro 2025 Medium (PTK-670) | 566.0 | **590.0** | 631.7 | 3 | 3 |
| Intuos Pro 2025 Large (PTK-870) | 560.0 | **580.0** | 610.0 | 3 | 3 |

My measurements are very similar to the Pro Pen 3, and the ~3.3 gf IAF matches what tablet expert Kuuube found as well.

## Buttons

* The first two buttons are connected as a rocker switch
* The third, higher button is separate, sticks out at an angle, and has a clearly different and noticeable texture.
* I prefer these buttons to the ones on the Pro Pen 2 because I seem to be able to detect them by feel more easily and do not accidentally click them.

## Barrel rotation

* Worked great.
* Some people feel this pen has more barrel rotation lag than the KP-701E but I did not find that to be the case in my testing. They performed exactly the same.
* Keep these things in mind:
  * Not all tablets support barrel rotation
  * Not all apps support barrel rotation
  * Even if an app supports barrel rotation, you will normally have to specifically configure barrel rotation on a brush for it to have an effect. Different apps have different ways in which this configuration is done.
  * There are only 360 barrel rotation angles. This is normal for Wacom pens that support barrel rotation.

## Branding

Unlike most Wacom Pro Pens, the Wacom logotype is printed on the pen.

## Shape

Unlike the slim body of the Pro Pen 2, the ACP-700 has a more standard body that is wider near the tip and gets thinner toward the end.

## Screw top

* Top screws off just like Pro Pen 3
* Top is much less prone to loosening over time as you draw. Many people complained about that with the Pro Pen 3.

## Nib holder and storage

* Nib storage under the cap can hold 3 nibs
* The nib holder itself can be removed from the pen

## Nibs

* This pen uses different nibs than the Pro Pen 3 (ACP-500)
* Default nib installed: Art Pen 2 Carbon Shaft POM Nib
* Pen comes with 3 spare nibs in the nib storage
  * 1x Art Pen 2 Carbon Shaft POM Nib
  * 1x Art Pen 2 POM Nib
  * 1x Art Pen 2 Felt Nib

## Grips

The Pro Pen 3 comes with two accessory grips. The shape of the Art Pen 2 makes it impossible to use those Pro Pen 3 grips.

Currently, there are no Wacom-made grips for the Art Pen 2.

## Texture

Many people find that the ACP-500 feels a bit smooth and slippery in their hand. The ACP-700 has a softer plastic feel and seems more secure in the hand.

## How does it compare to the Pro Pen 3 (ACP-500)?

* I like the feeling of the ACP-700 much better, it's just much more comfortable to hold. It feels a lot like holding the KP-504E. The thicker body feels much more natural to me.
* The feeling of the ACP-700 is material quite nice compared to the ACP-500. I find the ACP-500 to feel slippert. The ACP-700 is rigid but feels softer/warmer somehow. And slides less in my hand.
* I definitely prefer the buttons of the ACP-700. They seem more easy to sense with the fingers but also less likely to accidentally press (which is good).
* The drawing experience is exactly the same in my testing. Same IAF and same maximum pressure.

## Versus other Wacom pens

See: [2026 Wacom pens compared](../../../recs/comparisons/2026-wacom-pens-compared.md)

## Links

* [Teoh on Tech - Wacom Art Pen 2 (review): Barrel rotation is FUN](https://www.youtube.com/watch?v=-3NqKEM_B6g) 2026-10-24
* [Aaron Rutten - Wacom Art Pen 2 Review](https://www.youtube.com/watch?v=flw33WHaqJ8) 2026-07-18
* [Brad Colbow - Wacom Art Pen 2 Review](https://www.youtube.com/watch?v=gVBSL0GotZM) 2026-06-15
* [Teoh on Tech - Wacom Art Pen 2 (first impression)](https://www.youtube.com/watch?v=atE9QHINugE) 2026-06-14
* [JEEJON - Wacom Movink 13 review in 2026 with Art Pen 2](https://www.youtube.com/watch?v=LDgyKnX_Vao) 2026-05-22

## Photos

<figure><img src="../../../.gitbook/assets/wacom-acp700-notes-4.jpg" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/wacom-acp700-notes-5.jpg" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/wacom-acp700-notes-6.jpg" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/wacom-acp700-notes-7.jpg" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/wacom-acp700-notes-8.jpg" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/wacom-acp700-notes-9.jpg" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/wacom-acp700-notes-10.jpg" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/wacom-acp700-notes-11.jpg" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/wacom-acp700-notes-12.jpg" alt=""><figcaption></figcaption></figure>
