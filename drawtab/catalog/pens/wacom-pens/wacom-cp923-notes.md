# Wacom One 2023 Standard Pen (CP-923) notes

## Overview

Wacom introduced this pen in 2023.

My overall verdict on both Wacom One pens - this one and the older Wacom One Pen (CP-913) - is that they are OK-ish. I don't typically recommend them for artists, but for non-creative use they may be fine.

Comparing the two:

* **Initial activation force (IAF)** - both pens have a high median IAF, around 9 to 10 gf. The CP-913 varies more from unit to unit: across the units I measured it ranged from about 5.5 to 12.7 gf, while the CP-923 ranged from about 8 to 9.6 gf. So some CP-913 units are much lower than the CP-923, but some are much higher.
* **Maximum pressure** - the CP-913 is clearly better. Across the units I measured, the CP-913 reached about 330 to 360 gf and the CP-923 about 200 to 310 gf.
* Many people I talk to slightly prefer the CP-913.
* In its favor, the CP-923 adds tilt and a second button.

<figure><img src="../../../.gitbook/assets/wacom-cp923-notes-1.jpg" alt=""><figcaption></figcaption></figure>

Officially the name of the CP-923 pen is "Wacom One Standard Pen" but that name is confusing so I will call it one of the following names:

* Wacom One Pen GEN2 pen
* Wacom One 2023 pen
* CP-923 pen

### The Old Wacom One Pen (CP-913)

Below is the old Wacom One Pen (CP-913). It only has one button and no tilt, but it has a higher maximum pressure. More here: [Wacom One Pen (CP-913) notes](wacom-cp913-notes.md)

<figure><img src="../../../.gitbook/assets/wacom-one-pens-1.jpg" alt=""><figcaption></figcaption></figure>

### **Pen support**

* All the Wacom One (Gen 2) tablets are compatible with the new Wacom One Pen (Gen 2).
* This is good. It eliminates a huge source of confusion around pen compatibility.

### **Pen evolution**

* One by Wacom (CTL-472, CTL-672) -> Wacom Pen 2K (LP-190K)
* Intuos (CTL-4100\*, CTL-6100\*) -> Wacom Pen 4K (LP-1100K)
* Wacom One Pen (Gen 1) -> CP91300B2Z
* Wacom One Pen (Gen 2) -> CP92303B2Z

### **Pressure levels**

This pen supports 4096 levels of pressure. Same as the CP-913 pen. As a reminder, all you really need are 2048 pressure levels and it is the pressure range that is more important.

### **Number of pen buttons**

* CP-923 -> 2 buttons
* CP-913 -> 1 button

### **Tilt**

* CP-923 -> supports tilt
* CP-913 -> does not support tilt

## Compatible tablets

See the [Wacom One Standard Pen (CP-923) page in DrawTabData Explorer](https://thesevenpens.github.io/DrawTabDataExplorer/entity/wacom.pen.cp923) for the full list of compatible tablets.

### Note on backwards compatibility with the DTC-133

I tested three units of the CP-923, and it works with the DTC-133.

* Note: the CP-923 pen has two buttons, however the Wacom Driver only lets you use 1 button with the DTC-133.

### Forwards compatibility

* The old pen (CP-913) does work with new Wacom One 2023 GEN2 tablets.

### Samsung Galaxy S compatibility

* I confirmed both pens (CP-913, CP-923) work with the Samsung Galaxy S8 Ultra.
* I confirmed that the Samsung S Pen works with both the Wacom One 2019 GEN1 tablet and the Wacom One 2023 GEN2 tablets

### Weirdness at low pressure

* In my early testing, the CP-923 pen had issues with low pressure. See this video: [Seven Pens - Pressure problems with new Wacom One (2023/GEN2) drawing tablets](https://youtu.be/415ngQOHiME) 2023-09-11
* My later IAF measurements across more units are more mixed - see the comparison at the top of this page.

## Pressure range

Units owned: 4 (4 measured). Values are from DrawTabData (across measured units):

| Metric | Min (gf) | Median (gf) | Max (gf) | Units | Measurements |
| --- | ---: | ---: | ---: | ---: | ---: |
| IAF | 8.1 | **9.5** | 10.0 | 4 | 31 |
| Max pressure | 265.0 | **341.3** | 395.0 | 4 | 27 |

Both IAF and max pressure vary dramatically depending on which tablet the CP-923 is paired with — IAF spikes to 17.5–27.5 gf on the Intuos Pro 2025 Small/Medium, and max pressure spans from \~228–245 gf on the Galaxy Book5 Pro 360 / Wacom One M up to \~550 gf on the Wacom One 13 touch 2023:

### IAF by tablet

| Tablet | Min (gf) | Median (gf) | Max (gf) | Units | Measurements |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wacom One 13 touch 2023 (DTH-134) | 7.6 | **8.3** | 10.2 | 4 | 4 |
| Wacom One M 2023 (CTC-6110WL) | 8.0 | **9.2** | 9.7 | 4 | 11 |
| Galaxy Book5 Pro 360 | 7.5 | **9.4** | 9.5 | 4 | 4 |
| Intuos Pro 2025 Large (PTK-870) | 9.1 | **9.8** | 10.6 | 4 | 4 |
| Intuos Pro 2025 Small (PTK-470) | 14.7 | **17.5** | 22.5 | 4 | 4 |
| Intuos Pro 2025 Medium (PTK-670) | 18.4 | **27.5** | 32.0 | 4 | 4 |

### Max pressure by tablet

| Tablet | Min (gf) | Median (gf) | Max (gf) | Units | Measurements |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wacom One 13 touch 2023 (DTH-134) | 382.7 | **550.0** | 760.0 | 4 | 4 |
| Wacom One M 2023 (CTC-6110WL) | 200.0 | **245.0** | 302.5 | 4 | 7 |
| Galaxy Book5 Pro 360 | 200.0 | **227.5** | 325.0 | 4 | 4 |
| Intuos Pro 2025 Large (PTK-870) | 350.0 | **382.5** | 500.0 | 4 | 4 |
| Intuos Pro 2025 Small (PTK-470) | 265.0 | **326.9** | 395.0 | 4 | 4 |
| Intuos Pro 2025 Medium (PTK-670) | 404.6 | **528.4** | 725.0 | 4 | 4 |

## Versus other Wacom pens

See: [2026 Wacom pens compared](../../../recs/comparisons/2026-wacom-pens-compared.md)
