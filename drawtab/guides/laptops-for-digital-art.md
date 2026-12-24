# Laptops for digital art

## Overview

This document provides advice for buying a laptop that you will connect to a drawing tablet.

* If you are looking for a laptop that works like a drawing tablet itself, see [Pen-enabled 2-in-1 laptop recommendations](../recs/2-in-1-laptop-recs.md).
* If you don't need portability and want more performance or upgradeability for your money, also consider a Mini PC: [Mini PCs for digital art](computers-for-digital-art/mini-pcs.md).

## Operating system

There are four operating systems you might encounter on laptops:

* **Windows** - Great support for drawing tablets and creative apps.
* **macOS** - Great support for drawing tablets and creative apps.
* **Linux** - Works well with many drawing tablets, though app selection is narrower (Krita, Blender, Inkscape). See [Using a drawing tablet on Linux](platforms/linux/using-drawtabs-with-linux.md).
* **ChromeOS** - **Not recommended.** In my testing, Chromebooks do not work well with drawing tablets. See [Using drawing tablets with ChromeOS devices](platforms/chromeos/drawtabs-with-chromeos.md).

### Windows vs. macOS

Neither Windows nor macOS is universally better for drawing tablets. Both have advantages and disadvantages.

Considerations for choosing between Windows and macOS:

* **Apps**: Which OS supports the apps you want to use? Some apps are Windows-only or Mac-only, while major apps like Photoshop, Clip Studio Paint, and Krita run on both.
* **Familiarity**: If you are already used to Windows or macOS, staying with what you know is usually easiest.
* **School or work**: If you are buying a laptop for school, check what everyone else uses or whether your program recommends a specific OS.

### Windows on ARM

Windows on ARM laptops (such as Qualcomm Snapdragon X Copilot+ PCs) have improved significantly. All four major drawing tablet brands - Wacom, XP-Pen, Xencelabs, and Huion (V20 driver) - as well as OpenTabletDriver now offer Windows on ARM drivers.

Even so, **standard x64 (Intel or AMD) Windows laptops remain the safer, lower-friction default** - especially if you use older tablets, smaller tablet brands, emulated drawing apps, or third-party plugins. If you want an ARM laptop, verify ARM64 driver support for your exact tablet model first. More here: [Windows on ARM](platforms/windows/windows-on-arm.md).

## Hardware specs

### Processor and GPU

Drawing tablets themselves do not strain a laptop's processor. What drives your hardware needs are the creative apps you run and how you use them:

* **2D art (illustration, comics, photo editing)**: Modest requirements. Modern mainstream CPUs and integrated graphics (Apple Silicon, AMD Radeon 780M/890M, Intel Arc) handle 2D apps like Clip Studio Paint, Krita, and Photoshop well.
* **3D art, animation, and heavy video**: Benefit strongly from faster multi-core CPUs and a **dedicated GPU** (for example, Blender rendering/sculpting, ZBrush, or local AI tools).

### RAM

Your RAM needs depend on canvas size, layer count, and whether you do 3D work. For a **new laptop**, I recommend **at least 16 GB** (and 32 GB if you work with large multi-layered files, 3D apps, or want more headroom for the future).

<table data-search="false"><thead><tr><th width="115">RAM</th><th>RATING</th></tr></thead><tbody><tr><td>4 GB</td><td>NOT ENOUGH. Avoid.</td></tr><tr><td>8 GB</td><td>TOO LOW FOR A NEW LAPTOP. Only serviceable for light 2D art if you already own an 8 GB machine; avoid buying new.</td></tr><tr><td>16 GB</td><td>GOOD. The practical minimum for a new laptop; handles typical 2D workloads in Clip Studio Paint, Krita, and Photoshop comfortably.</td></tr><tr><td>32 GB+</td><td>EXCELLENT. Great for heavy layered files, animation, 3D workflows, and longevity.</td></tr></tbody></table>

### Storage (SSD)

Layered art files (`.psd`, `.clip`, `.kra`), brush packs, and reference libraries fill up small drives quickly:

* **256 GB**: Tight - especially on MacBooks where internal storage cannot be upgraded later.
* **512 GB**: Practical minimum for most digital artists.
* **1 TB+**: Recommended if you work with large canvases, animation, video, or 3D assets.

## Connecting a drawing tablet and monitors

### Pen display connection

**The biggest mistake people make when buying a laptop is not verifying how they will connect a pen display to it.** Many people buy a laptop and only then discover there is no clean way to connect their pen display. Sometimes adapters or docks can help, but sometimes not.

Before buying, verify how your pen display connects. More here: [Connecting a pen display](connecting/connecting-pen-display/).

* **Minimum**: At least one USB-C port that supports **DisplayPort Alt Mode** (Thunderbolt 3/4/5 and USB4 ports support this).
* **Ideal**: Two USB-C ports that support DisplayPort Alt Mode.

Confirm display-output support in the laptop's specifications - a USB-C connector alone does not guarantee it. See [USB-C DisplayPort alt mode](pen-displays/usbc-dp-alt-mode.md) and [Connecting a pen display with USB-C](connecting/connecting-pen-display/connecting-pen-display-usbc.md).

