# Adjusting to a pen tablet

## Introduction

[Pen tablets](../../basics/drawtab-types/intro-pen-tablets.md), also known as screenless drawing tablets, are a great choice for many artists. However, some people struggle to get used to them at first.

This document covers common friction points, setup fixes, and exercises that can help make using a pen tablet feel more natural, comfortable, and productive.

## Time to adjust

Most people adjust to a pen tablet faster than they expect. Broadly, people fall into three groups when using one for the first time:

* **~80%** adjust immediately or within an hour.
* **~10%** take a few days or even a few weeks to adjust.
* **~10%** never adjust. No matter how long they use a pen tablet, they prefer a drawing tablet with a screen (see [Pen tablets vs pen displays](../../buying/pen-tablets-vs-pen-displays.md)).

## Hand and eye integration - or lack of it

Drawing tablets with screens integrate your hand and eye movements. Like drawing on paper, you draw on the surface you are looking at, with your eyes focused near the pen tip.

Pen tablets, however, separate your hand and eye movements - you look at your monitor while your hand draws on the desk. This is similar to using a computer mouse (see [Drawing tablets vs mice](../../basics/drawtabs-vs-mice.md)), though holding a pen while looking elsewhere can feel disconcerting at first.

While you cannot change that separation, fixing a few driver settings and trying some targeted exercises can make adjusting much easier.

## Fix basic setup friction first

Before trying exercises - or deciding a pen tablet isn't for you - check these driver and desk settings. (If you aren't sure where to open your driver, see [Finding the driver settings UI](../drivers/finding-the-driver-settings-ui.md).)

### Enable Force Proportions (start here)

Before doing anything else in this guide, **enable [Force Proportions](../customizing/force-proportions.md)** in your tablet driver.

A very common complaint is that a pen tablet simply "feels weird" to draw on, without an obvious reason why. The #1 cause of that weird feeling is that Force Proportions is not enabled. Without it, the tablet's [active area aspect ratio](../../core/active-area/active-area-aspect-ratio.md) does not match your monitor's aspect ratio, so hand movements don't match what you see on screen.

Wacom calls this feature **Force Proportions**; other brands use names such as **Screen Ratio** or **Proportion**. See instructions for multiple brands here: [Matching aspect ratios with Force Proportions](../customizing/force-proportions.md).

### Map your active area to a single monitor

When you install a tablet driver on a multi-monitor setup, [active area mapping](../../core/active-area/active-area-mapping.md) often spans *all* monitors by default. Even with Force Proportions turned on, spanning multiple displays means small movements on the tablet produce unnaturally large cursor movements on screen.

Map your tablet's active area to a **single monitor** instead. If you still want to reach your other monitors with the pen, tablet drivers include a [Display Toggle](../../core/active-area/display-toggle.md) feature that you can assign to a pen or tablet button to switch between displays.

See [Mapping active area to a display](../customizing/map-active-area-to-display.md) and [Force proportions](../customizing/force-proportions.md).

### Use absolute positioning (disable Mouse Mode)

By default, drawing tablets use [absolute positioning](../../core/active-area/absolute-versus-relative-positioning.md) (Pen Mode), where each spot on the tablet corresponds to a fixed spot on the screen. This is the standard mode and the right choice for almost everyone.

Drivers also include a relative positioning setting called [Mouse Mode](../../core/active-area/mouse-mode.md) (mainly intended for certain games or legacy apps). A tiny number of people prefer drawing with it, but it is far more common for Mouse Mode to be turned on by accident. If your tablet feels strange, check your driver and make sure Mouse Mode is disabled.

### Check your desk position

Where and how you place the tablet on your desk (for example, centered in front of your monitor vs. off to the side or angled) can also make a big difference in how natural it feels. See [Pen tablet position on desk](../ergonomics/pen-tablet-position-on-desk.md).

## Size and monitor matching

Your tablet's size affects how comfortable it feels to draw on. Here, size refers to the tablet's [active area size](../../core/active-area/active-area-size.md) (measured diagonally in inches), not its outer physical dimensions. For general sizing advice, see [Choosing the right size for a drawing tablet](../../buying/choosing-size.md).

<figure><img src="../../.gitbook/assets/image (103).png" alt=""><figcaption></figcaption></figure>

