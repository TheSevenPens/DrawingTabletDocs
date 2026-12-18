# How many pressure levels do you really need?

## Overview

You need about 2,000 levels of pressure - and could probably get by with far less.

These days, it's fashionable for drawing tablets to advertise 8,000 or 16,000 levels of pressure. In my analysis, the vast majority of users only need about 2,000 levels and could get by with far less. More levels simply slice the same physical pressure range more finely - they do not make a pen lighter to activate or widen its maximum pressure. Don't pay extra for 16K over 8K, though you don't need to avoid 16K either since extra levels do no harm.

<figure><img src="../.gitbook/assets/image (70).png" alt=""><figcaption></figcaption></figure>

## Reasoning

There are natural limits on the **input** side (how smoothly pressure is sampled and applied by a human hand) and the **output** side (how many distinctions are actually visible in your artwork). These limits mean that you will have a tough time noticing the effect of having more pressure levels in many common conditions.

Let me be clear:

* I am NOT saying that more pressure levels make no difference
* I am saying that the differences more pressure levels cause are very hard to distinguish in most common cases.

## **How strokes are actually sampled and drawn**

* Real EMR pens allocate their pressure levels unevenly -&#x20;
  * For example for a pen it might be that 11% of the bottom part of the physical pressure range gets 50% of the pressure levels available.&#x20;
* During slow strokes - your hand's natural pressure jitter **hides** the tiny stair-step transitions between individual levels.
* During fast strokes - Suppose you draw a **quick tapered stroke** across **200 pixels** that ramps from 0% to 100% pressure in **0.1 seconds (100 ms)**:
  * **The tablet only sends \~20 reports during the whole stroke.** A typical 200 Hz tablet sends one data packet every 5 ms—so in 100 ms, your app only receives **20 snapshots** of your pen, spaced about **10 pixels apart**.
  * **Each report jumps by hundreds of pressure levels at once.** On an 8,192-level tablet, those 20 snapshots jump by roughly **\~410 levels per report** (`0 → 410 → 820 → 1,230 → ...`). On a 2,048-level tablet, they jump by **\~102 levels per report** (`0 → 102 → 205 → 307 → ...`). Either way, consecutive reports are jumping by \~5% of full pressure at a time—not 1 level at a time.
  * **The drawing app fills in the gaps between reports.** To draw a solid line between pixel 0 (0% pressure) and pixel 10 (5% pressure), your art app (Krita, Clip Studio Paint, Photoshop, Procreate) stamps brush dabs every pixel or two and **smoothly blends (interpolates) the pressure in between** (`0.5%`, `1.0%`, `1.5%`, `2.0%`, ...).

### **Brush size**

If your pen supports 8,000 levels of pressure and you are drawing with a 100-pixel brush, even accounting for sub-pixel anti-aliasing, most of those 8,000 pressure levels map to visually indistinguishable brush sizes.

### **Opacity / transparency**

Most people work in 8-bit color, which provides 256 levels of transparency per channel. While low-flow (Low amount of paint per dab) overlapping dabs can blend smoothly, the vast majority of 8,000 or 16,000 pressure levels still collapse into identical or indistinguishable tonal steps.

### Where extra levels might still help

Having 4,096 or 8,192 levels isn't completely pointless - in theory, it **may** serve as **internal headroom** that could be beneficial when you apply steep pressure curves or linearize a strongly curved EMR pen response (where a small slice of logical pressure levels gets stretched across a wider range of brush sizes or opacity), _provided_ the pen's sensor actually resolves those extra bits cleanly above hardware noise.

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

Although I stand by my statement that 2K pressure levels will meet the needs of most people in most cases, I think I could provide a stronger argument with more experiments and research. In particular I want to identify those situations where more pressure levels DOES make a difference and where my 2K rule breaks down.

* **Stress-testing pressure curves (driver vs. app):** Replaying strokes at 1,024, 2,048, and 8,192 levels with a real measured EMR response curve and an aggressive light-touch curve - and comparing a curve applied in the **tablet driver** (before OS quantization) versus inside the **drawing app** afterward.
* **Measuring hand force wobble:** Logging pressure while holding a pen as steadily as possible (and during slow ramps) to see how wide natural human force fluctuation is compared to a single pressure level.
* **Checking real hardware resolution on 8K and 16K pens:** Recording raw pressure streams to look for sensor noise and missing codes, to verify whether advertised 16K pens actually emit 16,384 usable, distinct levels.
* **Auditing Windows input paths across apps:** Counting how many distinct pressure values major apps (Krita, Photoshop, Clip Studio Paint, Rebelle, Blender, ZBrush) actually receive under Windows Ink (`WM_POINTER` / `GetRawPointerDeviceData`) versus Wintab.
* **Measuring effective pressure scan rates:** Checking how often pressure values actually update per second (not just headline position report rate) across different pens and brands.
* **Testing specialized workflows:** Checking whether 1,024 vs. 2,048 vs. 8,192 levels produces visible differences in 16-bit low-flow painting or 3D sculpting (Blender / ZBrush).
