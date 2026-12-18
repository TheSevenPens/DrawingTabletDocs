# How many pressure levels do you really need?

## Overview

You need about 2,000 levels of pressure - and could probably get by with far less.

These days, it's fashionable for drawing tablets to advertise 8,000 or 16,000 levels of pressure. In my analysis, the vast majority of users only need about 2,000 levels and could get by with far less.

<figure><img src="../.gitbook/assets/image (70).png" alt=""><figcaption></figcaption></figure>

## Reasoning

The short explanation is that there are natural limits on both the **input** side (what your hand and pen sensor can reliably control) and the **output** side (how many distinctions are actually visible in your artwork).

* **Human and physical limits:** Even on a pen with a very wide 500 gf physical pressure range, 2,048 levels works out to about 0.24 gf per step, 8,192 levels is ~0.06 gf per step, and 16,384 levels is ~0.03 gf per step. That is far finer than a human hand can intentionally control.
* **Brush size:** If your pen supports 8,000 levels of pressure and you are drawing with a 100-pixel brush, even accounting for sub-pixel anti-aliasing, most of those 8,000 pressure levels map to visually indistinguishable brush sizes.
* **Opacity / transparency:** Most people work in 8-bit color, which provides 256 levels of transparency per channel. While low-flow overlapping dabs can blend smoothly, the vast majority of 8,000 or 16,000 pressure levels still collapse into identical or indistinguishable tonal steps.

### Where extra levels can still help

Having 4,096 or 8,192 levels isn't completely pointless—it can serve as useful **internal headroom** when you apply steep custom pressure curves or linearize a strongly curved EMR pen response (where a small slice of logical pressure levels gets stretched across a wider range of brush sizes or opacity). There are also specialized workflows—such as working with very large hard-edged brushes, 16-bit canvases, or 3D sculpting—where extra headroom is more defensible, though human motor control remains the main bottleneck.

If a newer 8K tablet feels noticeably better than an older 2K tablet, that difference almost always comes from improvements in **physical pressure range** (initial activation force to maximum force), pen response linearity, and overall hardware quality—not the raw number of pressure levels.

{% embed url="https://youtu.be/PRbI02Y0CAo" %}
