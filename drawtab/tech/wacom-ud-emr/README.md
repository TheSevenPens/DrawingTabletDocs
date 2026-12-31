# Wacom UD EMR

## Overview

Wacom pioneered the use of EMR technology in drawing tablets. Wacom sells Wacom-branded drawing tablets that use this technology. There is a special branded version of this technology (called **Wacom UD EMR**) that Wacom uses in a small number of its tablets and licenses to other manufacturers.

## Generations

Based on this Reddit post (r/TabletPCReview - ["Wacom UD EMR Stylus Compendium"](https://www.reddit.com/r/TabletPCReview/comments/1dia8z8/wacom_ud_emr_stylus_compendium/) 2024-06-17), there seem to be two "generations" of Wacom UD EMR:

* 1st Generation - aka "Penabled" or "TabletPC"
* 2nd Generation - aka "Wacom feel", "Wacom feel IT", "feel by Wacom" pen tech

## Relevance to drawing tablets

For drawing tablets, it is the 2nd generation that is of primary interest. There is broad compatibility between tablets and pens that use this generation.

## About UD EMR 1st gen tablets

I don't have much/any experience with these.

Based on conversations with my audience, this is what I've collected:

* many old Windows XP / Vista / 7 / early-8 laptops use UD EMR 1st gen tech, specifically:
  * The first two Microsoft Surface Pros
  * HP EliteBook 2760p
* NOTE: I have NOT confirmed any of this

## Identifying a UD EMR 2nd gen pen or tablet

Ideally it would be easy to determine if a pen or tablet supports UD EMR. Unfortunately ...

* There is no comprehensive master list published by Wacom or other sources
* The pens are not labelled with the tech
* The tablets are not labelled with the tech
* Marketing information often omits any mention of the tech used

So, identification of UD EMR 2nd gen pens has to be done on a case-by-case basis.

## UD EMR 2nd gen adoption

* [Tablets that support UD EMR 2nd gen](ud-emr-tablets.md)
* [Pens that support UD EMR 2nd gen](ud-emr-pens.md)

## Pen & tablet compatibility for UD EMR 2nd gen

A device that supports a UD EMR pen, very often, will work with any UD EMR pen. However this is not a strict rule. Sometimes there are **some exceptions**.

Here is a partial list of compatibility cases:

* Samsung S Pen can be used with Wacom One tablets and the Wacom Movink 13
* Wacom CP-913 and CP-923 pens can be used with Samsung Galaxy Tab S series
* Wacom CP-923 pen works with the older Wacom One 2019 (DTC-133), though the Wacom driver only lets you use 1 of its 2 buttons on the DTC-133 (see [Wacom One 2023 Standard Pen (CP-923) notes](../../catalog/pens/wacom-pens/wacom-cp923-notes.md))
* Newer Wacom tablets with **Dual Pen Technology**—including the Wacom Movink 13, Wacom MovinkPad 11, Wacom MovinkPad Pro 14, and Wacom Intuos Pro 2025—support both traditional Wacom Pro EMR pens and Wacom UD EMR pens (see [Tablets that support UD EMR 2nd gen](ud-emr-tablets.md))

But there are cases where incompatibilities do exist:

* **Samsung Galaxy Z Fold S Pens (Fold 3 and later):** Although these use Wacom UD EMR, Samsung tuned the nib to the eraser frequency (to prevent standard hard-tip S Pens from damaging the soft foldable screen). As a result, Fold S Pens do not work normally on standard UD EMR tablets, and standard UD EMR pens do not work normally on Fold screens.

## Why UD EMR is not compatible with Wacom Pro EMR

Both Wacom Pro EMR and Wacom UD EMR use electromagnetic resonance (see [Electromagnetic Resonance (EMR) pen tech](../emr/README.md)), but they are not interchangeable on standard single-protocol tablets:

* **Different carrier frequencies:** Wacom Feel / S Pen / UD EMR runs around **~500 kHz** (the classic frequency from Wacom's foundational 1980s EMR patents), whereas Wacom Pro EMR runs at different carrier frequencies (for example, ~669 kHz on Intuos 4 / Pro Pen 1).
* **Different data encoding:** Classic UD EMR pens rely on simpler analog frequency/resonance shifts to transmit pressure and button states, whereas Wacom's Pro EMR pens use digital encoding (PSK) for higher-resolution pressure, pen ID, and additional buttons.
* **Compact "cartridge" design:** Because the UD EMR core is small and inexpensive, Wacom supplies it as a battery-free cartridge to stationery partners (such as LAMY, STAEDTLER, Pilot Dr. Grip, and Kaweco) to put inside conventional pen bodies—an ecosystem Wacom markets as "digital stationery."
* **Dual Pen Technology:** Starting with the Wacom Movink 13 in 2024, Wacom introduced **Dual Pen Technology** in newer tablets so a single digitizer can recognize both Wacom Pro EMR pens and UD EMR pens.

## Limitations of UD EMR

### Pressure handling

Pens that use UD EMR seem deliberately limited in how well they handle pressure. They generally have higher initial activation force and lower maximum pressure. I believe that these limitations may be partially related to how the pens are manufactured, but also I believe that some of the limitations are artificial and enforced by drivers. Overall the pressure handling of a UD EMR pen is never as good as what you will see in a Wacom professional pen. In fact it's almost always not as good as the pressure behavior you'd find in modern non-Wacom EMR pens such as those from Huion and XP-Pen.

### Buttons

Most UD EMR pens have only one button or in some cases no buttons. Some, like the Wacom CP-923 pen, have two buttons - but this is rare.

### Erasers

The vast majority of UD EMR pens do NOT have an eraser, though there are exceptions—for example, the **ASUS ProArt Pen (MPA01)** ([notes](../../catalog/pens/asus/aus-mpa01-notes.md)), **Staedtler Noris Digital Jumbo**, **HP ZBook x2 Pen**, **Kindle Scribe Premium Pen**, and **reMarkable Marker Plus**.

## Resources

Wacom rarely uses the label "UD EMR" in public marketing; instead, official Wacom documentation refers to **Wacom Feel IT technologies**, **digital stationery / third-party EMR pens**, and **Dual Pen Technology**.

* [Wacom: our key technologies](https://www.wacom.com/en-us/about-wacom/technologies) - brief overview of EMR and AES
* Wacom Press Release (2016-06-03): [Wacom's "feel" Digital Pen Solution](https://www.wacom.com/en-jp/about-wacom/news-and-events/2016/jp-1180) — defines *Wacom Feel IT technologies* as Wacom's OEM interface solution for partners
* Wacom Community Blog (2020-01-07): [Introducing Wacom One](https://community.wacom.com/en-us/draw-on-screen-wacom/) & [Wacom One product page](https://www.wacom.com/en-us/products/wacom-one-pen-tablet) — official third-party pen compatibility (LAMY, STAEDTLER, Pilot Dr. Grip, Kaweco, Samsung)
* Wacom: [Wacom Movink product page](https://www.wacom.com/en-us/products/pen-displays/wacom-movink) & [Wacom Movink's Most Impressive Features](https://community.wacom.com/en-us/wacom-movink-features/) (2024-04-23) — introduces Wacom's Dual Pen Technology
* Wacom Community Blog (2025-03-12): [Questions And Answers About The New Wacom Intuos Pro](https://community.wacom.com/en-us/answers-to-questions-wacom-intuos-pro-2025/) — confirms Dual Pen Technology on Intuos Pro (2025)
* Wacom Community Blog (2025-07-24): [Everything You Need To Know About Wacom's New All-in-one: MovinkPad 11](https://community.wacom.com/en-us/everything-you-need-to-know-about-wacom-movinkpad-11/) — confirms Pro Pen 3 + third-party UD EMR pen support
* Wacom Community Blog (2025-10-08): [Everything You Need To Know About The New Wacom MovinkPad Pro 14](https://community.wacom.com/en-us/everything-you-need-to-know-about-the-new-wacom-movinkpad-pro-14/) — confirms Pro Pen 3 + third-party UD EMR pen support

## Wacom Feel branding examples

Wacom has a "Feel by Wacom" trademark as shown below:

<div align="left"><figure><img src="../../.gitbook/assets/wacom-ud-emr-1.jpg" alt="" width="157"><figcaption></figcaption></figure></div>

You can see how it is used in these materials for an ASUS product:

<div align="left"><figure><img src="../../.gitbook/assets/wacom-ud-emr-2.webp" alt="" width="188"><figcaption></figcaption></figure></div>

## Videos

* [Teoh on Tech - Wacom (UD) EMR Pens Comparison Review](https://www.youtube.com/watch?v=QV_86xgl0E4) 2025-05-17
