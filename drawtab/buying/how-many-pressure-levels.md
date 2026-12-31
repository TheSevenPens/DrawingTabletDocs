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

## **Stroke rendering considerations**

### **Stroke speed and duration**

* During slow strokes - your hand's natural pressure jitter hides the tiny stair-step transitions between individual levels.&#x20;
* During fast strokes - Imagine a quick tapered stroke across 200 pixels that ramps from 0% to 100% pressure in 0.1 seconds:
  * The tablet sends \~20 reports spaced about 10 pixels apart.
  * Each report jumps by hundreds of pressure levels at once. For example:  `0 → 410 → 820 → 1,230 → ...` - not 1 level at a time.
  * Your drawing application may synthesize points between those reports and interpolate pressure for those points.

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

Here is an older video I made on this topic (September 2024). I think the core conclusion is still true, but here are a few qualifications to keep in mind if you watch the video now.

* All the tests in the video were done with a linear or null pressure curve. If I had used a pressure curve that was tuned to the pen, I might have seen different results.&#x20;
* I only tested with 8-bit opacity
* I tested basic two-dimensional strokes and not something like 3D sculpting
* I tested a very specific brush in Krita, and This may not generalize to all brushes.
* In the video, I primarily argued about the limits in terms of how pressure levels would affect the output. And I did not consider any factors from the input side, like jitter from my hand, sensor noise, or pressure scan rate.
* And you should keep in mind that As the industry migrated to newer 8K or 16K pressure level tablets, there were improvements in how the pens worked in terms of their IAF, their maximum pressure, their report rate, and there may have been other improvements. practice, you might get better looking strokes from an 8K pressure level tablet. But these improvements don't have anything directly to do with the number of pressure levels.

{% embed url="https://youtu.be/PRbI02Y0CAo" %}

## More investigation needed

For now, I'm still standing by my statement that 2K pressure levels is enough for the vast majority of people. But in the future, I really would like to provide a stronger argument with more research and more data. And I really would like to find specific scenarios where pressure levels we're 2K do make a clear difference. I do believe they exist. I just want to clearly identify them.
