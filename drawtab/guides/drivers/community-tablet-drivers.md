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

* [**OpenTabletArtist**](https://github.com/TheSevenPens/OpenTabletArtist) by TheSevenPens (that's me!)
  * **Date:** July 2026
  * **Platform:** Windows public release (OTD itself is cross-platform)
  * **OTD relationship:** Yes (daemon) - front-end UI for the upstream OpenTabletDriver daemon; not a separate tablet decoder
  * **Target tablets:** All OTD-supported tablets
  * **Tech stack:** C#
  * **License:** GPL-3.0
  * **AI assistance:** Yes - I used Claude and ChatGPT Codex to build the entire thing
  * **Notes:** Artist-focused interface with visual tablet controls and a Scribble test and recording area.
* [**TabletFlow**](https://github.com/UnderWeek/TabletFlow) by UnderWeek
  * **Date:** August 2026
  * **Platform:** macOS arm64 primary; other desktop builds marked beta
  * **OTD relationship:** Yes (daemon) - front-end UI powered by the upstream OpenTabletDriver daemon
  * **Target tablets:** All OTD-supported tablets
  * **Tech stack:** Rust, Slint
  * **License:** LGPL-3.0
  * **AI assistance:** Not disclosed
  * **Notes:** Highlights include a drag-to-edit tablet area with exact numeric fields and a preview before applying.
* [**Tablet App for Mac**](https://github.com/DigitalGroceries/tablet-app-for-mac) by DigitalGroceries
  * **Date:** October 2026
  * **Platform:** macOS 15+, Apple silicon
  * **OTD relationship:** Yes (fork / packaged) - derived from OpenTabletArtist and OpenTabletDriver; packages its own OTD-based driver
  * **Target tablets:** Wacom focus; inherits the broader OTD device list (note: Wacom hardware results and the inherited list are not the same thing)
  * **Tech stack:** C#
  * **License:** GPL-3.0
  * **AI assistance:** Not disclosed
  * **Notes:** Wacom-style settings, separate pen and eraser feel, and a radial menu.
* [**OpenTabletDriver for Windows 7 x86**](https://github.com/The-Hassle/OpenTabletDriver) by The-Hassle
  * **Date:** November 2026
  * **Platform:** Windows 7 (32-bit x86)
  * **OTD relationship:** Yes (fork / port) - explicit OTD port, not a new engine and not an upstream OTD release
  * **Target tablets:** OTD-supported tablets
  * **Tech stack:** C#
  * **License:** LGPL-3.0
  * **AI assistance:** Disclosed (Claude - credited in the repository description)
  * **Notes:** Unofficial 32-bit Windows 7 build of OpenTabletDriver.
* [**OpenTabletDriver UIoverhaul**](https://github.com/Silvobi/OpenTabletDriver-UIoverhaul) by Silvobi
  * **Date:** December 2026
  * **Platform:** Windows x64
  * **OTD relationship:** Yes (fork / modified) - modified OTD 0.6.8.1 UI and daemon
  * **Target tablets:** OTD-supported tablets
  * **Tech stack:** C#
  * **License:** LGPL-3.0
  * **AI assistance:** Not disclosed
  * **Notes:** Adds live themes, draggable mapping-area corners, and multi-monitor snapping.
* [**OpenTabletArtist-RTM500-RTP700**](https://github.com/somewhat69/OpenTabletArtist-RTM500-RTP700) by somewhat69
  * **Date:** December 2026
  * **Platform:** Windows (x64, ARM64), Linux (`.deb`, `.rpm`, glibc and musl `.tar.gz`), and macOS (Apple silicon and Intel)
  * **OTD relationship:** Yes (fork / packaged) - fork of OpenTabletArtist bundling a patched [OpenTabletDriver-RTM500-RTP700](https://github.com/somewhat69/OpenTabletDriver-RTM500-RTP700) daemon
  * **Target tablets:** Huion Inspiroy RTM-500 and RTP-700 focus; keeps support for all OTD-supported tablets
  * **Tech stack:** C#, Avalonia
  * **License:** GPL-3.0 (bundled OTD fork is LGPL-3.0)
  * **AI assistance:** Not disclosed (fork of OpenTabletArtist; public commits include a Claude-credited contribution)
  * **Notes:** Adds 8-step Huion RTM-500/RTP-700 touch strip support (motion-based scrolling, glide, and mode cycling), per-app preset auto-switching, left-handed mode, Linux Wayland stylus button routing, and self-contained cross-platform packages.
* [**Trazo**](https://github.com/jdswe/trazo) by jdswe
  * **Date:** October 2026
  * **Platform:** Linux (maintainer tested GNOME Wayland)
  * **OTD relationship:** No - uses the Linux `wacom` kernel driver with its own remapping helper and virtual input output
  * **Target tablets:** Wacom tablets supported by the Linux `wacom` kernel driver
  * **Tech stack:** Python, GTK, uinput
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Includes per-app settings, tip feel, touch mode, a radial menu, and live pressure testing.

## Projects that are drivers

### macOS

* [**MockTab**](https://github.com/Cyzor/tablet-driver) by Cyzor
  * **Date:** May 2026
  * **Platform:** macOS
  * **OTD relationship:** Partial (device data) - native driver, not the OTD daemon; credits OTD device data, Linux Wacom HID descriptors, and libwacom
  * **Target tablets:** Legacy Wacom tablets and selected Xencelabs models (check the repo's exact-model table)
  * **Tech stack:** Swift, IOKit, AppKit, [TabletKit](https://github.com/Cyzor/TabletKit)
  * **License:** GPL-3.0
  * **AI assistance:** Not disclosed
  * **Notes:** Per-app settings, legacy Wacom touch and hardware controls.
* [**wacomd**](https://github.com/yanickb/wacomd) by yanickb
  * **Date:** May 2026
  * **Platform:** macOS (targets macOS 26 Tahoe; no kext, no DriverKit)
  * **OTD relationship:** Partial (architectural reference) - parser ported from the Linux Wacom kernel driver; OTD used as an architectural reference
  * **Target tablets:** Wacom Intuos Pro Small (PTH-451)
  * **Tech stack:** Swift, HID, CGEvent
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Supports 2048-level pressure, eraser, and two-finger scrolling, but no ExpressKeys or Touch Ring. Distributed as an Apple-notarized `.pkg`.
* [**Nib for Wacom**](https://github.com/modfox/nib) by modfox
  * **Date:** July 2026
  * **Platform:** macOS
  * **OTD relationship:** No - independent clean-room driver built from documented hardware captures and protocol work; no OTD runtime
  * **Target tablets:** Wacom pen displays; reference hardware is Cintiq Pro 24 Touch (DTH-2420)
  * **Tech stack:** Swift, C, IOKit, CoreGraphics
  * **License:** Custom / non-standard (`NOASSERTION`)
  * **AI assistance:** Disclosed (Claude / Claude Code - disclosed in README)
  * **Notes:** Supports pressure, tilt, pen position calibration, and multi-touch.
* [**TabletDriver**](https://github.com/itsjaspermilan/TabletDriver) by itsjaspermilan
  * **Date:** September 2026
  * **Platform:** macOS
  * **OTD relationship:** Partial (ported data & techniques) - native Swift runtime that explicitly ports OTD device IDs, report layouts, and macOS pressure-event techniques
  * **Target tablets:** XP-Pen Deco mini7 V2
  * **Tech stack:** Swift, SwiftUI, HID, CGEvent
  * **License:** Not specified
  * **AI assistance:** Not disclosed
  * **Notes:** Can map active area to the frontmost app window and customize buttons per app.
* [**WacomDriver**](https://github.com/cadenburleson/wacom-driver) by Caden Burleson
  * **Date:** October 2026
  * **Platform:** macOS (no kernel extension)
  * **OTD relationship:** No - report layout based on Linux Wacom kernel source
  * **Target tablets:** Wacom 2015 Intuos models - CTL-490 tested by maintainer; CTH-490, CTL-690, and CTH-690 listed as untested
  * **Tech stack:** Swift
  * **License:** GPL-2.0
  * **AI assistance:** Not disclosed
  * **Notes:** Supports pen pressure and eraser; does not promise touch support.
* [**wdrive**](https://github.com/kemuri/pen-driver) by kemuri
  * **Date:** October 2026
  * **Platform:** macOS
  * **OTD relationship:** No - reads each device's HID descriptor directly with a Linux-inspired Wacom usage mapping
  * **Target tablets:** Wacom Intuos Pro Medium (PTH-660) tested by maintainer; XP-Pen listed but not hardware-verified there
  * **Tech stack:** Swift, SwiftUI, IOKit, CGEvent
  * **License:** Not specified
  * **AI assistance:** Not disclosed
  * **Notes:** Minimal low-latency driver with a real-time input thread and a tap/click guard that prevents tiny drags on touchdown.
* [**AI-Open\_WacomDriver**](https://github.com/ismaelfaro/AI-Open_WacomDriver) by Ismael Faro Sertage
  * **Date:** November 2026
  * **Platform:** macOS
  * **OTD relationship:** No - Linux Wacom report layout checked against captures; no OTD daemon
  * **Target tablets:** Wacom Bamboo (CTH-670 tested; CTL-470 and CTH-470 also targeted)
  * **Tech stack:** Swift, BambooKit, HID, CGEvent
  * **License:** Apache-2.0
  * **AI assistance:** Disclosed (Claude - credited in public commits and repo name)
  * **Notes:** Userspace driver supporting pressure, touch gestures, and four hardware keys.
* [**Wacom Driver**](https://github.com/carlosrberto/wacom-driver) by carlosrberto
  * **Date:** November 2026
  * **Platform:** macOS
  * **OTD relationship:** No (further code ancestry not established)
  * **Target tablets:** Wacom Intuos Small Bluetooth (CTL-4100WL)
  * **Tech stack:** Swift
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Standalone USB mouse substitute with pen-button scrolling and remappable keys; **no pressure, tilt, or eraser**.
* [**OpenNib**](https://github.com/infinition/OpenNib) by infinition
  * **Date:** December 2026
  * **Platform:** macOS
  * **OTD relationship:** No - independent implementation (separate project from modfox's Nib)
  * **Target tablets:** Legacy Wacom Intuos5 and Intuos Pro Gen 1 (USB and RF wireless; check the repo's hardware table for tested models)
  * **Tech stack:** Swift, SwiftUI, AppKit, IOKit, CoreGraphics, CGEvent
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Includes Touch Ring LEDs, wireless battery readout, per-app profiles, an 8-slice radial menu, and an optional Ghost Pen overlay.

Other macOS examples:

* [**Hanvon macOS Driver**](https://github.com/solmazmaabi-droid/hanvon-macos-driver) by solmazmaabi-droid
  * **Date:** May 2026
  * **Platform:** macOS
  * **OTD relationship:** No - reads raw HID reports directly
  * **Target tablets:** Older USB Hanvon tablets
  * **Tech stack:** Swift, IOKit, CoreGraphics
  * **License:** Not specified
  * **AI assistance:** Not disclosed
  * **Notes:** Reverse-engineered driver with absolute pen mapping, pressure, and smoothing.
* [**Lax Pen**](https://github.com/laxmikanta415/lax-pen-xp-pen-mac-driver) by laxmikanta415
  * **Date:** November 2026
  * **Platform:** macOS 13+ (Intel + Apple silicon)
  * **OTD relationship:** No
  * **Target tablets:** XP-Pen Deco 01 V2
  * **Tech stack:** Swift
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Includes light-touch pressure, smoothing, express keys, screen annotation/whiteboard tools, and a notebook with PDF export.
* [**T503 Driver**](https://github.com/turistatistik/10moons-t503-mac-driver) by turistatistik
  * **Date:** December 2026
  * **Platform:** macOS (Apple silicon, M1–M4)
  * **OTD relationship:** No
  * **Target tablets:** 10moons T503 (`08F2:6811`)
  * **Tech stack:** Swift, C, HID
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Supports pressure, orientation, button mapping, and Krita shortcut presets.
* [**jayminwest/nib**](https://github.com/jayminwest/nib) by jayminwest
  * **Date:** December 2026
  * **Platform:** macOS
  * **OTD relationship:** No
  * **Target tablets:** XP-Pen Artist 13.3 Pro V2
  * **Tech stack:** Rust
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Userspace replacement for vendor software, focused on keeping display mapping intact after reconnects.
* [**alvaldes/nib**](https://github.com/alvaldes/nib) by alvaldes
  * **Date:** December 2026
  * **Platform:** macOS
  * **OTD relationship:** Partial (initialization & tablet data) - cites OTD's initialization approach and tablet data
  * **Target tablets:** LetSketch WP9620C (`6161:4D15`)
  * **Tech stack:** Swift, SwiftUI, IOKit, CGEvent
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Menu bar app with pressure curve, express keys, and per-app profiles.

### Windows and Linux

* [**AetherGUI**](https://github.com/silentlag/AetherGUI) by silentlag
  * **Date:** April 2026
  * **Platform:** Windows
  * **OTD relationship:** No - credits Devocub; service contains code matching the Devocub lineage of Hawku, not the OTD daemon
  * **Target tablets:** Broad (Hawku/Devocub-style tablet configs)
  * **Tech stack:** C++, C, HID, VMulti, Windows Ink
  * **License:** Restrictive source-available (not a standard open-source license)
  * **AI assistance:** Not disclosed
  * **Notes:** Native control panel, 0.5 ms timer tick, smoothing filters, and optional VMulti output.
* [**NextTabletDriver**](https://github.com/Next-Tablet-Driver/NextTabletDriver) by [iSweat](https://github.com/Next-Tablet-Driver/NextTabletDriver/blob/bfd21c6e35a85ebea33326d46c21cefcb5e95159/.github/CITATION.cff) and contributors
  * **Date:** May 2026
  * **Platform:** Windows and Linux (X11 / Wayland)
  * **OTD relationship:** Partial (configs & ported parsers) - independent Rust engine with OTD configurations and C# parsers ported to Rust
  * **Target tablets:** Multi-brand (osu! focus)
  * **Tech stack:** Rust, TypeScript, Svelte (UI), uinput (Linux)
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Plugins and a local data feed. Current project docs say **Linux sends pressure and tilt; Windows output is mouse-like**.
* [**huion\_driver**](https://github.com/Caellian/huion_driver) by Caellian
  * **Date:** May 2026
  * **Platform:** Linux (X11 / Wayland)
  * **OTD relationship:** No - standalone userspace driver (raw HID in, virtual input out; no OTD runtime)
  * **Target tablets:** Huion Kamvas 13 Gen 3 (GS1333) marked tested (including two dials); most other entries in maintainer's table are untested
  * **Tech stack:** Rust, raw HID, virtual input
  * **License:** GPL-3.0
  * **AI assistance:** Not disclosed
  * **Notes:** Minimal FOSS userspace driver.
* [**OpenCTL 460**](https://github.com/NullMagic2/OpenCTL-460) by NullMagic2
  * **Date:** September 2026
  * **Platform:** Windows
  * **OTD relationship:** No - separate implementation with no bundled Linux or OTD driver
  * **Target tablets:** Wacom Bamboo CTL-460
  * **Tech stack:** Rust, HID, WinTab, Windows Ink
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Per-app WinTab/Windows Ink and smoothing controls; virtual HID and handwriting assistance are experimental.
* [**HuionHS64-Wayland**](https://github.com/Nirusaki-Malaal/HuionHS64-Wayland) by nirusaki
  * **Date:** October 2026
  * **Platform:** Linux (Wayland)
  * **OTD relationship:** No - reverse-engineered X11 driver ported to Wayland
  * **Target tablets:** Huion HS64
  * **Tech stack:** Rust, Python, GTK4, Wayland
  * **License:** GPL-3.0
  * **AI assistance:** Disclosed (Gemini 3.8 Flash, Muse Spark 1.3, and GPT-6.1 Sol Light - disclosed in README)
  * **Notes:** Includes a GTK4 settings app focused on Wayland and matching the tablet's controls.
* [**simple-wacom-driver**](https://github.com/eriksimonic/simple-wacom-driver) by Erik Simonič
  * **Date:** October 2026
  * **Platform:** Windows
  * **OTD relationship:** No - small standalone WinUSB tool
  * **Target tablets:** Wacom Intuos Medium Bluetooth (CTL-6100WL, wired only)
  * **Tech stack:** Rust, WinUSB, Windows Ink
  * **License:** GPL-3.0
  * **AI assistance:** Not disclosed
  * **Notes:** Supports Windows Ink pressure and per-app curves; **no tilt, Bluetooth, or multi-monitor mapping**.
* [**VEIKK S640 Linux Driver**](https://github.com/arnb7/veikk-s640-linux) by arnb7
  * **Date:** November 2026
  * **Platform:** Linux (X11 / Wayland)
  * **OTD relationship:** No - standalone userspace daemon
  * **Target tablets:** VEIKK S640
  * **Tech stack:** Python, GTK4, evdev
  * **License:** Not specified
  * **AI assistance:** Not disclosed
  * **Notes:** Exposes separate pen and button devices for remapping, plus different motion scaling in hover vs. contact.
* [**Gotop T501 Linux driver**](https://github.com/SawabS/gotop-t501-tablet-linux) by SawabS
  * **Date:** November 2026
  * **Platform:** Linux (X11 / Wayland)
  * **OTD relationship:** No - fork of **feveal's VINSA driver**, not OTD
  * **Target tablets:** VINSA 1060 Plus tested; also lists 10moons G10/1060 Plus, Multilaser MX002, and Gotop T501 (`08f2:6811` - same USB ID on another brand does not guarantee compatibility)
  * **Tech stack:** Rust, libusb, uinput, evdev
  * **License:** GPL-3.0
  * **AI assistance:** Not disclosed
  * **Notes:** 8192-level pressure, express keys, and media strip.
* [**Inkdeck**](https://github.com/subhaan0804/huion-hs611-linux-driver) by subhaan0804
  * **Date:** December 2026
  * **Platform:** Linux (X11 / Wayland)
  * **OTD relationship:** No - separate HID/virtual-input stack
  * **Target tablets:** Huion HS611
  * **Tech stack:** Rust, HID, virtual input
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Supports pen, express keys, touch strip, media keys, and profiles.

Other Windows and Linux examples:

* [**Huion Note X10 BLE**](https://github.com/Reginleif86/huion-note-x10-ble) by Reginleif86
  * **Date:** April 2026
  * **Platform:** Linux
  * **OTD relationship:** No - reverse-engineered Bluetooth Low Energy protocol
  * **Target tablets:** Huion Note X10 (Bluetooth)
  * **Tech stack:** Kotlin, Python, uinput
  * **License:** MIT
  * **AI assistance:** Disclosed (Claude Code - disclosed in README)
  * **Notes:** Supports live pen/pressure/tilt input and exporting stored pages.
* [**Huion HS611 HID-BPF**](https://github.com/DenpaBorisu/Driver_HS611) by DenpaBorisu
  * **Date:** July 2026
  * **Platform:** Linux (KDE)
  * **OTD relationship:** No - works with existing Linux HID drivers via HID-BPF rather than replacing the input engine
  * **Target tablets:** Huion HS611 (`256c:006f`)
  * **Tech stack:** C, HID-BPF (no kernel patch, no DKMS)
  * **License:** Custom / non-standard (`NOASSERTION`)
  * **AI assistance:** Not disclosed
  * **Notes:** Fixes pen button-3 eraser hijack and exposes the 10 frame buttons and touch strip in KDE System Settings.
* [**Starcom GC-422 driver patch**](https://github.com/sudoeren/starcom-gc422-driver) by sudoeren
  * **Date:** September 2026
  * **Platform:** Linux (including CachyOS / Arch)
  * **OTD relationship:** No - DKMS patch for the existing Linux `hid-letsketch` kernel driver
  * **Target tablets:** Starcom GC-422 (LetSketch WP9620C)
  * **Tech stack:** C, DKMS, Linux HID / evdev
  * **License:** GPL-2.0
  * **AI assistance:** Not disclosed
  * **Notes:** Extends the existing kernel HID driver rather than replacing the input engine.
* [**osuKernel**](https://github.com/Shxvi/osuKernel) by Shxvi
  * **Date:** September 2026
  * **Platform:** Windows
  * **OTD relationship:** No - experimental kernel-level driver
  * **Target tablets:** Wacom CTL-472 (only model confirmed by author)
  * **Tech stack:** C#, C++, C
  * **License:** MIT
  * **AI assistance:** Not disclosed
  * **Notes:** Narrow proof of concept for osu!; author describes it as experimental.

## Older projects

* [Hawku TabletDriver](https://github.com/hawku/TabletDriver/releases) on Windows
* [TabletMagic](tabletmagic.md) for serial Wacom tablets on Mac
* [Linux Wacom](https://linuxwacom.github.io/) and [DIGImend](https://digimend.github.io/) on Linux
