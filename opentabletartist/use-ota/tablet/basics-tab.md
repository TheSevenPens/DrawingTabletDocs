# Basics tab

The Tablet page opens here. It has three columns:

* On the left, what your tablet is: its specifications and its active area.
* In the middle, its **configuration**: three choices that decide how the pen works, and under them the plugins and drivers those choices need.
* On the right, the **features** your drawing apps get as a result.

<figure><img src="../../.gitbook/assets/image (3).png" alt=""><figcaption><p>tablet page > basics tab</p></figcaption></figure>

## Configuration

Each choice is a dropdown. Open it to see what each option does, then pick one.

### Movement

* **Normal (Absolute)** is the one for drawing. Each spot on the tablet matches a spot on the screen.
* **Mouse-like (Relative)** moves the cursor the way a mouse does. It is mostly useful for some games.

### Pressing

* **Normal (Like a pen)** is the one for drawing. Your apps get pressure and tilt.
* **Mouse-like** sends plain mouse clicks, with no pressure or tilt. It can help with an app that doesn't work well with a pen, such as a browser that scrolls when you didn't intend it.

### Pen output

**Pen output** is how pressure and tilt get from the tablet to your drawing apps. Each tablet has its own setting.

* **Windows Ink (VMulti)** is the default and the proven method.
* **Windows Pen Pointer** is the newer method.

How they compare:

|                                           | Windows Ink                           | Windows Pen Pointer |
| ----------------------------------------- | ------------------------------------- | ------------------- |
| Requires VMulti                           | Yes                                   | No                  |
| Movement                                  | Normal or Mouse-like                  | Normal only         |
| Pressure and tilt                         | Yes                                   | Yes                 |
| Pressure range sent to your apps          | 0 to 8191                             | 0 to 1024           |
| Rotation                                  | No                                    | Yes                 |
| Pen button set to a mouse click           | Clicks, but can interrupt your stroke | Does nothing        |
| Pen button set to scroll                  | Does nothing                          | Does nothing        |
| Barrel switch (the pen's own right-click) | Works                                 | Works               |

Your tablet's own pressure levels are scaled onto the range the method sends.

Under Windows Pen Pointer, if your displays add up to more than about 4,600 pixels wide, the pen can't press things in part of OTA's own window. Use the mouse there, or switch back to Windows Ink.

OTA never moves a tablet from one method to the other by itself.

### Plugins and drivers

Under the three choices is what the pen output needs on this PC, and whether it is installed. On Windows Ink, the Windows Pen Pointer plugin is listed too, since rotation needs it. If something is missing, it is marked; set it up on the [Driver page](../driver/README.md).

## Features

This lists what your drawing apps get with the configuration you picked, so you can see what each choice changes:

| Feature             | What it tells you                                                                                     |
| ------------------- | ----------------------------------------------------------------------------------------------------- |
| Pressure            | Whether your apps get pressure.                                                                       |
| Pressure range      | The range of pressure values sent to your apps: 0 to 8191 on Windows Ink, 0 to 1024 on Windows Pen Pointer. |
| Tilt                | Whether your apps get tilt.                                                                           |
| Rotation            | Whether your apps get the pen's rotation. Only Windows Pen Pointer sends it.                          |
| Eraser              | Whether the pen's eraser erases. It needs Pressing set to Normal (Like a pen).                        |
| Pen buttons         | Whether the pen's buttons reach your apps, and whether they can also be mouse clicks.                 |
| Mouse-like movement | Whether Mouse-like movement is available. Windows Pen Pointer doesn't offer it.                       |
| Display mapping     | Whether your display mapping applies. It applies only to Normal movement.                             |

If you turned pressure, tilt or rotation off on the Pen page, the row says so.

## About this tablet, and its active area

These are facts about your tablet, such as its pressure levels, its buttons, and the size and shape of its active area. Connect the tablet to see them. Choose millimeters or inches on the [Units tab](../app/units-tab.md).
