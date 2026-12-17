# pen orientation tab

On this page, you can control whether apps receive the pen's tilt and its rotation. You can also see how you're holding the pen, live and in 3D. This is useful for checking that tilt and rotation work, and for troubleshooting when they don't.

<figure><img src="../../.gitbook/assets/image (11).png" alt=""><figcaption><p>pen page > orientation tab</p></figcaption></figure>

## Tilt

Choose whether tilt is enabled or disabled. This choice is greyed out if the pen is set to press like a mouse on the Tablet page's [Basics tab](../tablet/basics-tab.md), because apps don't receive tilt then.

## Rotation

Rotation is how far you've turned the pen around its own length. Only some pens report it, such as the Wacom Art Pen.

Choose whether rotation is enabled or disabled. This choice only works when the output mode is Windows Pen Pointer. With any other output mode it is greyed out, and a note under it tells you which output mode is set. You can change the output mode under **pen output** on the Tablet page's [Basics tab](../tablet/basics-tab.md).

## What the pen is doing

Bring the pen near the tablet, and the pen in the picture moves the way yours does. It shows what the tablet reports, so it moves even when tilt or rotation is disabled.

Under the picture are the three angles. Each one has the same color as its arc in the picture:

* **azimuth** (blue): which way the pen leans. 0° is toward the right side of the tablet, and 90° is toward you.
* **altitude** (orange): how upright the pen is. 90° is straight up, and smaller numbers mean the pen is leaning over more.
* **rotation** (fuchsia): how far the pen is turned around its own length.

If a pen doesn't support rotation, the rotation may stay at 0°.

At the bottom, **raw pressure** shows how hard you're pressing, from 0 to 1. This is the pressure the tablet reports, before the pressure curve or smoothing changes it. To see what apps receive, use the [pressure tab](pressure-tab.md).
