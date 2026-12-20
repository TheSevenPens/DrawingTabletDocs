# Drawing tablets vs mice

## Overview

You have almost certainly used a mouse with a computer. This document explains how a drawing tablet and pen differ.

## Positioning strategy

Mice and drawing tablets use very different positioning strategies. Mice use **relative positioning**. Drawing tablets use **absolute positioning** - for example, if you lift the pen and place it near the tablet's upper-left corner, the pointer jumps straight to the upper-left corner of the mapped screen. Learn more here: [Absolute versus relative positioning](../core/active-area/absolute-versus-relative-positioning.md). Drawing tablets can simulate relative positioning with [Mouse mode](../core/active-area/mouse-mode.md), but I do not recommend it.

## Pressure sensitivity and tilt

The biggest functional difference for drawing is that a mouse button is simply on or off (some apps can fake tapered lines using stroke speed, but a mouse cannot sense force), whereas a drawing tablet pen measures **pressure sensitivity** (how hard you press) and most modern pens also measure **tilt** (the angle of the pen - note that a few popular beginner models, such as the One by Wacom `CTL-472`/`CTL-672`, do not support tilt). Drawing apps use pressure and tilt to dynamically vary stroke width, opacity, shading, and brush shape in a way a mouse cannot replicate. See [Pen pressure](../core/pressure/).

## Stroke smoothness in drawing apps

In drawing applications, strokes drawn with a mouse are usually less smooth and more uneven than strokes drawn with a pen.

<figure><img src="../.gitbook/assets/drawtabs-vs-mice-1.png" alt="Comparison of smoother strokes drawn with a drawing tablet versus rougher strokes drawn with a mouse" width="563"><figcaption></figcaption></figure>

There are many techniques and features that help you draw smooth strokes. Some work for both mouse and tablet, and some behave differently depending on the input device and app version. More here: [Drawing smooth strokes](../guides/drawing/drawing-smooth-strokes.md).

Position smoothing (also called stabilization) is one of these techniques. In my own testing, some smoothing modes only apply to pen input while others apply to both pen and mouse - check your specific drawing app's brush/tool stabilization settings if you draw with a mouse.

## Clicking, scrolling, and moving the pointer

With a mouse, you move the pointer and clicks only happen when you make a conscious effort to click a mouse button. Mice also have a dedicated scroll wheel and multiple buttons that make everyday clicking, dragging, and scrolling quick and effortless.

A drawing tablet feels very different. To move the pointer without clicking, you hover the pen over the tablet, typically up to about 10 mm away (exact hover height varies by tablet). If you touch the pen to the tablet, it counts as a click.

So, with a drawing tablet, you have to get used to hovering and pressing down only when you want to click.

## Keep the pointer on a single pixel (without clicking)

With a mouse, it is usually easy to place the pointer on a single pixel and keep it there. Once the pointer is where you want it, it is easy to hold the mouse in place. You can even let go, and the pointer will stay there.

Drawing tablets feel very different in this regard. First, you cannot touch the tablet with the pen. You have to hover over that spot. It is easy to hover in a general location a couple of pixels wide, but it is much harder to keep the pen over a specific pixel because your hand will move slightly. Also, tilting the pen while hovering can shift the pointer position slightly.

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

Contemporary dedicated drawing tablets support wired connection through USB, and some pen tablets also support wireless connection through Bluetooth or a 2.4 GHz USB wireless receiver.

The pens for modern dedicated passive-EMR drawing tablets (Wacom, Huion, XP-Pen, Xencelabs, etc.) neither use a cable nor have batteries - instead, they get power wirelessly simply by being near the drawing tablet. (Exceptions include some older budget rechargeable active-EMR pens, Wacom AES pens for 2-in-1 laptops, and active styluses for standalone devices such as Apple Pencil or Microsoft Surface Pens, which use rechargeable or replaceable AAAA batteries.)

## Pro tip: Match aspect ratios when using a pen tablet

Make sure you match aspect ratios when using a pen tablet so drawing feels natural and your strokes are not distorted. More here: [Matching aspect ratios with Force Proportions](../guides/customizing/force-proportions.md).
