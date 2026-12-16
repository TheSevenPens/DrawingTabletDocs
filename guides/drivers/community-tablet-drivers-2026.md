# Community tablet drivers

## Overview

In 2026 I started seeing a wave of new community projects for drawing tablets.

* Some keep older Wacom hardware working on a current Mac.
* Others target a specific Huion, XP-Pen, or other tablet, or try a different way to process pen input.
* Several are new settings apps for an existing driver.

Keep in mind: A new app name doesn't necessarily mean there's a new driver underneath.

## My recommendation

For general use, I STRONGLY RECOMMEND that you use:

* Your tablet manufacturer's driver
* or [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) (if it supports your tablet)
* or **OpenTabletArtist** - which is not a driver but is a friendlier UI on top of OpenTabletDriver if you are on Windows and don't want to learn the complexity of installing OpenTabletDriver

Why does OpenTabletDriver have this privileged place? Because it is a well established driver, whose devs are well known, and trusted.

## Projects that are UIs on top of existing drivers

* **[OpenTabletArtist](https://github.com/TheSevenPens/OpenTabletArtist)** by TheSevenPens
  * Date: July 2026
  * Platform: Windows public release; OTD itself is cross-platform
  * Notes: Artist-focused interface for the **OpenTabletDriver** daemon, with visual tablet controls and a Scribble test and recording area. It isn't a separate tablet decoder.
* **[TabletFlow](https://github.com/UnderWeek/TabletFlow)** by UnderWeek
  * Date: August 2026
  * Platform: macOS arm64 primary; other desktop builds marked beta
  * Notes: Another **OpenTabletDriver** front end. Highlights include a drag-to-edit tablet area with exact numeric fields and a preview before applying.
* **[Tablet App for Mac](https://github.com/DigitalGroceries/tablet-app-for-mac)** by DigitalGroceries
  * Date: October 2026
  * Platform: macOS 15+, Apple silicon
  * Notes: Derived from **OpenTabletArtist and OpenTabletDriver**; packages its own OTD-based driver. Wacom-style settings, separate pen and eraser feel, and a radial menu. Its Wacom hardware results and the broader inherited device list are not the same thing.
* **[OpenTabletDriver for Windows 7 x86](https://github.com/The-Hassle/OpenTabletDriver)** by The-Hassle
  * Date: November 2026
  * Platform: Windows 7, 32-bit target
  * Notes: Explicit **OTD port**, not a new engine. Maintainer credits Claude in the project description. Not an upstream OTD release.
* **[OpenTabletDriver UIoverhaul](https://github.com/Silvobi/OpenTabletDriver-UIoverhaul)** by Silvobi
  * Date: December 2026
  * Platform: Windows x64
  * Notes: Modified **OTD 0.6.8.1 UI and daemon**. Its mapping editor adds draggable corners and monitor snapping.
* **[Trazo](https://github.com/jdswe/trazo)** by jdswe
  * Date: October 2026
  * Platform: Linux; maintainer tested GNOME Wayland
  * Notes: Uses the Linux **wacom kernel driver**, with its own remapping helper and virtual input output. Includes per-app settings, a radial menu, and live pressure testing. It isn't an OTD front end.

## Projects that are drivers

### macOS

* **[MockTab](https://github.com/Cyzor/tablet-driver)** by Cyzor
  * Date: May 2026
  * Platform: macOS
  * Notes: Native Swift/IOKit driver with [TabletKit](https://github.com/Cyzor/TabletKit), not the OTD daemon. Credits OTD device data, Linux Wacom HID descriptors, and libwacom. Per-app settings, legacy Wacom touch and controls, selected Xencelabs support; see its exact-model table.
* **[wacomd](https://github.com/yanickb/wacomd)** by yanickb
  * Date: May 2026
  * Platform: macOS
  * Notes: Swift daemon with a parser ported from the Linux Wacom kernel driver; OTD is an architectural reference. Targets Intuos Pro Small PTH-451; pressure, eraser, and two-finger scrolling, but no ExpressKeys or Touch Ring.
* **[Nib for Wacom](https://github.com/modfox/nib)** by modfox
  * Date: July 2026
  * Platform: macOS
  * Notes: Swift IOKit/CoreGraphics driver from documented hardware captures and protocol work; author describes the work as clean-room and discloses Claude Code assistance. No OTD runtime. Reference hardware: Cintiq Pro 24 Touch DTH-2420. Calibrates pen position and handles multi-touch.
* **[TabletDriver](https://github.com/itsjaspermilan/TabletDriver)** by itsjaspermilan
  * Date: September 2026
  * Platform: macOS
  * Notes: Native Swift runtime; explicitly ports OTD IDs, report layouts, and macOS pressure-event techniques. Targets XP-Pen Deco mini7 V2; can map to the frontmost app window and customize buttons per app.
* **[WacomDriver](https://github.com/cadenburleson/wacom-driver)** by Caden Burleson
  * Date: October 2026
  * Platform: macOS
  * Notes: Native Swift; report layout based on Linux Wacom kernel source. CTL-490 tested by maintainer; related 2015 Intuos models listed as untested. Pen pressure and eraser; not a promise of touch support.
* **[wdrive](https://github.com/kemuri/pen-driver)** by kemuri
  * Date: October 2026
  * Platform: macOS
  * Notes: Swift runtime that reads each device's HID descriptor, with a Linux-inspired Wacom usage mapping. Real-time input thread and a tap guard that prevents tiny drags on touchdown. Tested on PTH-660 by the maintainer; XP-Pen not hardware-verified there.
* **[AI-Open_WacomDriver](https://github.com/ismaelfaro/AI-Open_WacomDriver)** by Ismael Faro Sertage
  * Date: November 2026
  * Platform: macOS
  * Notes: Swift/BambooKit, Linux Wacom report layout checked against captures; no OTD daemon. Public commits credit Claude. CTH-670 tested; pressure, touch gestures, and four keys.
* **[Wacom Driver](https://github.com/carlosrberto/wacom-driver)** by carlosrberto
  * Date: November 2026
  * Platform: macOS
  * Notes: Standalone macOS USB input app for CTL-4100WL. A mouse substitute with pen-button scrolling and remappable keys; **no pressure, tilt, or eraser**. Further code ancestry not established.
* **[OpenNib](https://github.com/infinition/OpenNib)** by infinition
  * Date: December 2026
  * Platform: macOS
  * Notes: Separate project from modfox's Nib. Author describes an independent Swift/IOKit implementation. Legacy Intuos5/Intuos Pro USB and RF focus; includes Touch Ring LEDs, wireless battery readout, and profiles. Check the hardware table for tested models.

Other macOS examples:

* **[Hanvon macOS Driver](https://github.com/solmazmaabi-droid/hanvon-macos-driver)** by solmazmaabi-droid
  * Date: May 2026
  * Platform: macOS
  * Notes: Swift/IOKit for older USB Hanvon tablets.
* **[Lax Pen](https://github.com/laxmikanta415/lax-pen-xp-pen-mac-driver)** by laxmikanta415
  * Date: November 2026
  * Platform: macOS
  * Notes: XP-Pen Deco 01 V2 plus desktop annotation and notebooks.
* **[T503 Driver](https://github.com/turistatistik/10moons-t503-mac-driver)** by turistatistik
  * Date: December 2026
  * Platform: macOS (Apple silicon)
  * Notes: Swift driver for 10moons T503, with Krita shortcut presets.
* **[jayminwest/nib](https://github.com/jayminwest/nib)** by jayminwest
  * Date: December 2026
  * Platform: macOS
  * Notes: Rust driver for XP-Pen Artist 13.3 Pro V2 with display mapping after reconnect.
* **[alvaldes/nib](https://github.com/alvaldes/nib)** by alvaldes
  * Date: December 2026
  * Platform: macOS
  * Notes: Swift driver for LetSketch WP9620C; cites OTD's initialization approach and tablet data.

### Windows and Linux

* **[AetherGUI](https://github.com/silentlag/AetherGUI)** by silentlag
  * Date: April 2026
  * Platform: Windows
  * Notes: Windows C++ tablet service plus native control panel. Credits Devocub; the service contains code matching the Devocub lineage of Hawku (see below). It doesn't run the OTD daemon. Smoothing filters and optional VMulti output. Source is visible under a restrictive license, not a standard open-source license.
* **[NextTabletDriver](https://github.com/Next-Tablet-Driver/NextTabletDriver)** by [iSweat](https://github.com/Next-Tablet-Driver/NextTabletDriver/blob/bfd21c6e35a85ebea33326d46c21cefcb5e95159/.github/CITATION.cff) and contributors
  * Date: May 2026
  * Platform: Windows and Linux
  * Notes: Rust engine with OTD configurations and C# parsers ported to Rust. Multi-brand, with an osu! focus, plugins, and a local data feed. Current project docs say **Linux sends pressure and tilt; Windows output is mouse-like**.
* **[huion_driver](https://github.com/Caellian/huion_driver)** by Caellian
  * Date: May 2026
  * Platform: Linux
  * Notes: Rust Linux userspace driver, raw HID in and virtual input out; no OTD runtime shown. Maintainer's table marks Kamvas 13 Gen 3 (GS1333) tested, including two dials; most other entries are untested.
* **[OpenCTL 460](https://github.com/NullMagic2/OpenCTL-460)** by NullMagic2
  * Date: September 2026
  * Platform: Windows
  * Notes: Rust Windows replacement for the Wacom Bamboo CTL-460. Separate implementation; source describes no bundled Linux or OTD driver. Per-app WinTab/Windows Ink and smoothing controls; virtual HID and handwriting assistance are experimental.
* **[HuionHS64-Wayland](https://github.com/Nirusaki-Malaal/HuionHS64-Wayland)** by nirusaki
  * Date: October 2026
  * Platform: Linux (Wayland)
  * Notes: Huion HS64 Linux project with a GTK settings app and an AI-assisted reverse-engineering disclosure. Focuses on Wayland and matching the tablet's controls.
* **[simple-wacom-driver](https://github.com/eriksimonic/simple-wacom-driver)** by Erik Simonič
  * Date: October 2026
  * Platform: Windows
  * Notes: Small Windows Rust/WinUSB tool for wired CTL-6100WL, with Windows Ink pressure and per-app curves. No tilt, Bluetooth, or multi-monitor mapping.
* **[VEIKK S640 Linux Driver](https://github.com/arnb7/veikk-s640-linux)** by arnb7
  * Date: November 2026
  * Platform: Linux
  * Notes: Python userspace driver plus GTK settings. Separate pen and button devices for remapping; different motion scaling in hover and contact.
* **[Gotop T501 Linux driver](https://github.com/SawabS/gotop-t501-tablet-linux)** by SawabS
  * Date: November 2026
  * Platform: Linux
  * Notes: Fork of **feveal's VINSA driver**, not OTD. Tested on VINSA 1060 Plus by the project, with express keys and media strip. Same USB ID on another brand does not guarantee it works.
* **[Inkdeck](https://github.com/subhaan0804/huion-hs611-linux-driver)** by subhaan0804
  * Date: December 2026
  * Platform: Linux
  * Notes: Separate Rust Linux HID/virtual-input stack for Huion HS611, with express keys, touch strip, media keys, and profiles.

Other Windows and Linux examples:

* **[Huion Note X10 BLE](https://github.com/Reginleif86/huion-note-x10-ble)** by Reginleif86
  * Date: April 2026
  * Platform: Linux
  * Notes: Distinct Linux approach that documents reverse engineering the Bluetooth protocol, live pen input, and exporting stored pages; discloses Claude Code use.
* **[Huion HS611 HID-BPF](https://github.com/DenpaBorisu/Driver_HS611)** by DenpaBorisu
  * Date: July 2026
  * Platform: Linux
  * Notes: Works with existing Linux HID drivers via HID-BPF rather than replacing the entire input engine.
* **[Starcom GC-422 driver patch](https://github.com/sudoeren/starcom-gc422-driver)** by sudoeren
  * Date: September 2026
  * Platform: Linux
  * Notes: Works with existing Linux HID drivers rather than replacing the entire input engine.
* **[osuKernel](https://github.com/Shxvi/osuKernel)** by Shxvi
  * Date: September 2026
  * Platform: Windows
  * Notes: Narrower proof of concept; describes itself as experimental and lists only the Wacom CTL-472 as confirmed by its author.

## Older projects

* [Hawku TabletDriver](https://github.com/hawku/TabletDriver/releases) on Windows
* [TabletMagic](tabletmagic.md) for serial Wacom tablets on Mac
* [Linux Wacom](https://linuxwacom.github.io/) and [DIGImend](https://digimend.github.io/) on Linux