### Tablets that are too small (about 7" or less)

A small pen tablet may not suit your arm length or drawing style, and some people experience wrist fatigue or pain when drawing in a cramped area. If your tablet feels too small, the only real fix is moving to a larger size.

### Medium-sized pen tablets (about 11")

For most people, a medium-sized pen tablet is the best balance of comfort and control.

### Tablets that are too large (about 15")

A [large pen tablet](large-pen-tablets.md) can cause arm fatigue because you have to move the pen across a greater distance. In this case, you can shrink the active area in your tablet driver - the physical tablet stays the same, but the drawing area gets smaller. See [Shrinking the active area](../customizing/shrinking-active-area.md).

### Matching monitor size to pen tablet size

There is also a relationship between your tablet's active area and your monitor size. In my own testing, I generally prefer monitors that are roughly **2× to 3× larger** diagonally than the tablet's active area - for example, a ~12" active area with a 27" monitor, or a 15–16" large tablet with a 32" to 43" monitor.

Everyone's preferences vary, so if you have access to different monitors, it's worth testing what feels best. For more detail, see [Matching pen tablet size to monitor size](pen-tablet-monitor-size.md) (and if you use an ultrawide display, see [Using pen tablets with ultrawide monitors](../customizing/pen-tablets-with-ultrawide-monitors.md)).

## Surface texture

All modern pen tablets have some [surface texture](../../core/surface-texture.md) to give the pen grip, though some are smoother than others. If your tablet feels too slippery, try:

* Switching to a **felt nib** for extra resistance (see [Nib material](../../core/nib-material.md)).
* **Taping a sheet of paper** over the active area. It will not interfere with pen tracking and is the only way to get a true paper-like feel on a drawing tablet.

See [Achieving paper-like texture](../customizing/paper-texture.md).

## Exercises and techniques

### Wacom's grid coordination exercise

Wacom used to include this eye-hand coordination exercise in the user manuals for its older Intuos (GD-series) tablets. They haven't published it in recent manuals, but it is still a great drill to try.

<figure><img src="../../.gitbook/assets/image (136).png" alt=""><figcaption></figcaption></figure>

### Digital tracing

Another useful exercise is tracing digitally (not on paper taped to the tablet). Load a black-and-white line art image into an app like Clip Studio Paint, lower the opacity of that layer so you can just barely see the lines, add a new layer on top, and trace over it. This lets you focus purely on building smooth stroke control without worrying about what to draw. (For more ways to get cleaner lines, see [Drawing smooth strokes](../drawing/drawing-smooth-strokes.md).)

### Playing osu!

Many people recommend playing **osu!**, a free rhythm game that relies heavily on fast cursor positioning. It can be difficult, but it's free and can be a fun, low-stakes way to build hand-eye coordination. See [Gaming with a drawing tablet](../../basics/scenarios/gaming.md).

### Using your pen instead of a mouse

People sometimes ask whether they should replace their mouse with their drawing tablet for a week or two to adjust faster. I actually used a drawing tablet instead of a mouse for about ten years, so I know the workflow well.

It can be worth trying briefly as an experiment, though I don't generally recommend it as a permanent mouse replacement - some everyday desktop tasks are simply more awkward with a pen than with a mouse. If it feels irritating, don't force yourself to push through it; stick to drawing exercises instead. See [Replacing mouse with a drawing tablet](../../basics/scenarios/replacing-mouse.md).

## Links

### Videos

* [JP Art - How to get used to your Drawing Tablet](https://www.youtube.com/watch?v=MzpdGBs0S2w) 2022-06-10
* [Aaron Rutten - 14 Tips for How to Draw on a Tablet Without a Screen ✏️](https://www.youtube.com/watch?v=c6HJt-ldZ1I) 2025-04-29

### Articles and exercises

* Wacom: [Hand-eye coordination exercises for artists](https://community.wacom.com/en-us/hand-eye-coordination-artists/)
* XP-Pen: [6 Easy Drawing Exercises for Beginners](https://www.xp-pen.com/blog/drawing-for-beginners-ideas-exercises-best-tablets.html)
* Clip Studio: [Choosing and Getting used to your graphics tablet](https://tips.clip-studio.com/en-us/articles/8318)
