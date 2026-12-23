# Initial Activation Force (IAF)

## Overview

The **initial activation force** (IAF) is the smallest force at the pen tip that gives a nonzero pressure reading on a particular setup.

In simpler terms, IAF is how hard you need to press to draw. High IAF means you need to press harder. Low IAF means you can draw with lighter pressure.

In general, people want lower IAF.

## Details

* IAF is measured in gram-force units (`gf`). You will often see it described as grams.
* IAF values assume the driver's **default (linear) pressure curve** with no dead zone.
* IAF can vary between units of the same pen model. Even the same physical pen can give a different result on another tablet. See [Why the same pen can feel different on another tablet](pressure-varies-by-tablet.md).
* Pen tilt and nib type can also slightly change how much force it takes to activate the pen. See [Tilt affects pressure](tilt-affects-pressure.md).
* Related: [Pen pressure](./), [Maximum physical pressure](maximum-physical-pressure.md), [Drawing at low pressure](drawing-low-pressure.md).

## Video

{% embed url="https://www.youtube.com/watch?v=ADirKEMoczU" %}

## Initial activation force (IAF) ranking

A lower IAF is good because it makes fine details easier to draw. To give you a better sense of these values, I have ranked IAF below based on pens I have measured (see the live measurements in [DrawTabData Explorer](https://thesevenpens.github.io/DrawTabDataExplorer/)). You can see that the IAF for a specific model of pen will vary per unit.

<figure><img src="../../.gitbook/assets/iaf-1.png" alt="Initial activation force (IAF) in gram-force of the Wacom Pro Pen 2, Huion PW517 and Huion PW600 series, one dot for each measurement, on tiers from S+ (under 1 gf) to F (13 gf and over)"><figcaption></figcaption></figure>

Note that some people have much stronger opinions about IAF and want the lowest activation force possible.

## The importance of low IAF

Some people really want an IAF as low as possible (for example, 1 to 2 gf).

Others, myself included, work fine with a 3 to 4 gf IAF. I definitely notice the difference, but it does not affect the kind of art I create.

## Variability in IAF

Different models of pens can have different IAF values.

However, different units of the same pen model can vary in IAF.

Suppose a pen model is advertised as having a 3 gf IAF. If you measure many units of that model, you will find noticeable unit-to-unit spread (plus tablet-to-tablet differences).

How much variability can you expect? It depends on the specific pen model. In my tests, some pen models show tight unit-to-unit spread (such as +/- 0.5 gf), while others vary by several gf or more (and occasional consumer pen units can be far higher).

Lower unit-to-unit IAF variation is very desirable. Low variation means that, if you replace your pen with another unit of the same model, it is likely to behave similarly.

## Changing the IAF

* Lowering IAF - see [Decreasing IAF](../../guides/customizing/lowering-iaf.md)
* Increasing IAF - see [Increasing IAF](../../guides/customizing/raising-iaf.md)

## Effectively increasing IAF with pressure curves

A pressure curve cannot make the setup report pressure below its native activation threshold, but it can raise the force required to start a stroke by adding a **dead zone** (the first part of a press that the driver ignores). See [Increasing IAF](../../guides/customizing/raising-iaf.md).

Sometimes tablets are preconfigured to raise the IAF artificially. If that is the case, you can remove the artificial increase to get back to the native IAF. More here: [Pressure curve dead zones](pressure-curves/pressure-curve-deadzone.md).

## A higher IAF can be useful

Given how much focus there is on low IAF, it is natural to think that lower is always better. That is generally true, but there are some exceptions.

### False pressure detection

As the pressure sensing mechanism in a pen becomes more sensitive to enable very low IAF, it can be more prone to unintended activation - such as spurious light pressure readings or drawing while hovering (note that persistent drawing while hovering can also indicate a sticking nib or faulty pen).

### Wispy tails on strokes

Another effect of very low initial activation force is that it can affect the shape of strokes at the very beginning or end. For example, it can leave little wispy tails at the beginning or end of a stroke. Before adding a dead zone, compare a raw driver pressure test against an unsmoothed brush stroke to make sure it isn't just brush smoothing extending the rendered stroke.

I have also noticed that, in some pens, an extremely low IAF can cause the pen to register pressure for a moment longer after you lift it off the tablet. This can happen because of friction on the moving nib or mechanical spring/sensor hysteresis - as you lift off the tablet, the sensitive pressure mechanism may still briefly register light pressure, creating the same wispy-tail effect.

## Is Wacom's <1 gf IAF real?

No single Wacom IAF number holds across every measurement setup - different measuring techniques produce different numbers:

1. **Wacom's specification:** Dating back to the 2009 Intuos4 Grip Pen, Wacom published a "1gON" specification (indicating 1 gf of activation load). Below is the original Japanese version and an English AI-translated version.

<div align="left"><figure><img src="../../.gitbook/assets/Wacom_intuos_4_IAF_JP.png" alt="Wacom Japan Intuos4 marketing material mentioning 1gON activation force" width="375"><figcaption></figcaption></figure></div>

<div align="left"><figure><img src="../../.gitbook/assets/Wacom_intuos_4_IAF_EN2.png" alt="English translation of Wacom Intuos4 marketing material mentioning 1gON activation force" width="375"><figcaption></figcaption></figure></div>

<figure><img src="../../.gitbook/assets/Wacom_intuos_4_IAF_EN - focus.jpg" alt="Close-up of Wacom 1gON activation force specification"><figcaption></figcaption></figure>

2. **Kuuube's measurements:** Tablet researcher Kuuube measured Wacom professional pens at under 1 gf using a different test setup and method.
3. **My measurements (DrawTabData):** Across 100+ readings with my own consistent measurement technique, I have never measured any pen below 1 gf - my lowest Wacom readings are around 1.5 gf, and my medians for Wacom Pro Pen 2 and Pro Pen 3 are around 3.6 to 3.7 gf. I am still working out what accounts for the difference between my method and Kuuube's.

Across these docs, I use my own DrawTabData numbers by default. Even if absolute values vary between measuring rigs, comparing pens measured with the **same** method still reliably shows how pens rank against each other.

## How IAF is measured

This video from XP-Pen demonstrates one measurement process: [XPPen - The IAF testing of the X3 Smart Chip Pen](https://www.youtube.com/watch?v=QLmkI2vgfBg) 2021-09-10

## Resources

* [**r/stylus - Comparison of minimal gram-force ("initial activation force"/"initial activation pressure") recognized by various digital pens and digitizers**](https://www.reddit.com/r/stylus/comments/opc44f/comparison_of_minimal_gramforce_initial/) 2021-07-22
* [**r/wacom - Comments on pen pressure levels and ranges for Wacom products**](https://www.reddit.com/r/wacom/comments/10l0ujb/comment/j5u1v3z/) 2023-01-25
* [**r/wacom - Initial Activation Force / Initial Activation Pressure Cintiq Pro 16 2021 ?**](https://www.reddit.com/r/wacom/comments/v9989o/initial_activation_force_initial_activation/) 2022-06-10
