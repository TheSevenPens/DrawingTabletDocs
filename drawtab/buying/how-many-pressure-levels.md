# How many pressure levels do you really need?

## Overview

You need about 2,000 levels of pressure - and could probably get by with far less.

These days, it's fashionable for drawing tablets to advertise 8,000 or 16,000 levels of pressure. In my analysis, the vast majority of users only need about 2,000 levels and could get by with far less. More levels simply slice the same physical pressure range more finely—they do not make a pen lighter to activate or widen its maximum pressure. Don't pay extra for 16K over 8K, though you don't need to avoid 16K either since extra levels do no harm.

<figure><img src="../.gitbook/assets/image (70).png" alt=""><figcaption></figcaption></figure>

## Reasoning

The short explanation is that there are natural limits on both the **input** side (how smoothly pressure is sampled and applied by a human hand) and the **output** side (how many distinctions are actually visible in your artwork).

* **How strokes are actually sampled and drawn:** Real EMR pens allocate their levels unevenly—spending fine resolution in the light-touch range where most drawing happens—and during slow strokes, natural hand force wobble tends to blur individual steps. During fast strokes, consecutive tablet reports are already many levels apart, so the app's between-packet interpolation does most of the smoothing.
* **Brush size:** If your pen supports 8,000 levels of pressure and you are drawing with a 100-pixel brush, even accounting for sub-pixel anti-aliasing, most of those 8,000 pressure levels map to visually indistinguishable brush sizes.
* **Opacity / transparency:** Most people work in 8-bit color, which provides 256 levels of transparency per channel. While low-flow overlapping dabs can blend smoothly, the vast majority of 8,000 or 16,000 pressure levels still collapse into identical or indistinguishable tonal steps.

### Where extra levels might still help

Having 4,096 or 8,192 levels isn't completely pointless—in theory, it may serve as **internal headroom** when you apply steep custom pressure curves or linearize a strongly curved EMR pen response (where a small slice of logical pressure levels gets stretched across a wider range of brush sizes or opacity), *provided* the pen's sensor actually resolves those extra bits cleanly above hardware noise. There are also specialized workflows—such as working with very large hard-edged brushes, 16-bit canvases, or 3D sculpting—where extra headroom is more defensible.

If a newer 8K tablet feels noticeably better than an older 2K tablet, that difference usually comes from improvements in **physical pressure range** (initial activation force to maximum force), pen response linearity, and overall hardware quality—not the raw number of pressure levels.

{% embed url="https://youtu.be/PRbI02Y0CAo" %}
