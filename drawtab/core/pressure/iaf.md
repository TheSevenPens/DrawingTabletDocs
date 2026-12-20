# Initial Activation Force (IAF)

## Overview

The **initial activation force** (IAF) is the smallest force at the pen tip that gives a nonzero pressure reading on a particular setup.

In simpler terms, IAF is how hard you need to press to draw. High IAF means you need to press harder. Low IAF means you can draw with lighter pressure.

In general, people want lower IAF.

## Details

* IAF is measured in gram-force units (`gf`). You will often see it described as grams.
* IAF can vary between units of the same pen model. Even the same physical pen can give a different result on another tablet. See [Why the same pen can feel different on another tablet](pressure-varies-by-tablet.md).
* Pen tilt and nib type can also slightly change how much force it takes to activate the pen. See [Tilt affects pressure](tilt-affects-pressure.md).
* Related: [Pen pressure](./), [Maximum physical pressure](maximum-physical-pressure.md), [Drawing at low pressure](drawing-low-pressure.md).

## Video

{% embed url="https://www.youtube.com/watch?v=ADirKEMoczU" %}

## Initial activation force (IAF) Ranking

A lower IAF is good because it makes fine details easier to draw. To give you a better sense of these values, I have ranked IAF below based on feedback I have received and pens I have measured. You can see that the IAF for a specific model of pen will vary per unit.

<figure><img src="../../.gitbook/assets/image (55).png" alt="Ranking chart of initial activation force (IAF) in gram-force across drawing tablet pens"><figcaption></figcaption></figure>

Note that some people have much stronger opinions about IAF. For example, some people think any IAF greater than 2gf is bad.

## The importance of low IAF

Some people really need a low IAF of <1gf.

Others, myself included, work fine with a 3gf IAF. I definitely notice the difference, but it does not affect the kind of art I create.

## Variability in IAF

Different models of pens can have different IAF values.

However, different units of the same pen model can vary in IAF.

Suppose a pen model is advertised as having a 3gf IAF. If you measured many units of this model, you would find that some are slightly below 3gf and some are above it. This unit-to-unit variability is normal for pens.

How much variability can you expect? It depends on the specific pen model. In my tests, some pen models show very little variation, such as +/- 0.5gf. Other pen models show greater variation, such as +/- 2gf.

Lower unit-to-unit IAF variation is very desirable. Low variation means that, if you replace your pen with another unit of the same model, it is likely to behave similarly.

## Changing the IAF

* Lowering IAF - see [Decreasing IAF](../../guides/customizing/lowering-iaf.md)
* Increasing IAF - see [Increasing IAF](../../guides/customizing/raising-iaf.md)

## Effectively increasing IAF with pressure curves

A pressure curve cannot make the setup report pressure below its native activation threshold, but it can raise the force required to start a stroke. See [Increasing IAF](../../guides/customizing/raising-iaf.md).

Sometimes tablets are preconfigured to raise the IAF artificially. If that is the case, you can remove the artificial increase to get back to the native IAF. More here: [Pressure curve dead zones](pressure-curves/pressure-curve-deadzone.md).

## A higher IAF can be useful

Given how much focus there is on low IAF, it is natural to think that lower is always better. That is generally true, but there are some exceptions.

### False pressure detection

As the pressure sensing mechanism in a pen becomes more sensitive to enable very low IAF, it can have unintended effects. For example, pens with super-low IAF may report pressure even when they are clearly not touching the tablet. Sometimes this appears as spurious pressure readings. In other cases, the pen can effectively draw while hovering.

### Wispy tails on strokes

Another effect of very low initial activation force is that it can affect the shape of strokes at the very beginning or end. For example, it can leave little wispy tails at the beginning or end of a stroke. In some cases, you may want to create a small dead zone in your driver to avoid those wispy tails.

I have also noticed that, in some pens, an extremely low IAF can cause the pen to register pressure for a moment longer after you lift it off the tablet. This can happen because of friction on the moving nib, mechanical spring or sensor hysteresis, or stroke smoothing in the drawing app - as you lift off the tablet, the sensitive pressure mechanism may still briefly register light pressure, creating the same wispy-tail effect.

## Is Wacom's <1gf IAF real?

It is commonly accepted that some of Wacom's pens (including the Grip Pen, Pro Pen 2, and Pro Pen 3) have the lowest IAF in the industry: <1gf.

But how sure are we that this is real? There are two pieces of evidence.

1. Wacom has explicitly mentioned this before, dating back to the 2009 Intuos4 Grip Pen. Below is the original Japanese version and an English AI-translated version.

<div align="left"><figure><img src="../../.gitbook/assets/Wacom_intuos_4_IAF_JP.png" alt="Wacom Japan Intuos4 marketing material mentioning 1gON activation force" width="375"><figcaption></figcaption></figure></div>

<div align="left"><figure><img src="../../.gitbook/assets/Wacom_intuos_4_IAF_EN2.png" alt="English translation of Wacom Intuos4 marketing material mentioning 1gON activation force" width="375"><figcaption></figcaption></figure></div>

The phrase "1gON" indicates that 1 gf of physical force will trigger the pen to draw or click.

<figure><img src="../../.gitbook/assets/Wacom_intuos_4_IAF_EN - focus.jpg" alt="Close-up of Wacom 1gON activation force specification"><figcaption></figcaption></figure>

2. Independent community measurements (including tests by tablet researcher Kuuube) have measured many Wacom professional pens, including Pro Pen 2 and Pro Pen 3 units, and confirmed an IAF around or below 1gf.

## How IAF is measured

This video from XP-Pen demonstrates the measurement process: [XPPen - The IAF testing of the X3 Smart Chip Pen](https://www.youtube.com/watch?v=QLmkI2vgfBg) 2021-09-10

## Resources

* [**r/stylus - Comparison of minimal gram-force ("initial activation force"/"initial activation pressure") recognized by various digital pens and digitizers**](https://www.reddit.com/r/stylus/comments/opc44f/comparison_of_minimal_gramforce_initial/) 2021-07-22
* [**r/wacom - Comments on pen pressure levels and ranges for Wacom products**](https://www.reddit.com/r/wacom/comments/10l0ujb/comment/j5u1v3z/) 2023-01-25
* [**r/wacom - Initial Activation Force / Initial Activation Pressure Cintiq Pro 16 2021 ?**](https://www.reddit.com/r/wacom/comments/v9989o/initial_activation_force_initial_activation/) 2022-06-10
