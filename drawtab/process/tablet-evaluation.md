# Tablet notes template

This is the process I follow when I evaluate a tablet, whether on a live stream or in a recorded video. It covers what to test, what to look for, and what to think about. It is a work in progress and evolves over time.

## How to use this template

* Work from top to bottom. The order matters: a wrong resolution or a missed calibration can spoil the tests that come after it.
* The headings in "During the review" are also the headings for the notes page, so each observation has a place to go.
* Skip what doesn't apply. A pen tablet has no display section, and only a standalone tablet needs the standalone section.
* For each thing I test, say:
  * **What I saw** - with a number and a direction if I can, such as "about 1.5 mm to the right".
  * **Compared to what** - name a specific tablet and pen.
  * **Whether it matters** - would I notice it in normal drawing, or only if I go looking for it?
* If I didn't test something, say "not tested". If I looked and found nothing, say "none found". They mean different things.
* Say it in words, don't just point. "Warmer here" means nothing in a transcript. "Warmer near the top right corner" does.
* Use full model names, such as "Artist 16 3rd" and not "the 16 3rd". Many names are nearly the same. If there are versions with different resolutions, say which one I have.
* Don't list specs. The explorer covers model IDs, sizes, variants, what's in the box, purchase details, and spec corrections. Only bring up a spec if I have something to say about it.

## Before the review

* **Confirm the exact model** - match the model ID on the tablet or the box to the explorer page. Similar names, like Artist Pro 16 and Artist Ultra 16, make it easy to quote the wrong specs.
* **Read the explorer page** - know the native resolution, refresh rate, rated accuracy, ports, and bundled pen. Fix anything wrong or missing in the explorer.
* **Pick a comparison tablet** - ideally close in size and price, or one that many people know. Have it on the desk with its own pen.
* **Update the software** - install the latest driver and firmware, and write down the versions and the OS.
* **Set up Krita** - turn off brush smoothing, and use linear pressure curves in both Krita and the driver.
* **Gather the gear**
  * Pen, spare nibs, and any other pens I want to try
  * Known good cables, including a full-featured USB-C cable
  * Plastic ruler and the [diagonal wobble template](measuring/measuring-diagonal-wobble.md)
  * [Hover staircase](measuring/measuring-hover.md) and [pressure scale](measuring/measuring-pressure.md), if I'm measuring those
  * Phone with a manual shutter speed, for PWM flicker. Keep it away from the tablet during the pen tests.

## During the review

### Design

* **First impression** - pick it up. Is it comfortable to hold? Does it feel lighter or heavier than expected?
* **Build quality** - does it feel solid or cheap? Twist it gently. How much does it flex?
* **Size** - active area, bezels, thickness, and weight. How does it look next to the comparison tablet?

### Connections and power

* **Ports** - where are they, what does each one do, and are they flush or recessed?
* **Included cables** - what comes in the box, and is anything missing? Before saying something is missing, check the vendor's list and the rest of the package. If two cables look alike, say how to tell them apart.
* **Connection options** - try each one: single USB-C cable, 3-in-1 cable, HDMI. For each, write down the tablet port, the cable, what it was plugged into, and whether it worked. Try every USB-C port, because they may not all accept video.
* **Power** - does it run from a single cable, or does it need the power adapter? A dock may supply more power than a computer, so also try it plugged directly into a computer.
  * If the screen stays off, press the power button before blaming the cable or the port.
* **Wireless** (pen tablets) - does it work, and does it feel any different from wired?
* **As a pen tablet** (pen displays) - can I turn off the screen and keep drawing with the pen?
* **With other screens** (standalone tablets)
  * Can it drive an external monitor? If so, can it extend the desktop or only mirror the tablet's screen?
  * Can it act as a pen display for a computer? Does it connect directly with a video-capable USB-C cable or through a separate app, what driver or software does it need, and how well does it work?

### Setup and software

Do this before judging the display or the pen.