### Ports

Ideally, a laptop for digital art should have:

* At least **2 USB-C Thunderbolt 4/5 or USB4 ports** (more is better; keep in mind your laptop's charger may occupy one USB-C port)
* **1 USB-A port** (handy for older pen tablets or wireless dongles without an adapter)
* **1 full-size HDMI port** (useful for 3-in-1 pen display cables or external monitors)
* **1 headphone jack**

### Simultaneous monitors supported

A pen display acts as an additional monitor, so verify how many simultaneous displays the laptop supports:

* Some laptops only support **2 displays** total (the built-in screen + 1 external display).
* Many laptops support **3 displays** simultaneously (built-in screen + external monitor + pen display).
* A few laptops support **4 displays**.

*MacBook note*: Base Apple Silicon MacBooks (especially older M1/M2/M3 models) have stricter external-display limits than newer models or Pro/Max chips. Check Apple's specs if you plan to run both an external monitor and a pen display.

### Built-in display quality

* If you use a **screenless pen tablet**, the laptop's built-in screen **is** your canvas - look for **100% sRGB** color coverage (or P3 for print/photo work) and comfortable brightness.
* If you primarily draw on a **pen display**, the laptop's built-in screen matters much less.

### Power consumption

* **Pen tablets** draw very little power and barely affect laptop battery life.
* **Pen displays** draw significantly more power. If your laptop is powering the pen display over USB-C, expect much shorter battery life. Either keep the laptop plugged into wall power, or power the pen display from its own power adapter.

## Models and examples

### Laptops I have used and recommend

* [Microsoft Surface Pro 9](../catalog/computers/microsoft/microsoft-surface-pro-9/)
* [Microsoft Surface Pro 8 notes](../catalog/computers/microsoft/microsoft-surface-pro-9/microsoft-surface-pro-8-notes.md)
* 2023 M3 MacBook Pro - [Apple M3 MacBook Pro](../catalog/computers/apple/apple-m3-macbook-pro.md)
* Surface Laptop 5 & 6 *(for Surface Laptop 7, check whether you are buying the Snapdragon ARM version or the Intel business version - see [Windows on ARM](#windows-on-arm) above)*
* Samsung Galaxy Book5 Pro 360

### Laptops I have not used but should work well

Check reviews for these models:

* Surface Laptop Studio
* Samsung Galaxy Book3 Pro 360
* Samsung Galaxy Book4 Pro 360
* ASUS ProArt PX13
* ASUS ProArt P16

## Community, videos, and resources

### Community

Make use of Reddit communities to get up-to-date feedback for your specific budget and apps:

* [r/SuggestALaptop](https://www.reddit.com/r/SuggestALaptop/)
* [r/DigitalPainting](https://www.reddit.com/r/DigitalPainting/)

### Videos

* [Andrew Marc David - BEST OF 2026: The Laptop AWARDS](https://www.youtube.com/watch?v=hYWbt4yLEKY) 2026-11-24
* [Just Josh - Best Laptops of 2026 – Our Laptop of the Year Awards!](https://www.youtube.com/watch?v=UisOYzhm_HQ) 2026-11-22
* [Matthew Moniz - The Best Laptops of 2026 (I Tested Them All)](https://www.youtube.com/watch?v=lcrsM92zFfw) 2026-11-21
* [Just Josh - The Ultimate Laptop Buying Guide for 2026](https://www.youtube.com/watch?v=L30S0WdRKQ4) 2026-07-17
* [Ben G Kaiser - Top 6 Laptops I Would Buy with My OWN Money in 2026](https://www.youtube.com/watch?v=7TNOH1VmSF4) 2025-09-19
* [Ben G Kaiser - (2025) Best Design Laptops | Design Laptop Buyers Guide](https://www.youtube.com/watch?v=eIb0V-CtJcU) 2025-07-12
* [Ben G Kaiser - Best Laptops for Graphic Design, Art, and Photography Heading Into 2024 | Laptop Buyers Guide](https://www.youtube.com/watch?v=JLmPaBMeMKk) 2024-03-06
* [Ben G Kaiser - Best Laptops for Graphic Design & Digital Art Heading Into 2023 | Graphic Design Laptop Buyers Guide](https://www.youtube.com/watch?v=3zE9RetXJ8Y) 2023-02-09
* [Ben G Kaiser - Best Laptops for Graphic Design, Art, and Photography Students](https://www.youtube.com/watch?v=0JYW0KUO0VU) 2022-08-22
* [Brad Colbow - Top 5 Laptops for Artists 2021](https://www.youtube.com/watch?v=U6sBdsr5sdg) 2021-11-19
* [Ergojosh - 4 Reasons Why I Switched to Mac! \[Digital Artist\]](https://www.youtube.com/watch?v=Q0yT-rIh_88) 2021-11-12

### Resources

* [https://www.creativebloq.com/buying-guides/best-laptop-for-drawing](https://www.creativebloq.com/buying-guides/best-laptop-for-drawing)
