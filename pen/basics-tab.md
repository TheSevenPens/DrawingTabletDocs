# basics tab

Controls core behaviors for the pen relating to:

* the tip
* the eraser
* how the pen tacks movement
* how the pen behaves when you press down with it

<figure><img src="../.gitbook/assets/image (10).png" alt=""><figcaption><p>pen page > basics tab</p></figcaption></figure>

* **tip**&#x20;
  * **Default action** - when you press down the pen will draw
  * **Disabled** - tip does nothing
* **eraser**&#x20;
  * **Default action** - when you press down with the eraser end the pen will erase&#x20;
  * **Disabled** - the eraser does nothing
* **movement**
  * Normal (absolute) - this is the default choice for behavior optimized for artists
  * Mouse (relative) - aka "Mouse mode" - useful for games
* **smoothing** - if your pen is a little jittery smoothing will tone that down, at the cost of a little lag. The reset arrow beside the **Position smoothing** value puts it back to no smoothing.&#x20;
* **pressing**:&#x20;
  * presses normally - normal behavior of the pen - pressure and tilt supported
  * presses like a mouse - pressure and tilt are disabled. Pressing down acts like pressing the left mouse button.&#x20;

If the tip or eraser was set up somewhere else, such as in OpenTabletDriver's own window, the card says what it does now, with neither choice highlighted, and leaves it alone until you choose something. Choosing **Default action** puts back the standard binding; it does not bring back a custom one you had before.

While the pen presses like a mouse the pressure and tilt choices are greyed out, because a mouse takes neither. If the output mode isn't Windows Ink, a note says pressure and tilt won't work, with a **Fix** button.