* **Test setup** - say the OS, driver version, firmware version, app, and how the tablet is connected.
* **Resolution** (pen displays) - check that the OS is set to the tablet's native resolution. When a tablet is first connected, it often [duplicates another display](../guides/customizing/mirroring-or-extending.md) and takes on that display's resolution. If the aspect ratio is different, the pointer won't line up with the pen.
* **Duplicate or extend** - say which one I'm using. If something looks off while duplicating, check it again while extending.
* **Accidental presses** - if the tablet has buttons near my arm, turn them off for the pen tests, and say that I did.
* **Refresh rate** - what does the OS offer, and does it match the spec? If not, connect directly to a computer before blaming the tablet, because it could be the dock.
* **Scaling** - what UI scaling do I need to read things comfortably?
* **Tracking before calibration** - check [static tracking accuracy](#drawing-experience) now, so I know how it is out of the box.
* **[Calibration](../guides/customizing/calibrate-pen-position.md)** - did it need it? Needing it isn't a bad sign, but it is worth calling out. Hold the pen the way I normally draw, not vertically. Note how many times I calibrated and what changed. Say where the option is in the driver if it's hard to find.
* **Driver experience** - was it easy to install, and did it detect the tablet right away?
* **Touch** (if it has it) - check that touch goes to the tablet and [not to another display](../troubleshoot/tsg-touch-on-wrong-display-windows.md). Then turn touch off for the pen tests, so my hand doesn't change a setting by accident.

### Display experience

For tablets with screens. Clean the screen first.

* **Sharpness** - do text and pixels look crisp or soft? Compare with the comparison tablet, and use the [sharpness tester](measuring/measuring-display-sharpness.md).
* **Pixel density** - how does the PPI compare with the comparison tablet, and can I see the difference?
* **Anti-glare treatment** - look at the reflection of a light behind me. Is it diffuse, or can I make out the edges of the light?
* **[Anti-glare sparkle](../guides/pen-displays/ag-sparkle.md)** - look at a white or light gray canvas, first at my normal drawing distance and then up close. Would I notice it if I weren't looking for it? Say about how close I have to be to see it.
* **Brightness** - is it bright enough for the room I'm in?
* **Color** - does it look colorful enough, or washed out? I'm not a color expert, so no comment on color accuracy.
  * Contrast
  * Blacks - usually only worth mentioning if they are really good
  * Color modes - which ones are there, and which did I use?
* **Viewing angles** - tilt it to extreme angles. Does it lose contrast or saturation, or do the colors shift? Most tablets are pretty good at this.
* **Ghosting** - move the mouse pointer quickly across the screen. Is there a faint trail behind it? This is not the same as pointer lag.
* **[OLED](../tech/oled.md)** (OLED tablets only)
  * Fill the screen with black, next to a tablet that isn't OLED. Can I see the difference?
  * Draw a thin black line on white and look closely. Is there purple or green fringing along the edges?
  * Would I know it was OLED if nobody told me?
* **[Panel defects](../guides/pen-displays/dead-pixels.md)** - show solid red, green, blue, white, and black. Look for dead or stuck pixels and dust under the glass.
* **[PWM flicker](measuring/measuring-pwm-flicker.md)** (optional) - I test this sometimes.

### Drawing experience

Use the bundled pen, and say which pen it is.

* **Surface texture** - more or less texture than the comparison tablet? Is there enough grip, or does the pen slide around?
* **[Static tracking accuracy](../core/tracking.md)** - hold the pen still and vertical, and look straight down at the tip. Is the pointer directly under it?
  * Check the center, edges, and corners.
  * Note how far off it is, in which direction, and whether that changes across the screen.
  * Compare the result after calibration with the one before, and with the vendor's rated accuracy.
* **[Tilt compensation](../core/tilt/tilt-compensation.md)** - keep the tip in one spot, tilt the pen about 45 degrees, and move the tail in a full circle. How far does the pointer drift, and in which direction? Repeat in the center and near the corners.
* **[Parallax](../guides/pen-displays/parallax.md)** (tablets with screens) - keep the pen still and move my head. Is it noticeable from a normal drawing position, or only up close?
* **[Pointer lag](../core/pointer-lag.md)** - move the pen slowly, then fast. Is it typical, better, or worse?
* **[Diagonal wobble](../core/diagonal-wobble.md)** - draw diagonal lines along the ruler at slow, medium, and fast speeds. Rate each speed separately.
  * Right before this test, check that the stabilizer and all brush smoothing are off, and show the setting on screen. Smoothing hides wobble. If the lines look too good, check again.
  * Then draw some normal strokes and curves by hand. Do I still see wobble?
* **Hover** - how high does the tablet still detect the pen, and is there any [hover jitter](../core/hover/hover-jitter.md)?
* **Pressure** - use a brush with pressure mapped to size, then one with pressure mapped to opacity.
  * **Smooth transitions** - go from light to heavy and back. Are there any sudden jumps?
  * **Control** - how easy is it to hold a steady pressure?
  * **Light and heavy ends** - how light a touch starts a stroke, and how hard do I have to press for full pressure? See [initial activation force](../core/pressure/iaf.md) and [maximum pressure](../core/pressure/maximum-physical-pressure.md).
  * **Fast dots and quick strokes** - are any missed?
* **[Low-pressure artifacts](../core/pressure/drawing-low-pressure.md)** - use a very large brush (about 500 px) and very light strokes. Is it typical for an EMR pen, and does a pressure curve with some smoothing fix it? Turn the smoothing back off afterwards.
* **Tilt** - use a brush with tilt mapped to size or rotation. Does it respond smoothly?
* **Other pens** - try the brand's better pens if I have them, because one of them may be a worthwhile upgrade. For each, note the exact model, whether it worked, including the buttons and eraser, and any differences. Say if the vendor lists it as compatible.
* **Measured or felt** - if I say a pressure number from feel, say it's a guess. My measurements are in the explorer, so use those on the notes page.

### Other inputs and controls

* **Buttons and dials** - what is there, where is it, and is it useful? Do I press them by accident? If there is nothing, say so.
* **Pen storage** - is there a magnetic area, a loop, or a holder for the pen, and does the pen stay there?
* **Remote** - is one included, and does it work well?
* **Touch** - does it have it, how well does it work, and can I turn it off?
* **On-screen display and hardware controls** - what can I adjust, and is it easy to use?

### Ergonomics

Check heat, fans, and noise at the end, after the tablet has been running for a while. Say how long it has been on.

* **Stand or legs** - what is included, is the drawing angle comfortable, and does it stay firm when I press down?
* **Desk stability** - push it while drawing. Does it stay in place or slide around?
* **VESA mounting** - does it have mounting points?
* **Heat** - where does it get warm, and would my hand notice? Say what the brightness is set to.
* **Fans** - does it have any?
* **Noise** - put my ear close. Is there any fan noise, buzz, or whine?

### Standalone experience

For standalone tablets.

* **Operating system** - which version, and has the vendor said anything about updates?
* **First run** - is it quick to get started?
* **Drawing apps** - which are pre-installed, and which did I use?
* **Everyday usage** - can I use it for normal things like YouTube and web browsing?
* **Battery** - I don't measure battery life. Does it charge while I'm drawing?
* **Hardware features** - SD card, camera, speakers, and biometric login.

### Wrap up

Say these out loud before ending the video. They become the Overview on the notes page.

* **Verdict** - one or two sentences, plus where it goes in [my recommendations](../recs/README.md): EXCELLENT, VERY GOOD, GOOD, DECENT, or AVOID.
* **Highlights** - what did I like most?
* **Tradeoffs and known issues** - what would bother someone?
* **Who should buy it** - and who shouldn't.
* **Versus the previous model** - if this is an upgrade, what are the key differences?
* **Alternatives** - what else should people consider by size, use, and price? For the closest one, say which I'd pick, and whether the extra features are worth the difference in price.
* **Value** - total cost with accessories, and the warranty.
* **What I didn't test** - and whether I plan to come back to it.

## After the review

Put the notes page together in this order:

1. **Overview** - from the wrap up
2. **Video** - my videos or streams about this tablet
3. **Core links** - explorer page, vendor product page, vendor store page, and user manual
4. **Other links** - reviews from trusted reviewers. Add these to the explorer first, then list them on the page.
5. **Notes on specs** - my thoughts about the specs, not a list of them. This varies a lot from tablet to tablet.
6. **The sections from "During the review"** - with the same headings, except Wrap up
7. **Comparisons and value** - the previous model, alternatives, accessories, total cost, and warranty
8. **References** - community discussions, test images, measurements, and photos

Before publishing:

* Check every spec and price I said out loud against the explorer. If they don't match, find out which is right first.
* If I redid a test, use only the final result. If I said two different things about the same test, decide which one is right.
* If a later review changes what I think of this tablet, such as its recommendation tier, use the later opinion.
* If the page already existed, remove anything the review made out of date, such as "I do not have this tablet".
* Link the notes page from my recommendations.
* Leave out empty sections, and resolve every "TBD" and "to confirm".
* Name the exact model of anything I used in a test, such as docks, cables, and pens.
* If a problem I hit is common to most tablets, such as the wrong resolution, write it as a tip and say it isn't specific to this tablet.

## Resources

* [Inspecting a drawing tablet](../buying/inspecting-drawtab.md) - the shorter checklist I give to buyers
* [Teoh on Tech - About those line tests in my drawing tablet reviews](https://www.youtube.com/watch?v=KTLsWe08Bd0) 2026-06-24
  * Which software is used and why
  * Various tests, including IAF and diagonal wobble
