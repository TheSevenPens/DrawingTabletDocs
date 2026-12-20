# Drawing tablets vs mice

## Overview

You have almost certainly used a mouse with a computer. This document explains how a drawing tablet and pen differ.

## Positioning strategy

Mice and drawing tablets use very different positioning strategies. Mice use **relative positioning**. Drawing tablets use **absolute positioning**. Learn more here: [Absolute versus relative positioning](../core/active-area/absolute-versus-relative-positioning.md). Drawing tablets can simulate relative positioning with [Mouse mode](../core/active-area/mouse-mode.md), but I do not recommend it.

## Pressure sensitivity and tilt

The biggest functional difference for drawing is that a mouse button is simply on or off, whereas a drawing tablet pen measures **pressure sensitivity** (how hard you press) and **tilt** (the angle of the pen). Drawing apps use pressure and tilt to dynamically vary stroke width, opacity, shading, and brush shape in a way a mouse cannot replicate. See [Pen pressure](../core/pressure/).

## Stroke smoothness in drawing apps

In drawing applications, strokes drawn with a mouse usually have a rougher stair-step effect and are generally less smooth.

<figure><img src="../.gitbook/assets/drawtabs-vs-mice-1.png" alt="Comparison of smoother strokes drawn with a drawing tablet versus rougher strokes drawn with a mouse" width="563"><figcaption></figcaption></figure>

There are many techniques and features that help you draw smooth strokes. Some work for both mouse and tablet, and some are specific to drawing tablets. More here: [Drawing smooth strokes](../guides/drawing/drawing-smooth-strokes.md).

Position smoothing, also called stabilization, is one of these techniques. However, some apps allow position smoothing with drawing tablets but not with mice.

Here is what Krita currently does:

* Basic smoothing: applies ONLY to drawing tablets
* Weighted smoothing: applies BOTH to drawing tablets and mice

Here is what Clip Studio Paint does:

* Stabilization: applies ONLY to drawing tablets

## Clicking, scrolling, and moving the pointer

With a mouse, you move the pointer and clicks only happen when you make a conscious effort to click a mouse button. Mice also have a dedicated scroll wheel and multiple buttons that make everyday clicking, dragging, and scrolling quick and effortless.

A drawing tablet feels very different. To move the pointer without clicking, you hover the pen over the tablet, typically up to about 10 mm away. If you touch the pen to the tablet, it counts as a click.

So, with a drawing tablet, you have to get used to hovering and pressing down only when you want to click.

## Keep the pointer on a single pixel (without clicking)

With a mouse, it is usually easy to place the pointer on a single pixel and keep it there. Once the pointer is where you want it, it is easy to hold the mouse in place. You can even let go, and the pointer will stay there.

Drawing tablets feel very different in this regard. First, you cannot touch the tablet with the pen. You have to hover over that spot. It is easy to hover in a general location a couple of pixels wide, but it is much harder to keep the pen over a specific pixel because your hand will move slightly. Also, most drawing tablet pens are sensitive to tilt, so tilting the pen may move the pointer.

## Keep the pointer on a single pixel (while clicking)

Mice are really good at this. Once the pointer is where you want it, you can click the buttons without changing the pointer location.

This is much harder with a pen. First, there is the general difficulty of keeping the pointer on a specific pixel. Then, if you press the buttons on the pen, this will almost always change the position of the pen and thus the pointer.

## Application considerations

If you are drawing strokes or painting in an app like Clip Studio Paint or Krita, a drawing tablet will feel much more natural.

If you are laying out shapes and creating vector art in applications like Illustrator, a mouse might actually be better because it is easier to keep on a specific pixel. For example, I normally use a mouse in Illustrator.

## Ergonomics and wrist pain

Using a mouse keeps your forearm pronated (palm flat down) and can place repetitive strain on your wrist. Holding a pen uses a more neutral grip that many people find less stressful on the wrist, though drawing tablets can still cause hand, wrist, or shoulder strain if your posture or grip is poor. See [Ergonomics](../guides/ergonomics/README.md).

## Power and connectivity

Mice get their power either from a cable or from batteries.

Modern drawing tablets all support wired connection through USB. Some tablets also support wireless connection through Bluetooth or a 2.4 GHz USB wireless receiver.

The pens for modern dedicated EMR drawing tablets (Wacom, Huion, XP-Pen, Xencelabs, etc.) neither use a cable nor have batteries - instead, they get power wirelessly simply by being near the drawing tablet. (Active styluses for standalone devices like Apple Pencil or Microsoft Surface Pen do contain rechargeable batteries.)

## Pro tip: Match aspect ratios when using a pen tablet

Make sure you match aspect ratios when using a pen tablet so drawing feels natural and your strokes are not distorted. More here: [Matching aspect ratios with Force Proportions](../guides/customizing/force-proportions.md).
