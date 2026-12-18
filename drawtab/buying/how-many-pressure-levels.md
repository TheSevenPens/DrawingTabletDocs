# How many pressure levels do you really need?

## Overview

You need about 2,000 levels of pressure - and could probably get by with far less.

These days, it's fashionable for drawing tablets to advertise 8,000 or 16,000 levels of pressure. In my analysis, the vast majority of users only need about 2,000 levels and could get by with far less. More levels simply slice the same physical pressure range more finely - they do not make a pen lighter to activate or widen its maximum pressure. Don't pay extra for 16K over 8K, though you don't need to avoid 16K either since extra levels do no harm.

<figure><img src="../.gitbook/assets/image (70).png" alt=""><figcaption></figcaption></figure>

## Reasoning

Summary: there are natural limits on the **input** side (how smoothly pressure is sampled and applied by a human hand) and the **output** side (how many distinctions are actually visible in your artwork).

* **How strokes are actually sampled and drawn:**&#x20;
  * Real EMR pens allocate their pressure levels unevenly -
  * During slow strokes, natural hand force wobble tends to blur individual steps
  * During fast strokes, consecutive tablet reports are already many levels apart, so the app's between-packet interpolation does most of the smoothing.
* **Brush size:** If your pen supports 8,000 levels of pressure and you are drawing with a 100-pixel brush, even accounting for sub-pixel anti-aliasing, most of those 8,000 pressure levels map to visually indistinguishable brush sizes.&#x20;
* **Opacity / transparency:** Most people work in 8-bit color, which provides 256 levels of transparency per channel. While low-flow overlapping dabs can blend smoothly, the vast majority of 8,000 or 16,000 pressure levels still collapse into identical or indistinguishable tonal steps.

### Where extra levels might still help

Having 4,096 or 8,192 levels isn't completely pointless - in theory, it **may** serve as **internal headroom** that could be beneficial when you apply steep pressure curves or linearize a strongly curved EMR pen response (where a small slice of logical pressure levels gets stretched across a wider range of brush sizes or opacity), _provided_ the pen's sensor actually resolves those extra bits cleanly above hardware noise.&#x20;

There are also specialized workflows - such as working with very large hard-edged brushes, 16-bit canvases, or 3D sculpting - where extra headroom is might be useful.

### Why do some people say newer 8K or 16K pressure tablets feel better

If a newer 8K tablet feels noticeably better than an older 2K tablet, that difference usually comes from improvements in **physical pressure range** (initial activation force to maximum force), pen response linearity, and overall hardware quality - not the raw number of pressure levels.

## Video

Here is an older video I made on this topic (September 2024). While my core conclusion still holds, my understanding has evolved since I recorded it, and there are a few important qualifications to keep in mind when watching:

* **Linear ("null") pressure curves only:** All tests in the video used linear driver and brush curves. That doesn't test what happens when a steep custom curve - or a curve that linearizes a strongly bowed EMR pen response - stretches a small slice of pressure levels across a wider range of brush size or opacity.
* **2D raster tests only:** The video tested stroke width and 8-bit opacity individually, and did not test 16-bit canvases, low-flow dab accumulation, or 3D sculpting.
* **Output-focused framing:** The video argued primarily from output limits (brush size in pixels and 8-bit alpha) and did not measure input-side factors such as hand force wobble, pen sensor noise / missing codes, or effective pressure scan rate.
* **Downsampled replay from one tablet:** Replaying recorded packets from a single Wacom Intuos Pro (PTH-660) isolates logical quantization well, but real-world differences between older 2K tablets and newer 8K tablets also involve IAF, max force, linearity, and report rate.

{% embed url="https://youtu.be/PRbI02Y0CAo" %}

## More investigation needed

I want to keep testing this position rather than treat it as settled. Here are the follow-up experiments I am considering to gather stronger evidence - or find out where the 2,048 rule actually breaks down:

* **Stress-testing pressure curves (driver vs. app):** Replaying strokes at 1,024, 2,048, and 8,192 levels with a real measured EMR response curve and an aggressive light-touch curve - and comparing a curve applied in the **tablet driver** (before OS quantization) versus inside the **drawing app** afterward.
* **Measuring hand force wobble:** Logging pressure while holding a pen as steadily as possible (and during slow ramps) to see how wide natural human force fluctuation is compared to a single pressure level.
* **Checking real hardware resolution on 8K and 16K pens:** Recording raw pressure streams to look for sensor noise and missing codes, to verify whether advertised 16K pens actually emit 16,384 usable, distinct levels.
* **Auditing Windows input paths across apps:** Counting how many distinct pressure values major apps (Krita, Photoshop, Clip Studio Paint, Rebelle, Blender, ZBrush) actually receive under Windows Ink (`WM_POINTER` / `GetRawPointerDeviceData`) versus Wintab.
* **Measuring effective pressure scan rates:** Checking how often pressure values actually update per second (not just headline position report rate) across different pens and brands.
* **Testing specialized workflows:** Checking whether 1,024 vs. 2,048 vs. 8,192 levels produces visible differences in 16-bit low-flow painting or 3D sculpting (Blender / ZBrush).
