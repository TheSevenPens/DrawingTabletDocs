# Pen page

## Overview

The Pen page has up to four tabs: **basics**, **pressure**, **tilt** and **buttons**. The buttons tab only appears for a pen that has barrel buttons.

## basics tab

The basics tab lays out four sections side by side. In a narrow window they wrap.

<figure><img src=".gitbook/assets/image (10).png" alt=""><figcaption><p>pen page > basics tab</p></figcaption></figure>

* **tip** and **eraser**: each is a choice between **Default action** and **Disabled**. **Default action** is the pen working normally: touching the tablet with the tip draws, and touching it with the eraser end erases. **Disabled** makes that end do nothing. If the tip or eraser was set up somewhere else, such as in OpenTabletDriver's own window, the card says what it does now, with neither choice highlighted, and leaves it alone until you choose something. Choosing **Default action** puts back the standard binding; it does not bring back a custom one you had before.
* **movement**: choose how the pen moves (like a drawing tablet, or like a mouse) and how much its position is smoothed. Smoothing steadies a wobbly line at the cost of a little lag.
* **pressing**: choose how the pen presses: normally, with pressure and tilt, or like a mouse. While it presses like a mouse the pressure and tilt choices are greyed out, because a mouse takes neither. If the output mode isn't Windows Ink, a note says pressure and tilt won't work, with a **Fix** button.



## pressure tab

<figure><img src=".gitbook/assets/image (11).png" alt=""><figcaption><p>pen page > pressure tab</p></figcaption></figure>

* Choose **Enabled** or **Disabled**. **Enabled** sends apps how hard you press. **Disabled** sends none, so strokes are flat. The choice is greyed out while the pen presses like a mouse.
* Adjust the pressure curve and pressure smoothing. While pressure is disabled, or the pen presses like a mouse, the curve has no effect, and the tab says so.
* Test them with a drawing preview and live readouts.

## tilt tab

<figure><img src=".gitbook/assets/image (12).png" alt=""><figcaption><p>pen page > tilt tab</p></figcaption></figure>

* Choose **Enabled** or **Disabled**. **Enabled** sends apps the angle the pen is held at. **Disabled** sends none. The choice is greyed out while the pen presses like a mouse, because a mouse takes no tilt.
* Two pictures show your pen's tilt as you move it over the tablet, with the numbers beneath them:
  * **azimuth** looks down on the tablet and shows which way the pen leans. 0° is toward the tablet's right edge, and the angle grows clockwise, toward the edge nearest you. The further the top of the pen is from the centre, the further over it is tipped.
  * **altitude** looks from the side and shows how far the pen is tipped over: 90° is upright and 0° is lying flat. The pen is always drawn leaning right, so the picture doesn't jump from one side to the other when the lean direction changes.
* The pictures read the tablet's own reports, so they move even while tilt is disabled.

## buttons tab

This tab only appears for a pen that has barrel buttons. A picture of the pen sits across the top with its buttons numbered from the tip, and each button has a card underneath.&#x20;

<figure><img src=".gitbook/assets/image (13).png" alt=""><figcaption><p>pen page > buttons tab</p></figcaption></figure>

When the window is wide enough the cards sit side by side, with a line from each button on the pen to its card; in a narrow window they stack and the lines go. Each card shows three choices side by side, with the current one highlighted:

* **Default action**: the pen's own button. In Windows Ink mode this is the Barrel Switch (right-click / context menu), and your drawing software decides what it does through its own stylus settings. All the barrel buttons share this one action, so a card tells you when two buttons do the same thing.
* **Keyboard shortcut**: opens an editor where you press **Record** and then the shortcut on your keyboard, or pick the keys on screen. The card then shows the shortcut as keys, with a **Change…** button beside it. The shortcut is held down for as long as you hold the pen button, so a modifier on its own (for example **Alt** for the eyedropper) works too. If you close the editor without saving, nothing changes.
* **Disabled**: the button does nothing.

If a button was set up somewhere else, such as in OpenTabletDriver's own window, the card says what it does now, with none of the three choices highlighted, and leaves it alone until you choose something. In Windows Ink mode a mouse click or scroll on a button gets a warning, because a click can interrupt your stroke and scrolling doesn't work. The same warning appears on ExpressKeys and wheel buttons. OpenTabletArtist never changes a button for you.
