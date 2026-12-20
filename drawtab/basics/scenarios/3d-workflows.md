# Using drawing tablets in 3D workflows

{% hint style="info" %}
For the overall buying guide: [Drawing tablet buying guide](../../buying/)
{% endhint %}

## Overview

I do not do 3D work myself, so this document is based on feedback from others (especially tablet enthusiast KoyoD) and what I have observed in online forums. Please share feedback in the [Discord server](../../resources/community/discord.md).

3D workflows tend to have some special needs, so this use case deserves separate guidance.

There are three main considerations for 3D workflows:

* Whether to get a pen display or a pen tablet
* What display resolution to get (if choosing a pen display)
* What size to get

## Pen display vs pen tablet

Both pen displays and pen tablets are widely used in 3D work:

* **Pen displays** are popular for sculpting (such as ZBrush or Blender Sculpt Mode) and texture painting, where looking directly at the model feels intuitive.
* **Pen tablets** are also very common among 3D artists - especially in Blender, Maya, and ZBrush - because pairing a medium or large pen tablet with a large 27" to 32" 4K desktop monitor gives you maximum room for dense 3D toolbars, outliners, and node editors while keeping full keyboard and mouse ergonomics.
* Many 3D artists also switch back and forth between a pen (for sculpting and painting) and a mouse (for box modeling, rigging, and menu-heavy tasks). See [Drawing tablets vs mice](../drawtabs-vs-mice.md).

What works best depends on your workflow. See: [Pen tablets vs pen displays](../../buying/pen-tablets-vs-pen-displays.md).

## Pen features and 3D viewport settings

3D viewports (the main area where you view and rotate around your model) rely heavily on middle-click and right-click drag for orbiting, panning, and zooming.

* **Pen buttons:** A standard 2-button pen already covers middle-click and right-click (for example, in Blender's default keymap, middle-drag orbits, `Shift` + middle-drag pans, and `Ctrl` + middle-drag zooms). A **3-button pen** (such as the Wacom Pro Pen 3D for Pro Pen 2-compatible tablets, Wacom Pro Pen 3 with its configurable 3-button grip for Pro Pen 3-compatible tablets, or Xencelabs 3-Button Pen) gives you an extra shortcut button directly on the pen, though you will still use modifier keys depending on your app and keymap.
* **Blender tip:** Relative-motion features like Blender's **Continuous Grab** (which wraps the mouse cursor infinitely while dragging) do not behave well with absolute pen input. If orbiting or dragging sliders jumps erratically with a pen, disable **Continuous Grab** in Blender's Input preferences and check its tablet API / **Emulate 3 Button Mouse** settings.

## Display resolution of pen display

If you choose a pen display, higher resolution helps keep dense 3D UI panels legible:

* **4K (3840x2160) and above** - RECOMMENDED
* **1440p (2560x1440) to 3K** - OKAY
* **1080p (FHD) and lower** - NOT RECOMMENDED

Keep in mind the tradeoff between sharpness and usable workspace: at 200% OS scaling, a 4K display gives you crisp text with a 1920x1080 logical workspace (on a 16" 4K panel you often need 150% to 200% scaling to read small text comfortably, whereas a 24" to 27" 4K panel lets you run lower scaling and fit more panels on screen). See [Choosing pen display resolution](../../buying/choosing-pendisplay-resolution.md).

## Tablet size

For **pen displays** (for dense 3D interfaces):

* **19" to 32"** - RECOMMENDED (many 3D artists look for a 24" display)
* **16"** - OKAY
* **14" and lower** - NOT RECOMMENDED

For **pen tablets**, most 3D artists prefer a **medium** or **large** active area paired with a large desktop monitor.

Before committing to a setup, test orbiting, panning, zooming, and one pressure-controlled sculpting brush in your 3D app. For general guidance on size: [Choosing the right size for a drawing tablet](../../buying/choosing-size.md).

## Prioritizing resolution and size

3D workflows typically involve many UI elements on screen at once, such as node editors, property panels, and timelines. Higher resolutions make smaller text easier to read in these cases.

For example, this is the kind of UI that may need to be visible at once.

<figure><img src="../../.gitbook/assets/3d-workflows-1.jpg" alt="Example of a dense 3D application interface with multiple panels and viewport"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/3d-workflows-2.jpg" alt="Example of a 3D node editor and multi-panel workspace"><figcaption></figcaption></figure>

For this reason, some suggest prioritizing resolution first before size.
